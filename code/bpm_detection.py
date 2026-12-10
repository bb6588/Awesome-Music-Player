import os
import subprocess
import tempfile
import librosa
import numpy as np


def detect_bpm(file_path):
    """Detect the BPM and beat timestamps of a media file."""

    with tempfile.TemporaryDirectory() as folder:
        audio_path = os.path.join(folder, "audio.wav")

        command = [
            "ffmpeg",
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
            y=audio, sr=sample_rate
        )

        bpm = float(np.asarray(tempo).item())

        beat_times = librosa.frames_to_time(
            beat_frames, sr=sample_rate
        )

        if bpm <= 0 or len(beat_times) == 0:
            raise ValueError("Could not detect BPM.")

        return bpm, beat_times.tolist()