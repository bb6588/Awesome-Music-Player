from pathlib import Path
import mpv
import sys

sys.path.insert(0, "code")

from playback import load_media

player = mpv.MPV(vo="null", volume=40)
file_path = Path(__file__).resolve().parent / "Glass.aiff"
load_media(player, str(file_path))

player.wait_for_playback()
player.terminate()