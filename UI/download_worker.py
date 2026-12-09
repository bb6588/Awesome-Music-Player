from PySide6.QtCore import QThread, Signal
from import_media import download_media

## to avoid blocking the main thread while downloading media, 
## we use a QThread to run the download_media function in a separate thread.
class DownloadWorker(QThread):
    downloaded = Signal(str)
    failed = Signal(str)

    def __init__(self, url, folder):
        super().__init__()
        self.url = url
        self.folder = folder

    def run(self):
        try:
            file_path = download_media(self.url, self.folder)
            self.downloaded.emit(file_path)

        except Exception as error:
            self.failed.emit(str(error))