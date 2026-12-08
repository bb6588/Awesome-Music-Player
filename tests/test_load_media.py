import mpv
import sys

sys.path.insert(0, "code")

from playback import load_media

player = mpv.MPV(vo="null", volume=40)
load_media(player, "/System/Library/Sounds/Glass.aiff")

player.wait_for_playback()
player.terminate()