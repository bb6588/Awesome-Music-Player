import os
from PySide6.QtCore import QObject, QTimer, QUrl, Qt
from PySide6.QtMultimedia import QSoundEffect

from metronome import get_beat_number


class Metronome(QObject):
    """Control metronome sound and timing."""

    def __init__(self, parent=None):
        """Initialize the metronome with a sound effect and timer."""
        """Initialize the metronome with a sound effect and timer."""
        super().__init__(parent)

        folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        click_path = os.path.join(folder, "assets", "metronome_click.wav")

        # offset in seconds to adjust for audio delay.
        # If metronome is late, increase this value;
        # if early, decrease it.
        self.user_offset = 0.05
        self.sound = QSoundEffect(self)
        self.sound.setVolume(0.5)  # goes from 0.0 to 1.0, decreased a little

        self.sound.setSource(QUrl.fromLocalFile(click_path))
        self.beats_2_and_4 = False  # if True, only click on beats 2 and 4;
        # We don't always want to practice with metronome on the downbeats (1 and 3)
        # because those are the important ones you should have internalized.
        # For ear training, clicks on 2 and 4 to confirm you're keeping time.

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self.update_beat)

    def click(self):
        """Play the metronome click sound."""
        """Play the metronome click sound."""
        self.sound.play()

    def start(self, bpm, player, beat_times):
        """Initialize the metronome with BPM, player, and beat timestamps, and start the timer."""
        """Initialize the metronome with BPM, player, and beat timestamps, and start the timer."""
        self.bpm = bpm
        self.player = player
        self.beat_times = beat_times
        self.last_beat = None
        self.last_position = None
        self.timer.start(10)

    def set_offset_in_ms(self, user_offset_ms):
        """Convert the metronome offset from milliseconds to seconds and store it."""
        self.user_offset = user_offset_ms / 1000.0

    def update_beat(self):
        """Update the metronome beat based on the current playback position."""
        position = self.player.time_pos

        # Reset beat tracking when media is unavailable, paused, or seeking
        # to avoid false clicks when playback resumes
        if position is None or self.player.pause or self.player.seeking:
            self.last_beat = None
            self.last_position = None
            return

        # Adjust the latency offset according to the playback speed
        speed = self.player.speed or 1.0
        beat = get_beat_number(
            position, self.bpm, self.beat_times,
            offset=self.user_offset * speed,
        )

        if self.last_position is not None:
            difference = position - self.last_position

            if 0 <= difference <= 0.5:
                if self.last_beat is not None and beat > self.last_beat:
                    if not self.beats_2_and_4 or beat % 2 == 0:
                        self.click()

        self.last_beat = beat
        self.last_position = position

    def stop(self):
        """Stop the metronome timer and sound."""
        self.timer.stop()
        self.sound.stop()
