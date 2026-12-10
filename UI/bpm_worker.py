from PySide6.QtCore import QThread, Signal
from bpm_detection import detect_bpm


class BPMWorker(QThread):
    detected = Signal(float, list)
    failed = Signal(str)

    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

    def run(self):
        try:
            bpm, beat_times = detect_bpm(self.file_path)
            self.detected.emit(bpm, beat_times)

        except Exception as error:
            self.failed.emit(str(error))