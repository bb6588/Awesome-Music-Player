"""Script for making an 'open recent...' submenu """
import json
import os

from PySide6.QtCore import QObject, QSettings, Signal


class RecentFiles(QObject):
    """Keeps a list of filepaths that were recently opened to display in submenu"""
    file_chosen = Signal(str)

    def __init__(self, menu, parent=None, max_items=10):
        """Initialize the recent files menu and its storage settings."""
        super().__init__(parent)
        self.max_items = max_items
        self.settings = QSettings("MusicPractice", "Player")
        self.menu = menu
        self.menu.setToolTipsVisible(True)
        self.rebuild()

    def paths(self):
        """Retrieve the stored list of recently opened file paths."""
        try:
            return list(json.loads(self.settings.value("recent_files", "[]")))
        except (ValueError, TypeError):
            return []

    def save(self, paths):
        """Save the list of recently opened file paths to settings"""
        self.settings.setValue("recent_files", json.dumps(paths))
        self.rebuild()

    def add(self, path):
        """Add a file to the list of recently open files"""
        path = os.path.abspath(path)
        others = [p for p in self.paths() if p != path]
        self.save([path] + others[: self.max_items - 1])

    def remove(self, path):
        """Remove a file from the list of recently open files"""
        self.save([p for p in self.paths() if p != path])

    def clear(self):
        """Clear the list of recently open files"""
        self.save([])

    def rebuild(self):
        """Rebuild the submenu using the current recent files list"""
        self.menu.clear()
        paths = [p for p in self.paths() if os.path.exists(p)]
        for path in paths:
            label = os.path.basename(path).replace(
                "&", "&&")  # & would become a mnemonic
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
