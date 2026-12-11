"""Keyboard shortcuts and full screen handling for the main window."""
from PySide6.QtCore import QObject
from PySide6.QtGui import QKeySequence, QShortcut

class Shortcuts(QObject):
    """Dictionary of key bindings {key:function}."""

    def __init__(self, window, bindings):
        """Initialize keyboard shortcuts for the main window"""
        super().__init__(window)
        self._shortcuts = []

        # Connect each key binding to its corresponding function in the main window
        for key, slot in bindings.items():
            shortcut = QShortcut(QKeySequence(key), window)
            shortcut.activated.connect(slot)
            self._shortcuts.append(shortcut)


class FullScreenToggle(QObject):
    """Toggle full screen mode with button or key."""
    
    def __init__(self, window, button):
        """Initialize full screen toggle with a button and main window."""
        super().__init__(window)
        self.window = window
        button.clicked.connect(self.toggle)

    def toggle(self):
        """Toggle between full screen and normal window mode."""
        if self.window.isFullScreen():
            self.window.showNormal()
        else:
            self.window.showFullScreen()

    def exit(self):
        """"Exit full screen mode if currently in full screen."""
        if self.window.isFullScreen():
            self.window.showNormal()