import PyInstaller.__main__
import os
import sys
import shutil
import time

# --- MAIN CONFIGURATION ---
SCRIPT_NAME = "spy_bot.py"
EXE_NAME = "WindowsHealthMonitor"  # Final EXE output name
ICON_FILE = "shield.ico"
VERSION_FILE = "version_info.txt"
RESULT_FOLDER = "Bot Output"

# Additional asset files that MUST be bundled into the EXE
ASSETS = [
    "alarm.wav",
    "joko.wav",
    "banner.png"
]

# Libraries often missed by PyInstaller's auto-detection
HIDDEN_IMPORTS = [
    # pynput
    "pynput.keyboard._win32",
    "pynput.mouse._win32",
    # opencv
    "cv2",
    # pyautogui
    "pyautogui",
    "pyscreeze",
    # psutil
    "psutil",
    # requests
    "requests",
    # PIL / Pillow
    "PIL",
    "PIL._imaging",
    "PIL._tkinter_finder",
    "PIL.ImageGrab",
    # pywin32 sub-modules (CRITICAL — often missed)
    "win32api",
    "win32event",
    "win32clipboard",
    "winerror",
    "pythoncom",
    "win32con",
    "win32gui",
    # sounddevice
    "sounddevice",
    # numpy
    "numpy",
    # tkinter
    "tkinter",
    "_tkinter",
    # stdlib modules that are sometimes missed
    "zipfile",
    "wave",
]

def build():
    # Fix Windows console encoding to prevent errors on special characters
    if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass

    print(f"--- STARTING BUILD PROCESS: {EXE_NAME} ---")

    # 1. Clean old output folders to prevent conflicts
    folders_to_clean = ["build", "dist", RESULT_FOLDER]
    for folder in folders_to_clean:
        if os.path.exists(folder):
            print(f"[CLEAN] Removing {folder}...")
            try:
                if os.path.isdir(folder):
                    shutil.rmtree(folder)
                else:
                    os.remove(folder)
            except Exception as e:
                print(f"[WARN] Failed to clean {folder}: {e}")

    # 2. Ensure the main script file exists
    if not os.path.exists(SCRIPT_NAME):
        print(f"[ERROR] Script file not found: {SCRIPT_NAME}")
        return

    # 3. Prepare base PyInstaller parameters
    params = [
        SCRIPT_NAME,
        '--noconfirm',
        '--onefile',      # Bundle into a single executable file
        '--windowed',     # No black CMD window on launch
        f'--name={EXE_NAME}',
        # Redirect tmpdir to AppData to avoid AV blocks in %TEMP%
        f'--runtime-tmpdir={os.path.join(os.environ.get("LOCALAPPDATA", "."), "WinRTTemp")}',
    ]

    # 4. Attach icon file if it exists
    if os.path.exists(ICON_FILE):
        params.append(f'--icon={ICON_FILE}')

    # 5. Attach version info file if it exists
    if os.path.exists(VERSION_FILE):
        params.append(f'--version-file={VERSION_FILE}')

    # 6. Bundle asset files (audio, images, etc.)
    for asset in ASSETS:
        if os.path.exists(asset):
            params.append(f'--add-data={asset}{os.pathsep}.')
            print(f"[OK] Asset bundled: {asset}")
        else:
            print(f"[WARN] Asset not found: {asset} — related features may not work.")

    # 7. Add hidden imports
    for imp in HIDDEN_IMPORTS:
        params.append(f'--hidden-import={imp}')

    # 8. Run PyInstaller
    print("\n[BUILD] Bundling... (This may take 1–3 minutes)\n")
    try:
        PyInstaller.__main__.run(params)

        # 9. Post-build cleanup: rename output & remove temp folders
        # Small delay to let the OS release file locks (prevents Access Denied)
        time.sleep(3)

        if os.path.exists("dist"):
            # Rename with retry logic
            for i in range(5):
                try:
                    if os.path.exists(RESULT_FOLDER):
                        if os.path.isdir(RESULT_FOLDER):
                            shutil.rmtree(RESULT_FOLDER)
                        else:
                            os.remove(RESULT_FOLDER)
                    os.rename("dist", RESULT_FOLDER)
                    print(f"[OK] 'dist' folder renamed to '{RESULT_FOLDER}'")
                    break
                except Exception as e:
                    if i == 4: raise e
                    print(f"[WARN] Attempt {i+1} failed to rename folder, retrying...")
                    time.sleep(2)

        if os.path.exists("build"):
            shutil.rmtree("build")
            print("[CLEAN] 'build' folder removed.")

        spec_file = f"{EXE_NAME}.spec"
        if os.path.exists(spec_file):
            os.remove(spec_file)
            print(f"[CLEAN] Spec file removed: {spec_file}")

        print("\n" + "="*30)
        print(f"[SUCCESS] BUILD COMPLETED SUCCESSFULLY!")
        print(f"Check the '{RESULT_FOLDER}' folder for your file: {EXE_NAME}.exe")
        print("="*30)
    except Exception as e:
        print(f"[ERROR] Build failed: {e}")

if __name__ == "__main__":
    build()
