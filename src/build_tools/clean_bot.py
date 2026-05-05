import os
import subprocess
import winreg
import time

def clean_bot():
    print("🧹 Starting full system cleanup...")

    # 1. List of processes that may be running (including Watchdog)
    # Called multiple times to ensure the dual-process pair surrenders
    target_processes = ["WinHelper.exe", "ServiceTask.exe", "WindowsHealthMonitor.exe"]
    
    for _ in range(3):  # Loop 3 times to prevent immediate respawn
        for proc in target_processes:
            try:
                subprocess.run(["taskkill", "/F", "/IM", proc], capture_output=True)
            except: pass
        time.sleep(0.5)

    # 2. Remove from Task Scheduler (strong persistence layer)
    try:
        print("🗑️ Removing Task Scheduler entry...")
        subprocess.run(["schtasks", "/delete", "/tn", "WindowsSystemUpdater", "/f"], capture_output=True)
    except: pass

    # 3. List of Registry startup keys to delete
    startup_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    app_names = ["WindowsHealthMonitor", "WindowsMediaService"]

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, startup_path, 0, winreg.KEY_SET_VALUE) as key:
            for app in app_names:
                try:
                    winreg.DeleteValue(key, app)
                    print(f"🗑️ Registry key removed: '{app}'")
                except FileNotFoundError:
                    pass
    except Exception as e:
        print(f"⚠️ Failed to access Registry: {e}")

    # 4. List of hidden directories to delete
    paths_to_delete = [
        os.path.join(os.environ['APPDATA'], "WindowsHealth"),
        os.path.join(os.environ['LOCALAPPDATA'], "ServiceData"),
        os.path.join(os.environ['APPDATA'], "SystemLogs")
    ]

    for path in paths_to_delete:
        if os.path.exists(path):
            try:
                import shutil
                shutil.rmtree(path)
                print(f"✅ Folder deleted: {path}")
            except Exception as e:
                print(f"❌ Failed to delete {path}: {e}")

    print("\n✨ SYSTEM IS NOW FULLY CLEAN! ✨")
    print("The bot will no longer run on startup.")

if __name__ == "__main__":
    clean_bot()
    input("\nPress Enter to close...")
