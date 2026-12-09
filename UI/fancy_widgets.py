"""This file is for custom widgets (like the loop widget) and for appearance/function adjustments to the UI compiled from Qt Designer."""
from PySide6.QtCore import QEvent, QObject, Qt, QTimer
from PySide6.QtWidgets import QStyle, QStyleOptionSlider, QSlider, QMenu, QWidgetAction, QToolButton

class PausePlaySymbol(QObject):
    """Show pause button if currently playing and play symbol if currently paused."""

    def __init__(self, ui, player, parent=None):
        super().__init__(parent)
        self.ui = ui
        self.player = player

        self.ui.pause_play.setCheckable(True)
        self.ui.pause_play.toggled.connect(self.on_play_toggled)

    def on_play_toggled(self, playing: bool):
        """Update the button text and player state when the button is toggled."""
        self.ui.pause_play.setText("⏸" if playing else "▶")
        self.player.pause = not playing

    def set_playing(self, playing: bool):
        """Update the button state to paused/playing"""
        self.ui.pause_play.setChecked(playing)



class Timeline(QObject):
    """Sync slider on the timeline with position in video."""

    def __init__(self, slider, player, parent=None):
        super().__init__(parent)
        self.slider = slider
        self.player = player

        self.slider.setRange(0, 1000)
        self.slider.valueChanged.connect(self.seek_to_position)
        self.slider.installEventFilter(self)

        self.timer = QTimer(self)
        self.timer.setInterval(250)
        self.timer.timeout.connect(self.update_position)
        self.timer.start()

    def update_position(self):
        duration = self.player.duration
        current_time = self.player.time_pos

        has_duration = duration is not None and duration > 0
        self.slider.setEnabled(has_duration)
        if not has_duration or self.slider.isSliderDown():
            return

        position = 0 if current_time is None else round(
            current_time / duration * self.slider.maximum()
        )
        previous_signal_state = self.slider.blockSignals(True)
        try:
            self.slider.setValue(position)
        finally:
            self.slider.blockSignals(previous_signal_state)

    def seek_to_position(self, position):
        duration = self.player.duration
        if duration is None or duration <= 0:
            return

        timestamp = position / self.slider.maximum() * duration
        self.player.seek(timestamp, "absolute")

    # Override default qt slider behavior (which only moves the slider when you click on the current position and drag elsewhere.)
    def eventFilter(self, watched, event):
        """Registers click at any position on slider as a click intended to update slider position"""
        if watched is not self.slider or event.type() != QEvent.Type.MouseButtonPress:
            return super().eventFilter(watched, event)
        if event.button() != Qt.MouseButton.LeftButton:
            return super().eventFilter(watched, event)

        option = QStyleOptionSlider()
        option.initFrom(self.slider)
        option.orientation = Qt.Orientation.Horizontal
        option.minimum = self.slider.minimum()
        option.maximum = self.slider.maximum()
        option.sliderPosition = self.slider.sliderPosition()
        option.sliderValue = self.slider.value()
        option.upsideDown = self.slider.invertedAppearance() != (
            self.slider.layoutDirection() == Qt.LayoutDirection.RightToLeft
        )

        style = self.slider.style()
        handle = style.subControlRect(
            QStyle.ComplexControl.CC_Slider,
            option,
            QStyle.SubControl.SC_SliderHandle,
            self.slider,
        )
        if handle.contains(event.position().toPoint()):
            return super().eventFilter(watched, event)

        groove = style.subControlRect(
            QStyle.ComplexControl.CC_Slider,
            option,
            QStyle.SubControl.SC_SliderGroove,
            self.slider,
        )
        span = groove.width() - handle.width()
        if span <= 0:
            return super().eventFilter(watched, event)

        position = round(
            event.position().x() - groove.x() - handle.width() / 2
        )
        value = QStyle.sliderValueFromPosition(
            option.minimum, option.maximum, position, span, option.upsideDown
        )
        self.slider.setValue(value)
        return True

class VolumeSlider:
    def __init__(self, button, volume):
        self.menu = QMenu(button)

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(int(volume))
        self.slider.setMinimumWidth(150)

        self.action = QWidgetAction(self.menu)
        self.action.setDefaultWidget(self.slider)
        self.menu.addAction(self.action)

        button.setMenu(self.menu)
        button.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)