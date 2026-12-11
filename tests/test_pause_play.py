import mpv
import sys
import time
from pathlib import Path

sys.path.insert(0, "code")

from playback import load_media

player = mpv.MPV(vo="null", volume=40, loop_file="inf")

file_path = Path(__file__).resolve().parent / "Glass.aiff"
load_media(player, str(file_path))

time.sleep(3)
player.pause = not player.pause
print("Paused:", player.pause)

time.sleep(3)
player.pause = not player.pause
print("Paused:", player.pause)

time.sleep(3)
player.terminate()