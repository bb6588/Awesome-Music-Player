"""Script for making an 'open recent...' submenu """
import json
import os

from PySide6.QtCore import QObject, QSettings, Signal


class RecentFiles(QObject):
    """Keeps a list of filepaths that were recently opened to display in submenu"""
    file_chosen = Signal(str)

    def __init__(self, menu, parent=None, max_items=10):
        super().__init__(parent)
        self.max_items = max_items
        self.settings = QSettings("MusicPractice", "Player")
        self.menu = menu
        self.menu.setToolTipsVisible(True)
        self.rebuild()

    def paths(self):
        try:
            return list(json.loads(self.settings.value("recent_files", "[]")))
        except (ValueError, TypeError):
            return []

    def save(self, paths):
        self.settings.setValue("recent_files", json.dumps(paths))
        self.rebuild()

    def add(self, path):
        path = os.path.abspath(path)
        others = [p for p in self.paths() if p != path]
        self.save([path] + others[: self.max_items - 1])

    def remove(self, path):
        self.save([p for p in self.paths() if p != path])

    def clear(self):
        self.save([])

    def rebuild(self):
        self.menu.clear()
        paths = [p for p in self.paths() if os.path.exists(p)]
        for path in paths:
            label = os.path.basename(path).replace("&", "&&")  # & would become a mnemonic
            action = self.menu.addAction(label)
            action.setToolTip(path)
            action.triggered.connect(
                lambda checked=False, p=path: self.file_chosen.emit(p)
            )
        if paths:
            self.menu.addSeparator()
            self.menu.addAction("Clear Recent").triggered.connect(self.clear)
        else:
            self.menu.addAction("(No recent files)").setEnabled(False)