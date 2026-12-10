from PySide6.QtCore import QThread, Signal
from key_detection import detect_key


class KeyWorker(QThread):
    detected = Signal(str, str)
    failed = Signal(str)

    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

    def run(self):
        try:
            primary_key, secondary_key = detect_key(self.file_path)
            self.detected.emit(primary_key, secondary_key)

        except Exception as error:
            self.failed.emit(str(error))