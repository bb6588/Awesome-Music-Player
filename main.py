import os
import sys
# This formatting is not beautiful but we need to add dll directory before
# importing mpv for this to work on windows. Unix should be fine.
os.add_dll_directory(os.path.dirname(os.path.abspath(__file__)))
script_dir = os.path.dirname(os.path.abspath(__file__))
os.environ["PATH"] = script_dir + os.pathsep + os.environ["PATH"]

import mpv
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow

# Import main window from the compiled Qt Designer ui file
from UI.ui_main import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Build main window
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # This will let mpv render to the video widget instead of making a new window
        self.ui.video_widget.setAttribute(Qt.WA_DontCreateNativeAncestors)
        self.ui.video_widget.setAttribute(Qt.WA_NativeWindow)

        # Setup mpv player
        self.player = mpv.MPV(
            wid=str(int(self.ui.video_widget.winId())),
            vo="gpu",
            keep_open="yes",
            hr_seek="yes",
            audio_pitch_correction="yes",
        )

        # Still need to make the loop widget, will make its own separate file and import at the top
        # Still working on it, it'll basically be like my drawing. User will input start and end markers
        # (I assumed alphabetical for now) and a speed multiplier. And then towards the bottom we can have a repeat single and repeat all button

        # This is also where we'd connect buttons to functions; you can add stuff as you write to test, or I can add.

    def closeEvent(self, event):
        self.player.terminate()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    # If using Windows and you're missing a dll for mpv, the window.show() line will raise an OS error 
    # that explains things pretty well. Adding this check so we can say we handled the error. 
    if os.name == "nt":
        dll_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libmpv-2.dll")
        if not os.path.exists(dll_path):
            raise FileNotFoundError("libmpv-2.dll not found")
    window.show()
    sys.exit(app.exec())
