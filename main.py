from playback import load_media, seek, skip_forward, skip_backward, set_speed, set_volume, get_audio_devices, set_audio_device
from UI.loop_controls import LoopControls
from UI.metronome_controls import Metronome
from UI.key_worker import KeyWorker
from UI.bpm_worker import BPMWorker
from UI.download_worker import DownloadWorker
from UI.recent_files import RecentFiles
from UI.shortcuts import Shortcuts, FullScreenToggle
from UI.fancy_widgets import PausePlaySymbol, Timeline, VolumeSlider
from UI.ui_main import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QInputDialog, QMessageBox
from PySide6.QtCore import Qt, Signal
import mpv
import os
import locale
import sys
# This formatting is not beautiful but we need to add dll directory before
# importing mpv for this to work on windows. Unix should be fine.
if os.name == "nt":
    os.add_dll_directory(os.path.dirname(os.path.abspath(__file__)))
script_dir = os.path.dirname(os.path.abspath(__file__))
os.environ["PATH"] = script_dir + os.pathsep + os.environ["PATH"]
# If using Windows and you're missing a dll for mpv, the window.show() line will raise an OS error
# that explains things pretty well. Adding this check so we can say we handled the error.
# if os.name == "nt":
#    dll_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libmpv-2.dll")
#    if not os.path.exists(dll_path):
#    raise FileNotFoundError("libmpv-2.dll not found")


# Import main window from the compiled Qt Designer ui file
sys.path.insert(0, os.path.join(script_dir, "code"))


