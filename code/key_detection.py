import os
import sys
from pathlib import Path
import shutil
import subprocess
import tempfile
import librosa
import numpy as np
    
def ffmpeg_executable():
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

def detect_key(file_path):
    """Estimate the two most likely musical keys of a media file."""
    # We both play by ear, so we'd like to know the key of the song.
    # We return the two most likely keys since some keys share similar pitch distributions
    with tempfile.TemporaryDirectory() as folder:
        audio_path = os.path.join(folder, "audio.wav")

        command = [
            ffmpeg_executable(),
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

        harmonic_audio = librosa.effects.harmonic(audio)

        chroma = librosa.feature.chroma_cqt(
            y=harmonic_audio, sr=sample_rate
        )

        pitch_distribution = np.mean(chroma, axis=1)

        if np.std(pitch_distribution) < 0.000001:
            raise ValueError("Could not detect musical key.")

    notes = [
        "C", "C#/Db", "D", "D#/Eb", "E", "F",
        "F#/Gb", "G", "G#/Ab", "A", "A#/Bb", "B"
    ]

    # Krumhansl-Kessler key profiles
    major_profile = [
        6.35, 2.23, 3.48, 2.33, 4.38, 4.09,
        2.52, 5.19, 2.39, 3.66, 2.29, 2.88
    ]

    minor_profile = [
        6.33, 2.68, 3.52, 5.38, 2.60, 3.53,
        2.54, 4.75, 3.98, 2.69, 3.34, 3.17
    ]

    scores = {}

    for i in range(12):
        major = np.roll(major_profile, i)
        minor = np.roll(minor_profile, i)

        major_score = np.corrcoef(pitch_distribution, major)[0, 1]
        minor_score = np.corrcoef(pitch_distribution, minor)[0, 1]

        scores[notes[i] + " major"] = major_score
        scores[notes[i] + " minor"] = minor_score

    ranked_keys = sorted(scores, key=scores.get, reverse=True)

    return ranked_keys[0], ranked_keys[1]