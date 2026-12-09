Instructions on operation will go here

Architecture:
UI -- user interface, playback controls, custom widgets, behavior that affects the GUI (i.e. pause/play button, scroll playback timeline).
code -- video playback features that use python mpv, tools like the metronome and loop feature, these functions can be mapped to GUI buttons (in main.py) but do not require Pyside6 or Qt.
main.py -- connects functions to buttons, run script to launch player.


WINDOWS USERS
You need to install libmpv-2.dll for this to work. It is too large for github to store. 
There is a zip file you can unpack, it needs to be in the root directory (same directory as main.py)


You can install most up-to-date release here:
https://github.com/mpv-player/mpv/releases

Also add ffmpeg. 

This readme should have a list of dependencies + instructions on how to install if we can't bundle them. 
