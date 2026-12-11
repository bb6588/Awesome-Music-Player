import ctypes
import mpv

from PySide6.QtCore import Signal, Qt
from PySide6.QtOpenGLWidgets import QOpenGLWidget


class MacVideoWidget(QOpenGLWidget):
    """Render mpv video inside a Qt widget on macOS."""

    frame_ready = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.player = mpv.MPV(
            vo="libmpv",
            keep_open="yes",
            hr_seek="yes",
            audio_pitch_correction="yes"
        )

        self.renderer = None

        self.opengl = ctypes.CDLL(
            "/System/Library/Frameworks/OpenGL.framework/OpenGL"
        )

        self.get_proc = mpv.MpvGlGetProcAddressFn(
            self.get_proc_address
        )

        self.frame_ready.connect(
            self.update, Qt.ConnectionType.QueuedConnection
        )

    def get_proc_address(self, context, name):
        """Locate the OpenGL functions required by mpv."""
        function = getattr(self.opengl, name.decode(), None)
        return ctypes.cast(function, ctypes.c_void_p).value

    def initializeGL(self):
        """Initialize mpv's video rendering context."""
        self.renderer = mpv.MpvRenderContext(
            self.player,
            "opengl",
            opengl_init_params={
                "get_proc_address": self.get_proc
            }
        )

        self.renderer.update_cb = self.frame_ready.emit

    def paintGL(self):
        """Render the current video frame inside the widget."""
        if self.renderer is None:
            return

        ratio = self.devicePixelRatioF()

        self.renderer.render(
            opengl_fbo={
                "fbo": self.defaultFramebufferObject(),
                "w": round(self.width() * ratio),
                "h": round(self.height() * ratio)
            },
            flip_y=True
        )

    def release_renderer(self):
        """Release rendering resources before terminating mpv."""
        if self.renderer is not None:
            self.makeCurrent()
            self.renderer.update_cb = None
            self.renderer.free()
            self.renderer = None
            self.doneCurrent()
