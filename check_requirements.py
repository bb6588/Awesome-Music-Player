"""Make sure the user has everything they need to run the program and describe any dependencies that are missing."""

import importlib
import os
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IS_WIN = sys.platform == "win32"
IS_MAC = sys.platform == "darwin"

# (import name, pip name)
PACKAGES = [
    ("PySide6", "PySide6"),
    ("mpv", "python-mpv"),
    ("yt_dlp", "yt-dlp"),
    ("librosa", "librosa"),
]

results = []


def report(ok, label, detail=""):
    results.append(ok)
    print(f"[{' OK ' if ok else 'FAIL'}] {label}" +
          (f" - {detail}" if detail else ""))
    return ok


def check_python():
    v = sys.version_info
    report(v >= (3, 9), "Python 3.9+", f"found {v.major}.{v.minor}.{v.micro}")


def check_main():
    report((ROOT / "main.py").is_file(), "main.py found")


def check_ffmpeg():
    if IS_WIN:
        path = ROOT / "ffmpeg-windows" / "bin" / "ffmpeg.exe"
    elif IS_MAC:
        path = ROOT / "ffmpeg-mac" / "ffmpeg"
    else:
        found = shutil.which("ffmpeg")
        report(bool(found), "ffmpeg (system PATH)", found or "not found")
        return

    rel = path.relative_to(ROOT)
    if not path.is_file():
        report(False, f"ffmpeg at {rel}", "not found")
    elif not IS_WIN and not os.access(path, os.X_OK):
        report(False, f"ffmpeg at {rel}",
               f'not executable; run: chmod +x "{path}"')
    else:
        report(True, f"ffmpeg at {rel}")


def check_libmpv_windows():
    """Check for libmpv-2.dll in the project root and make sure import mpv can find it by adding root to PATH. 
    If libmpv-2.dll not found, extract from the bundled zip file. Will only need to call this function for Windows, 
    since libmpv doesn't need the dll on other platforms."""
    dll = ROOT / "libmpv-2.dll"
    detail = ""

    if not dll.is_file():
        try:
            with zipfile.ZipFile(ROOT / "libmpv-2.zip") as z:
                z.extract("libmpv-2.dll", ROOT)
            detail = "extracted from libmpv-2.zip"
        except (OSError, zipfile.BadZipFile, KeyError) as e:
            report(False, "libmpv-2.dll",
                   f"missing, and extraction from libmpv-2.zip failed: {e}")
            return

    # Python 3.8+ doesn't search the CWD for DLLs; make the root discoverable
    os.environ["PATH"] = str(ROOT) + os.pathsep + os.environ.get("PATH", "")
    os.add_dll_directory(str(ROOT))
    report(True, "libmpv-2.dll", detail)


def check_ffmpeg_windows():
    """Only necessary on windows. This folder was also over 100 mb so we zipped it.
    Check for the ffmpeg-windows folder in the project root. If not found, extract it from the
    bundled ffmpeg-windows.zip."""
    folder = ROOT / "ffmpeg-windows"
    detail = ""

    if not folder.is_dir():
        try:
            with zipfile.ZipFile(ROOT / "ffmpeg-windows.zip") as z:
                # Handle both zip layouts: with or without a top-level "ffmpeg-windows/" folder
                has_top_folder = all(
                    n.split("/", 1)[0] == "ffmpeg-windows" for n in z.namelist()
                )
                z.extractall(ROOT if has_top_folder else folder)
            detail = "extracted from ffmpeg-windows.zip"
        except (OSError, zipfile.BadZipFile) as e:
            report(False, "ffmpeg-windows",
                   f"missing, and extraction from ffmpeg-windows.zip failed: {e}")
            return

    report(True, "ffmpeg-windows", detail)


def check_packages():
    """Check that all python package dependencies are installed. If any modules missing, print command to install with pip."""
    missing = []
    for module, pip_name in PACKAGES:
        try:
            importlib.import_module(module)
            report(True, f"{pip_name}")
        except ModuleNotFoundError as e:
            if e.name == module:
                report(False, f"{pip_name}", "not installed")
                missing.append(pip_name)
            else:  # installed, but one of its own dependencies is missing
                report(False, f"{pip_name}", f"missing dependency '{e.name}'")
                missing.append(e.name)
        except Exception as e:  # e.g. OSError when libmpv can't be loaded
            hint = ""
            if module == "mpv":
                if IS_MAC:
                    hint = " (try: brew install mpv)"
                elif not IS_WIN:
                    hint = " (install libmpv, e.g. apt install libmpv2)"
            report(False, f"Package {pip_name}",
                   f"import failed: {type(e).__name__}: {e}{hint}")

    if missing:
        print(
            f'\n  Install missing packages with:\n    "{sys.executable}" -m pip install {" ".join(missing)}\n')


def main():
    print(f"Checking project in: {ROOT}\n")
    check_python()
    check_main()
    if IS_WIN:
        check_libmpv_windows()   # must run before check_packages imports mpv
        check_ffmpeg_windows()
    check_ffmpeg()
    check_packages()

    ok = all(results)
    print("\nAll checks passed." if ok else "\nSome checks failed. Fix the items marked FAIL above.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
