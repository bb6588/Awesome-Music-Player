import os
import sys
import subprocess

def download_media(url, folder):
    """Download media from a URL using yt-dlp and return the file path"""
    os.makedirs(folder, exist_ok=True)

    # Use the current Python environment to run yt-dlp
    # Download one media file 
    command = [
        sys.executable,
        "-m", "yt_dlp",
        "--no-playlist",
        "--no-simulate",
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