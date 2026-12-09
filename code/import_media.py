import os
import sys
import subprocess

def download_media(url, folder):
    os.makedirs(folder, exist_ok=True)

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

    file_path = result.stdout.strip()

    return file_path