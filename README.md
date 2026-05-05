<div align="center">
  <img src="assets/banner.png" alt="Spy Bot Ultimate Banner" width="100%">
  
  <h1>🛡️ SPY BOT ULTIMATE</h1>
  <p><b>Advanced Stealth Remote Administration Tool (RAT) via Telegram</b></p>

  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
  [![Platform](https://img.shields.io/badge/Platform-Windows-lightblue.svg)](https://www.microsoft.com/windows)
  [![License](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/Mikhayl-05/Spy-Bot/blob/main/LICENSE)
  [![Repository](https://img.shields.io/badge/Repo-GitHub-lightgrey.svg)](https://github.com/Mikhayl-05/Spy-Bot)
  [![Status](https://img.shields.io/badge/spy__bot__ulti.py-BUGGY%20%E2%9A%A0%EF%B8%8F-red.svg)](#-known-issues--help-wanted)
  
  <p><i>A powerful, Python-based stealth monitoring and remote administration system controlled entirely through a Telegram Bot interface. Designed with advanced Anti-Analysis, Persistence, and Troll mechanisms for Windows.</i></p>

  ---
  
  **[Features](#-key-features) • [All Commands](#-complete-telegram-command-reference) • [Setup Guide](#-step-by-step-setup-guide) • [File Structure](#-repository-structure) • [Known Issues](#-known-issues--help-wanted) • [Disclaimer](#%EF%B8%8Flegal-disclaimer)**

</div>

> [!CAUTION]
> ### ⚠️ LEGAL DISCLAIMER
> This project is created strictly for **educational purposes, malware analysis training, and authorized security testing**. The author is NOT responsible for any misuse, damage, or illegal activities caused by this software. By using this software, you agree to take full responsibility for your actions. **Do not deploy this on devices you do not own or have explicit written permission to test.**

---

## 🌟 Key Features

Spy Bot Ultimate is packed with an extensive array of capabilities, organized across five domains:

| Domain | Highlights |
| :--- | :--- |
| 👁️ **Silent Surveillance** | Screenshot, hidden webcam snap, motion detection camera, microphone tapping |
| ⌨️ **Deep Keylogging** | Full keystroke capture, clipboard monitor, smart keyword alerts with auto-screenshot |
| 💻 **Remote System Control** | CMD shell, PowerShell, process manager, brightness control, WiFi password dump |
| 📂 **File Operations** | Remote file explorer, file theft, folder zipper, file injection from Telegram |
| 🎭 **Premium Troll Suite** | BSOD faker, fake Windows Update, rickroll spam, ghost typer, crazy mouse, siren alarm, and more |

---

## ⚠️ Known Issues & Help Wanted

> [!WARNING]
> ### 🐛 `spy_bot_ulti.py` — Currently Broken / Many Errors
>
> The **Ultimate version** (`spy_bot_ulti.py`) is still a **work in progress** and currently contains **many unresolved bugs and errors**. It may crash, fail to compile, or behave unexpectedly in certain environments.
>
> **If you are a developer and you manage to fix, improve, or remake this script**, I would genuinely appreciate your help! Please consider:
>
> - 🐛 Opening an **Issue** or **Pull Request** on this repo
> - 🏷️ **Tagging me on social media** so I can see your work:
>   - **X (Twitter):** [@mhmyl_](https://x.com/mhmyl_)
>   - **Instagram:** [@mhmyl_](https://instagram.com/mhmyl_)
>   - **TikTok:** [@mhmyl_](https://tiktok.com/@mhmyl_)
>
> Any contribution, fork, fix, or remake is massively appreciated! 🙏

---

## 📋 Complete Telegram Command Reference

Below is **every single command** available in `spy_bot_ulti.py`, organized by category.

### 👁️‍🗨️ Monitoring & Surveillance

| Command | Usage | Description |
| :--- | :--- | :--- |
| `/screenshot` | `/screenshot` | Silently captures the active screen and uploads the image to your Telegram chat |
| `/cam` | `/cam` | Takes a hidden single snapshot from the target's default webcam |
| `/dekam` | `/dekam` | **Toggle** — Activates motion-detection mode on the webcam; auto-sends a photo whenever movement is detected |
| `/dengar` | `/dengar [seconds]` | Secretly records audio from the target's microphone for the specified duration and sends it as a voice note |
| `/log` | `/log` | Retrieves the current keylogger log file containing all captured keystrokes and clipboard data |
| `/clip` | `/clip` | Reads and sends the current contents of the target's clipboard |
| `/setclip` | `/setclip [text]` | Silently replaces the target's clipboard content with any text you specify |
| `/locate` | `/locate` | Detects the target's approximate location (city, ISP, coordinates) via IP geolocation and generates a Google Maps link |
| `/process` | `/process` | Lists the top 10 running processes sorted by CPU usage |

### 📂 File Explorer & Exfiltration

| Command | Usage | Description |
| :--- | :--- | :--- |
| `/ls` | `/ls [path]` | Browse directories on the target machine. Use `/ls` with no argument to list all drives |
| `/download` | `/download [full path]` | Downloads any file from the target PC directly to your Telegram chat |
| `/steal` | `/steal [extension]` | Searches Desktop and Documents for all files with the given extension (e.g. `.pdf`, `.docx`) and zips & sends them all |
| `/zipfolder` | `/zipfolder [path]` | Compresses an entire folder into a ZIP archive and sends it to you |
| `/playaudio` | `Reply to audio + /playaudio` | Downloads the audio file you replied to and plays it silently on the target's speakers |
| `/sendfile` | `Reply to file + /sendfile [path]` | Injects a file from your Telegram chat directly onto the target machine at the specified path |

### 💻 System Control

| Command | Usage | Description |
| :--- | :--- | :--- |
| `/spec` | `/spec` | Reports current RAM and CPU usage percentages |
| `/fullspec` | `/fullspec` | Generates and sends a full hardware report as a `.txt` file (OS, CPU, GPU, RAM, Disk, Battery) |
| `/uptime` | `/uptime` | Shows how long the target PC has been running since its last boot |
| `/wifi` | `/wifi` | Scans nearby WiFi networks and dumps all saved WiFi passwords |
| `/netstat` | `/netstat` | Lists all active ESTABLISHED network connections |
| `/brightness` | `/brightness [0-100]` | Remotely adjusts the target's screen brightness level |
| `/cmd` | `/cmd [command]` | Executes any Windows CMD command invisibly and returns the output |
| `/ps` | `/ps [command]` | Executes any PowerShell command and returns the output |
| `/web` | `/web [url]` | Silently opens any URL in the target's default browser |
| `/taskkill` | `/taskkill [process.exe]` | Forcefully kills a running process by name (e.g. `/taskkill chrome.exe`) |
| `/shutdown` | `/shutdown` | Initiates a system shutdown on the target machine in 5 seconds |
| `/lock` | `/lock` | Instantly locks the target's Windows session (lock screen) |

### 🎭 Premium Troll Suite

| Command | Usage | Description |
| :--- | :--- | :--- |
| `/screenrec` | `/screenrec [seconds]` | Records the target's screen for the specified duration and sends the video file |
| `/freeze` | `/freeze [seconds]` | Completely freezes the target's mouse and suppresses keyboard input for the specified duration |
| `/crazymouse` | `/crazymouse [seconds]` | Makes the target's mouse cursor move wildly and randomly around the screen |
| `/wallpaper` | `Send photo + caption /wallpaper` | Changes the target's desktop wallpaper to any image you send |
| `/volume` | `/volume max` or `/volume mute` | Blasts the volume to maximum or silently mutes the target's system audio |
| `/say` | `/say [text]` | Makes the target's laptop speak any text aloud using Windows TTS (text-to-speech) |
| `/popup` | `/popup [text]` | Forces a system-modal popup message to appear on top of everything on the target's screen |
| `/popimg` | `Reply to photo + /popimg [caption]` | Displays an image in a forced topmost popup window on the target's screen |
| `/bsod` | `/bsod` | Launches a realistic fake Blue Screen of Death with animated loading percentage |
| `/alarm` | `/alarm` | **Toggle** — Triggers a maximum-volume looping siren that cannot be muted by the user |
| `/monitoff` | `/monitoff` | Instantly turns off the target's physical monitor display |
| `/eject` | `/eject` | Opens the CD/DVD-ROM tray on the target machine |
| `/spamkey` | `/spamkey [key] [count]` | Rapidly presses a keyboard key the specified number of times |
| `/fakeupdate` | `/fakeupdate` | Opens a realistic fake Windows 11 update page in the target's browser |
| `/playbeep` | `/playbeep` | Triggers a series of loud, annoying motherboard-style system beeps |
| `/fakerror` | `/fakerror` | **Toggle** — Floods the target's screen with fake fatal system error popups in a loop |
| `/rickroll` | `/rickroll` | Opens 5 Rick Astley YouTube tabs simultaneously in the target's browser |
| `/ghost` | `/ghost [text]` | Opens Notepad and types out your text character-by-character, like a ghost |
| `/swapmouse` | `/swapmouse` | **Toggle** — Swaps the left and right mouse button functions |
| `/speakkeys` | `/speakkeys` | **Toggle** — Makes the target's computer read out every keystroke they type via TTS |
| `/blockweb` | `/blockweb [keyword]` | **Toggle** — Any browser window whose title contains the keyword is automatically minimized |
| `/hideicons` | `/hideicons` | **Toggle** — Makes all desktop icons disappear (and reappear) like magic |
| `/hidetaskbar` | `/hidetaskbar` | **Toggle** — Makes the Windows taskbar completely vanish |

### ⚙️ Config, Persistence & Power

| Command | Usage | Description |
| :--- | :--- | :--- |
| `/start` | `/start` | Shows the full interactive main menu with all commands listed |
| `/menu` | `/menu` | Alias for `/start` |
| `/list` | `/list` | Shows all currently online bots with their PC IDs and activation status |
| `/rename` | `/rename [NAME]` | Gives a custom name/ID to the target PC. Required for multi-target control |
| `/update` | `/update [URL]` | Downloads a new bot `.exe` from a URL, validates it, and hot-swaps itself with zero downtime |
| `/startup` | `/startup` | Injects the bot into the Windows Registry startup to survive reboots |
| `/unstartup` | `/unstartup` | Removes the bot's Registry startup entry |
| `/persist` | `/persist` | Registers the bot as a Windows Task Scheduler job (more resilient than Registry startup) |
| `/restart` | `/restart` | Kills and relaunches the bot process (useful after config changes) |
| `/cleanbot` | `/cleanbot` | **Self-Destruct** — Removes all bot files, Registry keys, Task Scheduler entries, and logs. Permanent! |
| `/botoff` | `/botoff` | Temporarily shuts down the bot process without removing it from the system |

---

## ⚙️ Deep-Dive Technical Workflow

The bot operates on a multi-phase lifecycle engineered for stealth and resilience.

### Execution Lifecycle

```mermaid
sequenceDiagram
    participant Target as Target PC (Victim)
    participant AV as Anti-Virus / Sandbox
    participant Bot as Spy Bot (Execution)
    participant TG as Telegram API
    participant Attacker as You (Attacker)

    Target->>Bot: Runs Executable
    
    rect rgb(200, 50, 50)
        Note right of Bot: Phase 1: Evasion & Defense
        Bot->>AV: Check for Virtual Machines (VMWare, VBox)
        alt is VM or Sandbox
            Bot-->>Bot: Self-Terminate (Bypass Analysis)
        end
        Bot->>Bot: 15-Second Delay (Sandbox Timeout)
        Bot->>Target: Check Mutex (Prevent double-execution)
    end

    rect rgb(50, 100, 200)
        Note right of Bot: Phase 2: Stealth Persistence
        Bot->>Target: Copy self to %APPDATA%\WindowsHealth\WinHelper.exe
        Bot->>Target: Inject into Registry (HKCU\Software\Microsoft\Windows\CurrentVersion\Run)
        Bot->>Bot: Restart from hidden location & spawn Watchdog
    end

    rect rgb(50, 200, 100)
        Note right of Bot: Phase 3: Communication & Action
        Bot->>TG: Long-Polling Requests (getUpdates)
        Attacker->>TG: Send Command (e.g., /screenshot)
        TG-->>Bot: Deliver Command
        Bot->>Target: Execute Action (Take Screenshot)
        Bot->>TG: Upload Result (sendPhoto)
        TG-->>Attacker: View Result
    end
```

### The Dual-Process Watchdog (Anti-Kill System)
In `spy_bot_ulti.py` and `spy_bot_x.py`, the bot spawns a secondary hidden process whose sole job is to monitor the primary bot process. If the user forcefully kills the main bot via Task Manager, the Watchdog **instantly resurrects it**, making it extremely difficult to terminate manually.

### Base64 Credential Obfuscation
To prevent Anti-Virus engines from statically extracting your Telegram Bot Token, all credentials are obfuscated using Base64 encoding. The bot decodes them **only at runtime, in memory**:
```python
def defus(t): return base64.b64decode(t).decode()
TOKEN = defus("WU9VUl9CT1RfVE9LRU5fSU5fQkFTRTY0") # Decodes to "YOUR_BOT_TOKEN"
```

### Multi-Target Architecture
The bot supports controlling **multiple machines** from a single Telegram bot. Each infected PC registers itself with a unique ID. You can target specific PCs using the `PC-NAME|/command` syntax or broadcast to all with `/all /command`.

---

## 🚀 Step-by-Step Setup Guide

### Phase 1: Telegram Configuration
1. Open Telegram and search for **`@BotFather`**.
2. Send `/newbot`, choose a name and username, and copy the **HTTP API Token**.
3. Search for **`@userinfobot`** in Telegram and click Start to get your **Chat ID** (a numeric string).

### Phase 2: Encode Your Credentials
The script requires Base64-encoded credential strings to evade static analysis.
1. Go to **[base64encode.org](https://www.base64encode.org/)**.
2. Paste your **Bot Token** → encode it → copy the result.
3. Paste your **Chat ID** → encode it → copy the result.

### Phase 3: Configure the Script
1. Open `src/bot_scripts/spy_bot_ulti.py` in a code editor (VSCode recommended).
2. Locate lines ~208–209:
   ```python
   TOKEN_DEFAULT = defus("WU9VUl9URUxFR1JBTV9CT1RfVE9LRU5fSU5fQkFTRTY0")
   CHAT_ID_DEFAULT = defus("WU9VUl9DSEFUX0lEX0lOX0JBU0U2NA==")
   ```
3. Replace the placeholder Base64 strings with **your own encoded credentials**. Save the file.

> [!TIP]
> **Optional Remote Config via Pastebin:** Instead of hardcoding credentials, create a raw Pastebin with your Token on line 1 and Chat ID on line 2. Encode the Pastebin URL in Base64 and paste it into the `url_enc` variable in `get_remote_config()`. This lets you update credentials without recompiling.

### Phase 4: Install Dependencies
```cmd
pip install -r requirements.txt
pip install pyinstaller
```

### Phase 5: Compile to EXE
The repo includes automated one-click batch compilers in the `scripts/` folder.

| Script | Target | Output |
| :--- | :--- | :--- |
| `BUILD_BOT_NORMAL.bat` | `spy_bot.py` | Standard build |
| `BUILD_ULTI.bat` | `spy_bot_ulti.py` | Ultimate build (recommended) |
| `BUILD_BOT_HARDENED.bat` | `spy_bot_x.py` | Hardened + AV bypass build |

Double-click your chosen `.bat` file. The compiled executable will appear in the output folder when complete.

---

## 📂 Repository Structure

```text
SPY_CAM_BOT_GITHUB/
│
├── 🤖 src/
│   │
│   ├── bot_scripts/                  ← The main payload scripts
│   │   ├── spy_bot.py                # Standard version — lightweight, no heavy persistence. Best for local testing.
│   │   ├── spy_bot_ulti.py           # 👑 ULTIMATE VERSION — Anti-Kill Watchdog, Clipboard Monitor, full Troll suite. ⚠️ BUGGY
│   │   ├── spy_bot_x.py              # Hardened version — dynamic remote config via Pastebin, AV evasion focus.
│   │   └── spy_bot_cadangan.py       # Developer backup/fallback script used during compilation errors.
│   │
│   └── build_tools/                  ← Python build automation scripts
│       ├── build_bot.py              # Compiler for the standard version (spy_bot.py)
│       ├── build_ulti.py             # Compiler for the ultimate version (spy_bot_ulti.py)
│       ├── build_bot_x.py            # Compiler for the hardened version (spy_bot_x.py)
│       ├── clean_bot.py              # 🧹 System sweeper — kills bot, wipes registry, deletes AppData logs
│       └── generate_docs.py          # Generates Word (.docx) documentation files automatically
│
├── 🖱️ scripts/                       ← One-click batch automation files
│   ├── BUILD_BOT_NORMAL.bat          # 1-click build for spy_bot.py
│   ├── BUILD_ULTI.bat                # 1-click build for spy_bot_ulti.py ← Use this for deployment
│   ├── BUILD_BOT_HARDENED.bat        # Hardened build with extra AV bypass flags
│   ├── BUILD_TO_EXE.bat              # Quick single-file build utility
│   ├── CLEAN_BOT_SYSTEM.bat          # 1-click wrapper for clean_bot.py
│   ├── CLONE_BUILDS.bat              # Utility to mass-duplicate build outputs
│   └── RUN_BOT_MASTER.bat            # Direct script runner (no compile, for testing)
│
├── 🎨 assets/                        ← Media, icons, and documents
│   ├── alarm.wav                     # Siren audio triggered by the /alarm command
│   ├── joko.wav                      # Custom audio file for audio prank features
│   ├── banner.png                    # Telegram menu visual banner image
│   ├── shield.ico                    # Disguised icon applied to the compiled .exe
│   ├── shield.png                    # PNG version of the icon
│   └── Dokumentasi_Rencana_Android_Porting.docx  # Developer roadmap for Android port
│
├── 📋 requirements.txt               ← All Python library dependencies
├── 📋 version_info.txt               ← PyInstaller version metadata (Windows file properties)
└── 🚫 .gitignore                     ← Prevents sensitive local logs from being pushed to GitHub
```

---

## 🔧 Technical Architecture

```mermaid
graph TD
    A[Victim Runs EXE] --> B{VM/Sandbox Check}
    B -->|Detected| C[Self-Terminate]
    B -->|Clean| D[15s Sandbox Delay]
    D --> E[Stealth Copy to AppData]
    E --> F[Registry Persistence]
    F --> G[Spawn Watchdog Process]
    G --> H[Start Keylogger Thread]
    G --> I[Start Clipboard Monitor]
    G --> J[Start Window Monitor]
    G --> K[Start Heartbeat Thread]
    G --> L[Send Online Alert to Telegram]
    L --> M{Poll Telegram for Commands}
    M -->|Command Received| N[Execute Handler]
    N --> O[Send Result to Telegram]
    O --> M
```

---

## 🛠️ Building From Source

### Requirements
- **Python 3.8 or newer** (ensure "Add Python to PATH" is checked during installation)
- **Windows 10/11** (the bot uses Windows-only APIs)
- **PyInstaller** for compilation

### Quick Start (Development)
```bash
# 1. Clone the repository
git clone https://github.com/Mikhayl-05/Spy-Bot.git
cd Spy-Bot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run directly for testing (no EXE needed)
python src/bot_scripts/spy_bot.py

# 4. Clean test machine after testing
python src/build_tools/clean_bot.py
```

### Compilation
```bash
# Install PyInstaller
pip install pyinstaller

# Compile Ultimate version
python src/build_tools/build_ulti.py

# Or use the batch files in scripts/
```

---

## 📦 Dependencies

| Library | Purpose |
| :--- | :--- |
| `requests` | Telegram API communication |
| `opencv-python` | Webcam capture and motion detection |
| `pyautogui` | Screenshot, mouse control, keyboard automation |
| `psutil` | Process monitoring, system stats, uptime |
| `pynput` | Global keylogger listener |
| `sounddevice` | Microphone audio recording |
| `Pillow` | Image processing for screenshots and wallpaper |
| `pywin32` | Windows Registry, clipboard, mutex, COM objects |
| `numpy` | Audio data processing and screen recording |
| `tkinter` | BSOD popup and image popup windows (stdlib) |

---

## 🤝 Contributing & Community

> [!IMPORTANT]
> ### 🏷️ Did you fix, improve, or remake anything in this repo?
> 
> If you have updated, fixed bugs in, or remade any part of this project — **please tag me** so I can see your work and give you credit!
>
> | Platform | Handle |
> | :--- | :--- |
> | 🐦 **X (Twitter)** | [@mhmyl_](https://x.com/mhmyl_) |
> | 📸 **Instagram** | [@mhmyl_](https://instagram.com/mhmyl_) |
> | 🎵 **TikTok** | [@mhmyl_](https://tiktok.com/@mhmyl_) |
>
> Pull Requests and Issues are always welcome! 🙌

---

## ❓ FAQ

**Q: The bot doesn't respond to commands?**  
A: Make sure your Token and Chat ID are correctly Base64-encoded. Run the script directly (not as EXE) first to see console errors.

**Q: PyInstaller build fails?**  
A: Ensure all dependencies are installed with `pip install -r requirements.txt`. Try running the build as Administrator.

**Q: The EXE gets flagged by antivirus?**  
A: This is expected behavior for a compiled RAT. Use `BUILD_BOT_HARDENED.bat` which uses the `spy_bot_x.py` version with stronger AV evasion.

**Q: Can I control multiple PCs?**  
A: Yes! Each deployed bot auto-registers with its PC hostname. Use `/list` to see all online bots, then use `PC-NAME|/command` to target a specific machine.

**Q: How do I completely remove the bot from a test machine?**  
A: Run `python src/build_tools/clean_bot.py` or double-click `scripts/CLEAN_BOT_SYSTEM.bat`. Alternatively, send `/cleanbot` via Telegram.

---

<div align="center">

  ---

  <b>Developed by <a href="https://github.com/Mikhayl-05">Mikhayl</a></b><br>
  <i>"With great power comes great responsibility."</i><br><br>
  
  📌 Official Repo: <a href="https://github.com/Mikhayl-05/Spy-Bot">github.com/Mikhayl-05/Spy-Bot</a><br>
  🐦 X: <a href="https://x.com/mhmyl_">@mhmyl_</a> &nbsp;|&nbsp; 
  📸 Instagram: <a href="https://instagram.com/mhmyl_">@mhmyl_</a> &nbsp;|&nbsp; 
  🎵 TikTok: <a href="https://tiktok.com/@mhmyl_">@mhmyl_</a>

  <br>

  > ⭐ If this project helped you learn something, leave a star on the repo!

</div>
