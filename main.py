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
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QInputDialog

# Import main window from the compiled Qt Designer ui file
from UI.ui_main import Ui_MainWindow
from UI.fancy_widgets import PausePlaySymbol, Timeline, VolumeSlider

sys.path.insert(0, "code")

from playback import load_media, skip_forward, skip_backward, set_speed, set_volume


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
        self.ui.skipforwardbutton.clicked.connect(self.forward)
        self.ui.skipbackwardbutton.clicked.connect(self.backward)
        self.ui.change_playback_speed.clicked.connect(self.change_speed)

    
    def open_file(self):
        file_path, selected_filter = QFileDialog.getOpenFileName(self)

        if file_path != "":
            load_media(self.player, file_path)
        self.controls.set_playing(False)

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

    def closeEvent(self, event):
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