class MainWindow(QMainWindow):
    """Connect the media player, user interface, and audio analysis tools."""
    ended_changed = Signal(
        object)  # pass true/false signal to indicate if playback has ended

    def __init__(self):
        """Initialize the player, interface, application state, and signal connections."""
        super().__init__()

        # Build main window
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # hide the loop queue panel, not fully implemented yet
        self.ui.queue_panel.hide()

        # Use native window embedding outside macOS and the rendering API on macOS.
        if hasattr(self.ui, "video_widget") and sys.platform != "darwin":
            self.ui.video_widget.setAttribute(Qt.WA_DontCreateNativeAncestors)
            self.ui.video_widget.setAttribute(Qt.WA_NativeWindow)

            self.player = mpv.MPV(
                wid=str(int(self.ui.video_widget.winId())),
                vo="gpu",
                keep_open="yes",
                hr_seek="yes",
                audio_pitch_correction="yes",
            )
        elif sys.platform == "darwin" and hasattr(self.ui, "video_widget"):
            from UI.mac_video import MacVideoWidget

            # Reuse the same mpv player for all existing playback controls.
            self.mac_video = MacVideoWidget(self.ui.video_widget)
            self.ui.label.hide()
            self.ui.horizontalLayout_2.addWidget(self.mac_video)
            self.player = self.mac_video.player

        else:
            # Audio-only fallback for testing
            self.player = mpv.MPV(
                vo="null",
                keep_open="yes",
                hr_seek="yes",
                audio_pitch_correction="yes",
            )

        # source pause/play appearance
        self.controls = PausePlaySymbol(self.ui, self.player, self)
        self.timeline = Timeline(self.ui.horizontalSlider, self.player, self)
        self.volume_slider = VolumeSlider(
            self.ui.set_volume, self.player.volume)
        self.volume_slider.slider.valueChanged.connect(self.change_volume)
        self.loops = LoopControls(
            self.ui.loop_video, self.ui.AB_loop, self.player, self)
        self.fullscreen = FullScreenToggle(self, self.ui.fullscreen)
        # Keyboard shortcuts;
        # space bar for pause/play
        # right/left arrows to skip forward/backward
        # up/down arrows to adjust volum
        # F to enter full screen
        # escape to exit fullscreen

        self.shortcuts = Shortcuts(self, {
            Qt.Key.Key_Left: self.backward,
            Qt.Key.Key_Right: self.forward,
            Qt.Key.Key_Up: lambda: self.volume_slider.adjust(1),
            Qt.Key.Key_Down: lambda: self.volume_slider.adjust(-1),
            Qt.Key_F: self.fullscreen.toggle,
            Qt.Key.Key_Escape: self.fullscreen.exit,
            # Qt.Key.Key_Q: self.toggle_queue,
            Qt.Key.Key_Space: self.ui.pause_play.click,
        })

        self.recent = RecentFiles(self.ui.menuOpen_recent, self)
        self.recent.file_chosen.connect(self.open_recent)

        self.timeline.seek_requested.connect(self.seek_to_position)

        self.ended_changed.connect(
            self.on_ended_changed, Qt.ConnectionType.QueuedConnection
        )
        self.player.observe_property("eof-reached", self.on_eof_property)

        # Still need to make the loop widget, will make its own separate file and import at the top
        # Still working on it, it'll basically be like my drawing. User will input start and end markers
        # (I assumed alphabetical for now) and a speed multiplier. And then towards the bottom we can have a repeat single and repeat all button

        # This is also where we'd connect buttons to functions; you can add stuff as you write to test, or I can add.
        self.ui.actionFrom_Computer.triggered.connect(self.open_file)
        self.ui.actionFrom_link.triggered.connect(self.open_link)
        # Track active workers and the analysis state of the currently loaded file.
        self.download_worker = None
        self.bpm_worker = None
        self.key_worker = None
        self.media_path = None
        self.bpm = None
        self.beat_times = []
        self.metronome = Metronome(self)
        self.metronome_action = self.ui.menuMetronome.addAction(
            "Enable Metronome")
        self.metronome_action.setCheckable(True)
        self.metronome_action.toggled.connect(self.toggle_metronome)
        self.beats_action = self.ui.menuMetronome.addAction(
            "Beats 2 and 4 Only")
        self.beats_action.setCheckable(True)
        self.beats_action.toggled.connect(self.change_beat_mode)
        self.key_action = self.ui.menuTools.addAction("Detect Musical Key")
        self.key_action.triggered.connect(self.auto_detect_key)
        self.ui.pause_play.toggled.connect(self.sync_metronome)
        self.ui.skipforwardbutton.clicked.connect(self.forward)
        self.ui.skipbackwardbutton.clicked.connect(self.backward)
        self.ui.change_playback_speed.clicked.connect(self.change_speed)
        self.ui.actionAudio_output_device.triggered.connect(
            self.change_audio_device)
        self.ui.actionDetect_and_set_BPM.triggered.connect(
            self.auto_detect_bpm)
        self.ui.actionAuto_detect_BPM.triggered.connect(self.manual_bpm)
        # self.ui.open_loop_queue.clicked.connect(self.ui.queue_panel.show)

    def open_file(self):
        """Prompt the user to select a local media file and load it."""
        file_path, selected_filter = QFileDialog.getOpenFileName(self)

        if file_path != "":
            self.play_file(file_path)

    def open_recent(self, path):
        """Open a recently used file or remove its entry if it no longer exists."""
        if not os.path.exists(path):
            QMessageBox.warning(self, "File Not Found",
                                f"{path} no longer exists.")
            self.recent.remove(path)
            return
        self.play_file(path)

    def play_file(self, file_path):
        """Single path for loading media, so every route resets state and updates Open Recent."""
        self.media_path = file_path
        # Clear analysis results from the previous file before starting playback.
        self.bpm = None
        self.beat_times = []
        self.metronome_action.setChecked(False)
        # loop will reset between files
        self.loops.reset()

        load_media(self.player, file_path)
        self.controls.set_playing(True)
        self.recent.add(file_path)

    # detect and emit signal when playback has ended (end of file)
    # this function is for mpv to handle end of file signal
    def on_eof_property(self, name, value):
        """Forward the mpv end-of-file notification to the Qt thread."""
        self.ended_changed.emit(value)

    # This function is for Qt to handle end of file signal
    def on_ended_changed(self, reached):
        """Update playback controls and timeline when playback ends."""
        # Runs on the Qt thread.
        if reached:
            self.controls.set_ended()
            self.timeline.set_to_end()
        else:
            self.controls.clear_ended()

    def seek_to_position(self, timestamp):
        """Seek to the timestamp selected on the playback timeline."""
        seek(self.player, timestamp)

    def open_link(self):
        """Prompt for a media URL and start downloading on a separate thread."""
        url, accepted = QInputDialog.getText(
            self, "Import Media", "Enter link:"
        )

        if accepted:
            url = url.strip()

            if url != "":
                folder = os.path.join(script_dir, "my setlist")

                # Run the download separately so the GUI remains responsive.
                self.download_worker = DownloadWorker(url, folder)
                self.download_worker.downloaded.connect(self.download_complete)
                self.download_worker.failed.connect(self.download_failed)
                self.download_worker.finished.connect(self.download_finished)
                self.ui.actionFrom_link.setEnabled(False)
                self.statusBar().showMessage("Downloading media...")
                self.download_worker.start()

    def download_complete(self, file_path):
        """Load the downloaded media and display a completion message."""
        self.play_file(file_path)
        self.statusBar().showMessage("Download complete", 5000)

    def download_failed(self, error):
        """Display an error when media downloading fails."""
        self.statusBar().clearMessage()
        QMessageBox.warning(self, "Download Failed", error)

    def download_finished(self):
        """Re-enable the import action after the download worker finishes."""
        self.ui.actionFrom_link.setEnabled(True)

    def forward(self):
        """Skip forward five seconds."""
        skip_forward(self.player, 5)

    def backward(self):
        """Skip backward five seconds and resume playback if it had ended."""
        current_time = self.player.time_pos
        if current_time is not None and current_time > 0:
            was_ended = self.controls.ended
            skip_backward(self.player, 5)
            if was_ended:
                self.controls.set_playing(True)

    def change_speed(self):
        """Prompt for a playback speed and resynchronize the metronome."""
        speed, accepted = QInputDialog.getDouble(
            self, "Playback Speed", "Speed:",
            self.player.speed, 0.25, 3.0, 2, step=0.25
        )
        if accepted:
            set_speed(self.player, speed)

            self.sync_metronome(self.ui.pause_play.isChecked())

    def change_volume(self, volume):
        """Update the media player volume."""
        set_volume(self.player, volume)

    def change_audio_device(self):
        """List available audio devices and apply the selected output."""
        devices = get_audio_devices(self.player)
        device_options = {}

        for device in devices:
            name = device["name"]
            description = device["description"]
            option = description + " (" + name + ")"
            device_options[option] = name

        selected_device, accepted = QInputDialog.getItem(
            self, "Audio Output Device", "Select device:",
            list(device_options.keys()), 0, False
        )

        if accepted:
            device_name = device_options[selected_device]
            set_audio_device(self.player, device_name)

    def change_beat_mode(self, enabled):
        """Enable or disable clicking on even-numbered beats only."""
        self.metronome.beats_2_and_4 = enabled

    def sync_metronome(self, playing):
        """Start or stop the metronome based on playback state and BPM settings."""
        # Only start the metronome when enabled, playback is active, and a BPM is available.
        if playing and self.metronome_action.isChecked() and self.bpm is not None:
            self.metronome.start(
                self.bpm, self.player, self.beat_times
            )
        else:
            self.metronome.stop()

    def toggle_metronome(self, enabled):
        """Enable or disable the metronome after checking that a BPM is set."""
        if enabled:
            if self.bpm is None:
                QMessageBox.warning(
                    self, "Metronome", "Set BPM first."
                )
                self.metronome_action.setChecked(False)
                return

            self.sync_metronome(self.ui.pause_play.isChecked())

        else:
            self.metronome.stop()

    def manual_bpm(self):
        """Set a user-entered BPM and use evenly spaced beats."""
        if self.media_path is None:
            QMessageBox.warning(
                self, "Manual BPM", "Load media first."
            )
            return

        current_bpm = self.bpm

        if current_bpm is None:
            current_bpm = 120.0

        bpm, accepted = QInputDialog.getDouble(
            self, "Manual BPM", "Enter BPM:",
            current_bpm, 20.0, 400.0, 2
        )

        if accepted:
            self.bpm = bpm
            # Discard detected timestamps so manual mode uses a regular beat grid.
            self.beat_times = []
            self.sync_metronome(self.ui.pause_play.isChecked())

            self.statusBar().showMessage(
                f"BPM set to: {bpm:.2f}", 10000
            )

    def auto_detect_bpm(self):
        """Start a worker thread to detect BPM and beat timestamps."""
        if self.media_path is None:
            QMessageBox.warning(
                self, "BPM Detection", "Load media first."
            )
            return

        self.bpm_worker = BPMWorker(self.media_path)

        self.bpm_worker.detected.connect(self.bpm_detected)
        self.bpm_worker.failed.connect(self.bpm_failed)
        self.bpm_worker.finished.connect(self.bpm_finished)

        self.ui.actionDetect_and_set_BPM.setEnabled(False)
        self.statusBar().showMessage("Detecting BPM, please wait...")
        self.bpm_worker.start()

    def bpm_detected(self, bpm, beat_times):
        """Store detected tempo and beat timestamps for the current media."""
        # Ignore results if the user has switched to a different media file.
        if self.media_path != self.bpm_worker.file_path:
            return

        self.bpm = bpm
        self.beat_times = beat_times
        self.sync_metronome(self.ui.pause_play.isChecked())

        self.statusBar().showMessage(
            f"Detected BPM: {round(bpm)} ", 10000
        )

    def bpm_failed(self, error):
        """Display an error when BPM detection fails."""
        self.statusBar().clearMessage()
        QMessageBox.warning(self, "BPM Detection Failed", error)

    def bpm_finished(self):
        """Re-enable automatic BPM detection after the worker finishes."""
        self.ui.actionDetect_and_set_BPM.setEnabled(True)

    def auto_detect_key(self):
        """Start a worker thread to estimate the musical key."""
        if self.media_path is None:
            QMessageBox.warning(
                self, "Key Detection", "Load media first."
            )
            return

        self.key_worker = KeyWorker(self.media_path)

        self.key_worker.detected.connect(self.key_detected)
        self.key_worker.failed.connect(self.key_failed)
        self.key_worker.finished.connect(self.key_finished)

        self.key_action.setEnabled(False)
        self.statusBar().showMessage("Detecting musical key...")
        self.key_worker.start()

    def key_detected(self, primary_key, secondary_key):
        """Display the two estimated keys if the analyzed file is still loaded."""
        # Ignore results if the user has switched to a different media file.
        if self.media_path != self.key_worker.file_path:
            return

        self.statusBar().showMessage(
            f"Estimated key: {primary_key}", 10000
        )

        QMessageBox.information(
            self, "Musical Key",
            f"Most likely key: {primary_key}\n"
            f"Alternative key: {secondary_key}"
        )

    def key_failed(self, error):
        """Display an error when musical key detection fails."""
        self.statusBar().clearMessage()
        QMessageBox.warning(self, "Key Detection Failed", error)

    def key_finished(self):
        """Re-enable key detection after the worker finishes."""
        self.key_action.setEnabled(True)

    def closeEvent(self, event):
        """Prevent closing during active work and release playback resources."""
        # Let active worker threads finish before shutting down the application.
        if self.key_worker is not None:
            if self.key_worker.isRunning():
                event.ignore()
                QMessageBox.information(
                    self, "Key Detection",
                    "Please wait for key detection to finish."
                )
                return

        if self.bpm_worker is not None:
            if self.bpm_worker.isRunning():
                event.ignore()
                QMessageBox.information(
                    self, "BPM Detection",
                    "Please wait for BPM detection to finish."
                )
                return

        if self.download_worker is not None:
            if self.download_worker.isRunning():
                event.ignore()
                QMessageBox.information(
                    self, "Download in Progress",
                    "Please wait for the download to finish."
                )
                return
        self.metronome.stop()
        self.timeline.timer.stop()

        # Free the macOS rendering context before terminating the mpv player.
        if hasattr(self, "mac_video"):
            self.mac_video.release_renderer()

        self.player.terminate()
        super().closeEvent(event)

    # def toggle_queue(self):
    #    self.ui.queue_panel.setVisible(not self.ui.queue_panel.isVisible())


if __name__ == "__main__":
    if sys.platform == "darwin":
        # Configure the OpenGL context before creating Qt widgets on macOS.
        from PySide6.QtGui import QSurfaceFormat

        format = QSurfaceFormat()
        format.setVersion(3, 2)
        format.setProfile(QSurfaceFormat.OpenGLContextProfile.CoreProfile)
        QSurfaceFormat.setDefaultFormat(format)

    app = QApplication(sys.argv)
    # mpv requires C numeric locale, which is different from what Qt (used to make GUI) sets by default
    locale.setlocale(locale.LC_NUMERIC, "C")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
