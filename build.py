import os
import sys
import subprocess
import shutil
# ---------------- Configuration ----------------
SOURCE_FILE = "src/main.py"
ICON_FILE = "data/icon.ico"
EXECUTABLE_NAME = "Stepper Driver Calculator"
DIST_DIR = "dist"
BUILD_DIR = "build"
VENV_PIP = [sys.executable, "-m", "pip"]

# ---------------- Install dependencies ----------------
print("Installing dependencies...")
subprocess.check_call(VENV_PIP + ["install", "--upgrade", "pip"])
# subprocess.check_call(VENV_PIP + ["install", "-r", "requirements.txt"])
subprocess.check_call(VENV_PIP + ["install", "pyinstaller", "pillow"])

try:
    import tkinter
    # tkinter._test()  # optional: opens a small demo window
    print("Tkinter is available!")
except Exception as e:
    print("\nERROR: Tkinter is NOT available in this Python environment.\n")

    if sys.platform.startswith("win"):
        print("Windows fix:")
        print("- Install Python from https://www.python.org/downloads/")
        print("- Ensure 'tcl/tk and IDLE' is checked in the installer.\n")

    elif sys.platform.startswith("linux"):
        print("Linux fix:")
        print("Ubuntu/Debian:")
        print("  sudo apt install python3-tk")

    elif sys.platform.startswith("darwin"):
        print("macOS fix:")
        print("- Use python.org installer (Homebrew builds often exclude Tk)")
        print("  https://www.python.org/downloads/\n")

    print(f"Original error: {e}")
    sys.exit(1)

# ---------------- Clean old builds ----------------
print("Cleaning old builds...")
shutil.rmtree(DIST_DIR, ignore_errors=True)
shutil.rmtree(BUILD_DIR, ignore_errors=True)
for file in os.listdir("."):
    if file.endswith(".spec"):
        os.remove(file)

# ---------------- Determine add-data separator ----------------
sep = ";" if sys.platform.startswith("win") else ":"
add_data_option = f"{ICON_FILE}{sep}data"

# ---------------- Build executable ----------------
print(f"Building executable '{EXECUTABLE_NAME}' ...")
subprocess.check_call([
    sys.executable, "-m", "PyInstaller",
    "--onefile",
    "--windowed",
    f"--name={EXECUTABLE_NAME}",
    f"--add-data={add_data_option}",
    SOURCE_FILE
])

# ---------------- Cleanup ----------------
print("Cleaning up temporary build files...")
shutil.rmtree(BUILD_DIR, ignore_errors=True)
for file in os.listdir("."):
    if file.endswith(".spec"):
        os.remove(file)

print(f"Build complete! Executable is in '{DIST_DIR}/{EXECUTABLE_NAME}'")
