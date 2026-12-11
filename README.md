# Awesome Music Player (AMP)

To launch, run:
python main.py

Architecture:
UI -- user interface, playback controls, custom widgets, anything that interacts with the GUI (i.e. pause/play button, scroll playback timeline).
tools -- features that use python mpv, tools like the metronome and loop feature, these functions can be mapped to GUI buttons (in main.py) but do not require Pyside6 or Qt.
main.py -- connects functions to buttons, run script to launch player.

Required python packages:
PySide6
python-mpv
yt-dlp
librosa

WINDOWS USERS
You need to install libmpv-2.dll for this to work. It is too large for github to store. 
There is a zip file you can unpack, it needs to be in the root directory (same directory as main.py)

You can install most up-to-date release here:
https://github.com/mpv-player/mpv/releases

It's the same case for ffmpeg; if you do not already have it set in your PATH, it is bundled as a zip file. Unzip ffmpeg-windows.zip (in this root directory) before use. Running check_requirements.py will automatically extract ffmpeg and the dll if you haven't opened the zips.

MAC USERS
You need to install mpv and ffmpeg for the player to work. Both can be installed using Homebrew. If you don't already have Homebrew installed, you can install it here: https://brew.sh/

Once Homebrew is installed, run the following in your terminal:

brew install mpv ffmpeg deno

Deno is used by yt-dlp for downloading media from YouTube. Unlike Windows, there is no need to manually download or move any of these files into the root directory.