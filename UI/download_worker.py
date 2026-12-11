from PySide6.QtCore import QThread, Signal
from import_media import download_media

## to avoid blocking the main thread while downloading media, 
## we use a QThread to run the download_media function in a separate thread.
class DownloadWorker(QThread):
    """Download media on a separate thread to keep the GUI responsive."""
    
    # Signals uesd to send the downloaded file path or an error message to main.py
    downloaded = Signal(str)
    failed = Signal(str)

    def __init__(self, url, folder):
        """Initialize the worker with the URL and folder to download media."""
        super().__init__()
        self.url = url
        self.folder = folder

    def run(self):
        """Download media and communicate the result through signals."""
        try:
            file_path = download_media(self.url, self.folder)
            self.downloaded.emit(file_path)

        except Exception as error:
            self.failed.emit(str(error))