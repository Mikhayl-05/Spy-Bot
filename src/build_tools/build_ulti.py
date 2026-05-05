import PyInstaller.__main__
import os
import sys
import shutil
import time

# --- MAIN CONFIGURATION ---
SCRIPT_NAME = "spy_bot_ulti.py"
EXE_NAME = "Spy Bot Ulti"  # Final EXE output name
ICON_FILE = "shield.ico"
VERSION_FILE = "version_info.txt"
RESULT_FOLDER = "Spy bot ulti"

# Additional asset files that MUST be bundled into the EXE
ASSETS = [
    "alarm.wav",
    "joko.wav",
    "banner.png"
]

# Libraries often missed by PyInstaller's auto-detection
HIDDEN_IMPORTS = [
    "pynput.keyboard._win32",
    "pynput.mouse._win32",
    "cv2",
    "pyautogui",
    "pyscreeze",
    "psutil",
    "requests",
    "PIL",
    "PIL._imaging",
    "PIL._tkinter_finder",
    "PIL.ImageGrab",
    "win32api",
    "win32event",
    "win32clipboard",
    "winerror",
    "pythoncom",
    "win32con",
    "win32gui",
    "sounddevice",
    "numpy",
    "tkinter",
    "_tkinter",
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

    print(f"--- STARTING ULTIMATE BUILD: {EXE_NAME} ---")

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
    # Using --onedir instead of --onefile for better stability and fewer false-positive AV detections
    params = [
        SCRIPT_NAME,
        '--noconfirm',
        '--onedir',       # One-directory mode (more stable, fewer AV flags than --onefile)
        '--windowed',     # No black CMD window on launch
        f'--name={EXE_NAME}',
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
            print(f"[WARN] Asset not found: {asset}")

    # 7. Add hidden imports
    for imp in HIDDEN_IMPORTS:
        params.append(f'--hidden-import={imp}')

    # 8. Run PyInstaller
    print("\n[BUILD] Bundling Ultimate version... Please wait...\n")
    try:
        PyInstaller.__main__.run(params)

        # 9. Post-build cleanup: move output & remove temp folders
        time.sleep(3)

        if os.path.exists("dist"):
            # In --onedir mode, the actual folder is at dist/<EXE_NAME>
            dist_folder_target = os.path.join("dist", EXE_NAME)
            if os.path.exists(dist_folder_target):
                # Move that folder out and rename it to RESULT_FOLDER
                for i in range(5):
                    try:
                        if os.path.exists(RESULT_FOLDER):
                            shutil.rmtree(RESULT_FOLDER)
                        shutil.move(dist_folder_target, RESULT_FOLDER)
                        print(f"[OK] Output folder moved to '{RESULT_FOLDER}'")
                        break
                    except Exception as e:
                        if i == 4: raise e
                        print(f"[WARN] Attempt to move folder failed, retrying... {e}")
                        time.sleep(2)
            
            # Remove leftover dist folder if empty
            try: shutil.rmtree("dist")
            except: pass

        if os.path.exists("build"):
            shutil.rmtree("build")

        spec_file = f"{EXE_NAME}.spec"
        if os.path.exists(spec_file):
            os.remove(spec_file)

        print("\n" + "="*40)
        print(f"[SUCCESS] ULTIMATE BUILD COMPLETED!")
        print(f"Check the folder: '{RESULT_FOLDER}'")
        print("="*40)
    except Exception as e:
        print(f"[ERROR] Build failed: {e}")

if __name__ == "__main__":
    build()
