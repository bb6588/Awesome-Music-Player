TO-DO LIST:
# Behavior/controls when video ends:
- Pause/pause button still toggled as if playback active, update this when playback ends
-- if clicked in this state, have it replay from the start. 
- If the video ends and you click somewhere  on the timeline, it should autoplay from that point. Should be simple after fixing play toggle behavior

# Button function
- add volume slider + connect
- add metronome button to playback controls
- add count-in button? or in preferences add a checkbox "count in before playback"? 
- set loop queue dock to be hidden from the start, clicking q will open 
- implement full screen mode 
- select audio device -- menu needed? 
- hide scrollbar after x seconds setting was intended for full screen like how it'll disappear in youtube until you mouse-over.
---- I don't know if I want to hide scroll bar in full screen though. This is not a priority at all.

- default window size -- should it be larger? Aspect ratio?

- "open recent" button?.
- separate loop button for looping the entire video?

# Icons

--- Metronome, pause button (unicode currently displays as emoji), full screen, queue, countin button.
---- play button unicode defaults to an emoji when I run program

# Tests
- I feel like you can generally tell if things are working by running the program and testing, maybe some flat checks for if video playback works right or anything that gets tedious. 