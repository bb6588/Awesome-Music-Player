"""Keyboard shortcuts and full screen handling for the main window."""
from PySide6.QtCore import QObject
from PySide6.QtGui import QKeySequence, QShortcut

class Shortcuts(QObject):
    """Dictionary of key bindings {key:function}."""

    def __init__(self, window, bindings):
        super().__init__(window)
        self._shortcuts = []
        for key, slot in bindings.items():
            shortcut = QShortcut(QKeySequence(key), window)
            shortcut.activated.connect(slot)
            self._shortcuts.append(shortcut)


class FullScreenToggle(QObject):
    """Toggle full screen mode with button or key."""
    
    def __init__(self, window, button):
        super().__init__(window)
        self.window = window
        button.clicked.connect(self.toggle)

    def toggle(self):
        if self.window.isFullScreen():
            self.window.showNormal()
        else:
            self.window.showFullScreen()

    def exit(self):
        if self.window.isFullScreen():
            self.window.showNormal()