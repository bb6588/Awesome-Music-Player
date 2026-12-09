def load_media(player, file_path, autoplay=True):
    player.pause = not autoplay
    player.play(file_path)

#def pause_play(player):
#    if player.pause:
#        player.pause = False
#    else:
#        player.pause = True

def set_speed(player, speed):
    player.speed = speed

def set_volume(player, volume):
    player.volume = volume

def skip_forward(player, seconds):
    current_time = player.time_pos
    duration = player.duration

    if current_time is None:
        return
    
    if duration is None:
        return
    
    new_time = current_time + seconds

    if new_time > duration:
        new_time = duration

    player.seek(new_time, "absolute")

def skip_backward(player, seconds):
    current_time = player.time_pos

    if current_time is None:
        return
    
    new_time = current_time - seconds

    if new_time < 0:
        new_time = 0

    player.seek(new_time, "absolute")

def seek(player, timestamp):
    duration = player.duration

    if duration is None:
        return
    
    if timestamp < 0:
        timestamp = 0
    
    elif timestamp > duration:
        timestamp = duration

    player.seek(timestamp, "absolute")

def get_audio_devices(player):
    devices = player.audio_device_list
    return devices

def set_audio_device(player, device_name):
    player.audio_device = device_name