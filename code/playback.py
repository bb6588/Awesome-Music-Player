def load_media(player, file_path, autoplay=True):
    """Load a media file into the mpv player"""
    """Load a media file into the mpv player"""
    player.pause = not autoplay
    player.play(file_path)

# def pause_play(player):
#    if player.pause:
#        player.pause = False
#    else:
#        player.pause = True


def set_speed(player, speed):
    """Set the playback speed of the player"""
    """Set the playback speed of the player"""
    player.speed = speed


def set_volume(player, volume):
    """Set the volume of the player"""
    """Set the volume of the player"""
    player.volume = volume


def skip_forward(player, seconds):
    """Skip forward by a specified number of seconds in the media file"""
    """Skip forward by a specified number of seconds in the media file"""
    current_time = player.time_pos
    duration = player.duration

    if current_time is None:
        return

    if duration is None:
        return

    new_time = current_time + seconds

    # Prevent skipping past the end of the media file
    # Prevent skipping past the end of the media file
    if new_time > duration:
        new_time = duration

    player.seek(new_time, "absolute")


def skip_backward(player, seconds):
    """Skip backward by a specified number of seconds in the media file"""
    """Skip backward by a specified number of seconds in the media file"""
    current_time = player.time_pos

    if current_time is None:
        return

    new_time = current_time - seconds

    # Prevent skipping to a time before the start of the media file
    # Prevent skipping to a time before the start of the media file
    if new_time < 0:
        new_time = 0

    player.seek(new_time, "absolute")


def seek(player, timestamp):
    """Seek to a specific timestamp in the media file"""
    duration = player.duration

    if duration is None:
        return

    if timestamp < 0:
        timestamp = 0

    elif timestamp > duration:
        timestamp = duration

    player.seek(timestamp, "absolute")


def get_audio_devices(player):
    """Return a list of available audio output devices"""
    devices = player.audio_device_list
    return devices


def set_audio_device(player, device_name):
    """"Set the audio output device for the player"""
    player.audio_device = device_name
