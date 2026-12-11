from PySide6.QtCore import QThread, Signal
from bpm_detection import detect_bpm


class BPMWorker(QThread):
    """Run BPM detection on a separate thread to keep the GUI responsive"""
    detected = Signal(float, list)
    failed = Signal(str)

    def __init__(self, file_path):
        """Initialize the worker with the path to the media file to analyze."""
        super().__init__()
        self.file_path = file_path

    def run(self):
        """Detect BPM and beat timestamps and return results via signals."""
        try:
            bpm, beat_times = detect_bpm(self.file_path)
            self.detected.emit(bpm, beat_times)

        except Exception as error:
            self.failed.emit(str(error))
