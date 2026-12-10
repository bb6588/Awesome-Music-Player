from bisect import bisect_right

def beat_interval(bpm, speed=1.0):
    """Calculate the time between beats in seconds."""

    return 60 / (bpm * speed)

def get_beat_number(position, bpm, beat_times):
    """Determine which beat the playback position has reached."""

    if len(beat_times) > 0:
        return bisect_right(beat_times, position)

    interval = beat_interval(bpm)

    return int(position / interval) + 1