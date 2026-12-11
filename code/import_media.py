import os
import shutil
import sys
import subprocess
from pathlib import Path


def _ffmpeg_executable():
    project_dir = Path(__file__).resolve().parent.parent
    if os.name == "nt":
        bundled_path = project_dir / "ffmpeg-windows" / "bin" / "ffmpeg.exe"
    elif sys.platform == "darwin":
        bundled_path = project_dir / "ffmpeg-mac" / "ffmpeg"
    else:
        bundled_path = None
        linuxerrormessage = (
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


def download_media(url, folder):
    """Download media from a URL using yt-dlp and return the file path"""
    """Download media from a URL using yt-dlp and return the file path"""
    os.makedirs(folder, exist_ok=True)

    ffmpeg_path = _ffmpeg_executable()

    # Use the current Python environment to run yt-dlp
    # Download one media file
    command = [
        sys.executable,
        "-m", "yt_dlp",
        "--no-playlist",
        "--no-simulate", "--ffmpeg-location", ffmpeg_path,
        # download best quality audio/video
        "-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]+bestaudio/best",
        "--merge-output-format", "mp4/mkv",  # merge audio and video into one file
        "--print", "after_move:filepath",
        "-P", folder,
        "--", url
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    # Extract the file path from the output of yt-dlp
    file_path = result.stdout.strip()

    return file_path
