from PySide6.QtCore import QThread, Signal
from key_detection import detect_key


class KeyWorker(QThread):
    """Run key detection on a separate thread to keep the GUI responsive."""
    
    # Seend signals to main.py with the detected keys or an error message
    detected = Signal(str, str)
    failed = Signal(str)

    def __init__(self, file_path):
        """Initalize the worker with the path to the media file to analyze."""
        super().__init__()
        self.file_path = file_path

    def run(self):
        """Detect the musical key and return results via signals."""
        try:
            primary_key, secondary_key = detect_key(self.file_path)
            self.detected.emit(primary_key, secondary_key)

        except Exception as error:
            self.failed.emit(str(error))