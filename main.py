import os
import locale
import sys
# This formatting is not beautiful but we need to add dll directory before
# importing mpv for this to work on windows. Unix should be fine.
if os.name == "nt":
    os.add_dll_directory(os.path.dirname(os.path.abspath(__file__)))
script_dir = os.path.dirname(os.path.abspath(__file__))
os.environ["PATH"] = script_dir + os.pathsep + os.environ["PATH"]


import mpv
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QInputDialog, QMessageBox

# Import main window from the compiled Qt Designer ui file
from UI.ui_main import Ui_MainWindow
from UI.fancy_widgets import PausePlaySymbol, Timeline, VolumeSlider

sys.path.insert(0, "code")

from UI.download_worker import DownloadWorker
from playback import load_media, skip_forward, skip_backward, set_speed, set_volume, get_audio_devices, set_audio_device


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Build main window
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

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
        else:
            # Audio-only fallback for testing
            self.player = mpv.MPV(
                vo="null",
                keep_open="yes",
                hr_seek="yes",
                audio_pitch_correction="yes",
            )

        #source pause/play appearance
        self.controls = PausePlaySymbol(self.ui, self.player, self)
        self.timeline = Timeline(self.ui.horizontalSlider, self.player, self)
        self.volume_slider = VolumeSlider(self.ui.set_volume, self.player.volume)
        self.volume_slider.slider.valueChanged.connect(self.change_volume)


        # Still need to make the loop widget, will make its own separate file and import at the top
        # Still working on it, it'll basically be like my drawing. User will input start and end markers
        # (I assumed alphabetical for now) and a speed multiplier. And then towards the bottom we can have a repeat single and repeat all button

        # This is also where we'd connect buttons to functions; you can add stuff as you write to test, or I can add.
        self.ui.actionFrom_Computer.triggered.connect(self.open_file)
        self.ui.actionFrom_link.triggered.connect(self.open_link)
        self.download_worker = None
        self.ui.skipforwardbutton.clicked.connect(self.forward)
        self.ui.skipbackwardbutton.clicked.connect(self.backward)
        self.ui.change_playback_speed.clicked.connect(self.change_speed)
        self.ui.actionAudio_output_device.triggered.connect(self.change_audio_device)

    
    def open_file(self):
        file_path, selected_filter = QFileDialog.getOpenFileName(self)

        if file_path != "":
            load_media(self.player, file_path)
        self.controls.set_playing(False)

    def open_link(self):
        url, accepted = QInputDialog.getText(
            self, "Import Media", "Enter link:"
        )

        if accepted:
            url = url.strip()

            if url != "":
                folder = os.path.join(
                    os.path.expanduser("~"), "Downloads", "MusicPractice"
                )

                self.download_worker = DownloadWorker(url, folder)
                self.download_worker.downloaded.connect(self.download_complete)
                self.download_worker.failed.connect(self.download_failed)
                self.download_worker.finished.connect(self.download_finished)
                self.ui.actionFrom_link.setEnabled(False)
                self.statusBar().showMessage("Downloading media...")
                self.download_worker.start()

    def download_complete(self, file_path):
        load_media(self.player, file_path)
        self.controls.set_playing(True)
        self.player.pause = False
        self.statusBar().showMessage("Download complete", 5000)

    def download_failed(self, error):
        self.statusBar().clearMessage()
        QMessageBox.warning(self, "Download Failed", error)

    def download_finished(self):
        self.ui.actionFrom_link.setEnabled(True)

    def forward(self):
        skip_forward(self.player, 5)

    def backward(self):
        skip_backward(self.player, 5)

    def change_speed(self):
        speed, accepted = QInputDialog.getDouble(
            self, "Playback Speed", "Speed:", 
            self.player.speed, 0.25, 2.0, 2, step=0.25
        )
        if accepted: set_speed(self.player, speed)

    def change_volume(self, volume):
        set_volume(self.player, volume)

    def change_audio_device(self):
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

    def closeEvent(self, event):
        if self.download_worker is not None:
            if self.download_worker.isRunning():
                event.ignore()
                QMessageBox.information(
                    self, "Download in Progress",
                    "Please wait for the download to finish."
                )
                return

        self.player.terminate()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    # mpv requires C numeric locale, which is different from what Qt (used to make GUI) sets by default
    locale.setlocale(locale.LC_NUMERIC, "C")
    window = MainWindow()
    # If using Windows and you're missing a dll for mpv, the window.show() line will raise an OS error 
    # that explains things pretty well. Adding this check so we can say we handled the error. 
    if os.name == "nt":
        dll_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libmpv-2.dll")
        if not os.path.exists(dll_path):
            raise FileNotFoundError("libmpv-2.dll not found")
    window.show()
    sys.exit(app.exec())
