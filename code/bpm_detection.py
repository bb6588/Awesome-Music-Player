from email.mime import audio
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
import librosa
import numpy as np
import soundfile as sf

# number of samples per frame for beat detection
# default is 512, shortening hop length for better accuracy
hop_length = 256

# Make sure ffmpeg is available; windows and mac use different distributions.
def _ffmpeg_executable():
    project_dir = Path(__file__).resolve().parent.parent
    if os.name == "nt":
        bundled_path = project_dir / "ffmpeg-windows" / "bin" / "ffmpeg.exe"
    elif sys.platform == "darwin":
        bundled_path = project_dir / "ffmpeg-mac" / "ffmpeg"
    else:
        bundled_path = None
        linuxerrormessage= (
            "If you're using Linux go set ffmpeg in your PATH. "
             )
        print(linuxerrormessage)
        raise RuntimeError(linuxerrormessage)

    if bundled_path is not None and bundled_path.is_file():
        return str(bundled_path)

    executable = shutil.which("ffmpeg")
    if executable is None:
        raise FileNotFoundError(
            "FFmpeg was not found. Add it to PATH or place the bundled executable "
            "in the platform-specific ffmpeg folder."
        )
    return executable


def detect_bpm(file_path):
    """Detect the BPM and beat timestamps of a media file."""

    with tempfile.TemporaryDirectory() as folder:
        audio_path = os.path.join(folder, "audio.wav")

        command = [
            _ffmpeg_executable(),
            "-i", file_path,
            "-vn",
            "-ac", "1",
            "-ar", "22050",
            audio_path
        ]

        subprocess.run(
            command, capture_output=True, check=True
        )

        audio, sample_rate = librosa.load(audio_path)

        tempo, beat_frames = librosa.beat.beat_track(
            y=audio, sr=sample_rate, hop_length=hop_length)

        bpm = float(np.asarray(tempo).item())

        beat_times = librosa.frames_to_time(
            beat_frames, sr=sample_rate, hop_length=hop_length
        )

        if bpm <= 0 or len(beat_times) == 0:
            raise ValueError("Could not detect BPM.")

        #diagnostic; if metronome out of sync,
        # clicks = librosa.clicks(times=beat_times, sr=sample_rate, length=len(audio))
        # sf.write("check.wav", audio + clicks, sample_rate)

        duration = len(audio) / sample_rate
        print("bpm:", bpm)
        print("bpm from beat_times:", 60 / np.median(np.diff(beat_times)))
        print("beats found:", len(beat_times), "expected:", duration * bpm / 60)
        return bpm, beat_times.tolist()