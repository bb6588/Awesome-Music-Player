# Awesome Music Player (AMP)

# Awesome Music Player (AMP)

## Setup

### MAC USERS
You need to install mpv and ffmpeg for the player to work. Both can be installed using Homebrew. If you don't already have Homebrew installed, you can install it here: https://brew.sh/

Once Homebrew is installed, run the following in your terminal:

brew install mpv ffmpeg deno

Deno is used by yt-dlp for downloading media from YouTube. Unlike Windows, there is no need to manually download or move any of these files into the root directory.

### WINDOWS USERS
ffmpeg.exe is ginormous and compression can't get it under github's 100 mb limit. Download a distribution for your OS from here:
https://ffmpeg.org/download.html

Rename the ffmpeg folder to "ffmpeg-windows" and move to root. 

You will need to install libmpv-2.dll for mpv to work properly.

You can install most up-to-date release here:
https://github.com/mpv-player/mpv/releases

This was originally packed into a zip file in the root directory and check_requirements.py was meant to unzip libmpv-2.zip if you forgot to, but it was also too big. 

Once downloaded, locate libmpv-2.dll and move it to the root directory.

## Launching the music player

Before running, run:
    check_requirements.py 
to make sure you have everything you need. Windows users may have extra steps.

To launch, go to terminal and submit:
    python main.py

## Architecture:
UI -- user interface, playback controls, custom widgets, anything that interacts with the GUI (i.e. pause/play button, scroll playback timeline).
tools -- features that use python mpv, tools like the metronome and loop feature, these functions can be mapped to GUI buttons (in main.py) but do not require Pyside6 or Qt.
main.py -- connects functions to buttons, run script to launch player.
check_requirements.py -- checks all requirements are satisfied
tests -- checks the 

Required python packages:
PySide6
python-mpv
yt-dlp
librosa
