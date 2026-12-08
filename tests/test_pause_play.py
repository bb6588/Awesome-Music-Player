import mpv
import sys
import time

sys.path.insert(0, "code")

from playback import load_media, pause_play

player = mpv.MPV(vo="null", volume=40, loop_file="inf")

load_media(player, "/System/Library/Sounds/Glass.aiff")

time.sleep(3)

pause_play(player)
print("Paused:", player.pause)

time.sleep(3)

pause_play(player)
print("Paused:", player.pause)

time.sleep(3)

player.terminate()