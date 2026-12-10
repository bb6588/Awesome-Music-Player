"""Controls loop for video; can loop entire video, or an A-B section"""
from PySide6.QtCore import QObject, Signal

MIN_LOOP_SECONDS = 0.25 # loop has to be at  least 0.25 seconds

def format_time(seconds):
    minutes, secs = divmod(seconds, 60)
    return f"{int(minutes)}:{int(secs):04.1f}"

class LoopControls(QObject):
    """Connects loop_videos and AB_loop buttons to mpv
    loop_video: loops the entire video 
    AB_loop: first click sets point A, second click sets point B. Clicking again will clear the loop."""

    OFF, A_SET, AB_LOOPING = range(3) 

    status_message = Signal(str)  # send status messages to status bar

    def __init__(self, loop_button, ab_button, player, parent=None):
        super().__init__(parent)
        self.loop_button = loop_button
        self.ab_button = ab_button
        self.player = player
        #self.loop_button.clicked.connect(self.toggle_loop)
        #self.ab_button.clicked.connect(self.toggle_ab_loop)

        # No loop active on startup
        self.state = self.OFF

        #  No points set on startup
        self.point_a = None
        self.point_b = None
        self.player.loop_file = "no"

        # Loop button checkable
        self.loop_button.setCheckable(True)
        self.loop_button.setChecked(False)
        self.loop_button.toggled.connect(self.on_loop_toggled)
        # AB_loop button checkable
        self.ab_button.setCheckable(True)
        self.ab_button.clicked.connect(self.on_ab_clicked)
        self.update_ab_button()
        
    def on_loop_toggled(self, enabled):
        # mpv loop_file property; no means no loop, inf means loop indefinitely
        self.player.loop_file = "inf" if enabled else "no"
        self.status_message.emit("Loop on" if enabled else "Loop off")

    def advance_ab(self):
        """Advance A-B loop state in order: OFF, A_SET, AB_LOOPING, OFF"""
        if self.state == self.AB_LOOPING:
            self.reset()
            self.status_message.emit("A-B loop cleared")
            return

        position = self.player.time_pos
        if position is None:
            self.status_message.emit("Load media before setting an A-B loop")
            return

        # If state == OFF, click will mark A
        if self.state == self.OFF:
            self.point_a = position
            self.state = self.A_SET
            self.status_message.emit(f"A set at {format_time(position)}. Click again to set B.")
            return

        # If state == A_SET: click will set B
        if position < self.point_a + MIN_LOOP_SECONDS:
            self.status_message.emit("B must be after A. Move forward and click again.")
            return
        self.player.ab_loop_a = self.point_a
        self.player.ab_loop_b = position
        self.player.seek(self.point_a, "absolute")  # start the loop right away
        self.state = self.AB_LOOPING
        self.status_message.emit(
            f"Loop {format_time(self.point_a)} to {format_time(position)}. Click again to clear."
        )

    def on_ab_clicked(self):
        """Tie click action to advance A-B loop function, then update button"""
        try:
                self.advance_ab()
        finally:
                # A click toggles a checkable button by itself; put it back in line with our state.
                self.update_ab_button()     
    
    def reset(self):
        """Clear the A-B loop"""
        self.player.ab_loop_a = "no"
        self.player.ab_loop_b = "no"
        self.point_a = None
        self.state = self.OFF
        self.update_ab_button()


    def update_ab_button(self):
        """Update A-B loop button on UI to match current state"""
        self.ab_button.setChecked(self.state != self.OFF)