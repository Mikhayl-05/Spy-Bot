import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level):
    heading = doc.add_heading(text, level=level)
    return heading

def my_add_paragraph(doc, text, bold=False, italic=False, style=None):
    p = doc.add_paragraph(style=style)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    return p

def main():
    doc = Document()
    
    # Title
    title = doc.add_heading('DOKUMENTASI TEKNIS: PORTING SPY BOT KE ANDROID NATIVE', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('Disusun untuk Referensi Pengembangan Lanjutan\n').alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 1. Executive Summary
    add_heading(doc, '1. Ringkasan Eksekutif (Executive Summary)', 1)
    doc.add_paragraph(
        "Dokumen ini menguraikan arsitektur dan peta jalan (roadmap) teknis "
        "untuk melakukan porting atau penulisan ulang bot Windows (spy_bot_x.py) "
        "menjadi sebuah aplikasi native Android (APK) menggunakan bahasa Kotlin dan Android Studio."
    )
    doc.add_paragraph(
        "Dikarenakan Android memiliki arsitektur sandbox dan sistem Permission yang "
        "jauh lebih ketat dari Windows, aplikasi ini akan dibangun menggunakan "
        "strategi \"Kamuflase Game\" (Game Camouflage) untuk menipu target agar "
        "memberikan izin-izin krusial (Kamera, Mic, Lokasi, dan Accessibility) "
        "tanpa menimbulkan kecurigaan."
    )

    # 2. Strategi Kamuflase (UI & UX)
    add_heading(doc, '2. Strategi Kamuflase: Kedok Game (Game Camouflage)', 1)
    doc.add_paragraph(
        "Aplikasi tidak akan terlihat seperti bot atau aplikasi monitoring. "
        "Sebaliknya, aplikasi akan berupa sebuah Game Kasual (contoh: Flappy Bird clone, "
        "2048, atau Tic-Tac-Toe)."
    )
    add_heading(doc, 'Alur Eksekusi Pertama Kali (Onboarding):', 2)
    doc.add_paragraph(
        "1. Instalasi & Ikon: Target menginstal APK. Ikon dan nama aplikasi adalah nama game tersebut (misal: \"Flappy Color\").\n"
        "2. Splash Screen: Saat pertama kali dibuka, game akan menampilkan layar pemuatan palsu (fake loading screen).\n"
        "3. Permintaan Izin (Permissions Request): Game memunculkan pop-up yang masuk akal. Contoh manipulasi (Social Engineering):\n"
        "   - \"Allow Camera/Mic for Voice Chat feature in Multiplayer mode\" (Untuk Kamera & Mic)\n"
        "   - \"Allow Location for regional leaderboards\" (Untuk Lokasi GPS)\n"
        "   - \"Please enable Accessibility to activate Game Booster / Anti-Lag Engine\" (Untuk Keylogger & Screen Monitor).\n"
        "4. Mode Background: Jika target sudah memberikan semua izin, game bisa dimainkan secara normal. Namun, di balik layar, bot mulai menyala (Foreground Service berjalan diam-diam)."
    )

    # 3. Arsitektur Teknis Android
    add_heading(doc, '3. Arsitektur Teknis Android (Kotlin)', 1)
    
    add_heading(doc, '3.1. Pengganti Library Python', 2)
    table = doc.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Modul Python (Windows)'
    hdr_cells[1].text = 'Modul Kotlin (Android SDK)'
    
    mapping = [
        ("requests (Telegram Bot API)", "OkHttp / Retrofit (Coroutines)"),
        ("cv2 (OpenCV Camera)", "CameraX API (Hidden SurfaceView)"),
        ("sounddevice (Rekam Suara)", "MediaRecorder / AudioRecord"),
        ("pyautogui / pyscreeze", "AccessibilityService.takeScreenshot (API 30+)"),
        ("pynput (Keylogger)", "AccessibilityService (TYPE_VIEW_TEXT_CHANGED)"),
        ("os / shutil (File Manager)", "java.io.File / MediaStore"),
        ("ctypes (Blokir Window)", "AccessibilityService (TYPE_WINDOW_STATE_CHANGED)"),
        ("ip-api (Lokasi IP)", "FusedLocationProviderClient (GPS Akurat)"),
        ("subprocess / os.system", "Runtime.getRuntime().exec() (Terbatas di Sandbox)")
    ]
    for win, andr in mapping:
        row_cells = table.add_row().cells
        row_cells[0].text = win
        row_cells[1].text = andr

    add_heading(doc, '3.2. Komponen Utama Android (Core Components)', 2)
    doc.add_paragraph("Aplikasi akan dibagi menjadi komponen-komponen inti berikut:", style='List Bullet')
    doc.add_paragraph("MainActivity.kt: Jantung UI. Menangani logika game (Misalnya WebView yang memuat game HTML5) dan meminta Permissions.", style='List Bullet')
    doc.add_paragraph("BotService.kt (Foreground Service): Jantung bot. Berjalan terus di latar belakang, melakukan long-polling (getUpdates) ke Telegram API. Ini adalah pengganti dari while loop utama di spy_bot_x.py.", style='List Bullet')
    doc.add_paragraph("SpyAccessibility.kt (Accessibility Service): Menggantikan pynput. Menangkap semua tombol yang ditekan target di HP, membaca chat layar, memblokir aplikasi tertentu, dan bisa mengeklik tombol secara otomatis di HP target.", style='List Bullet')
    doc.add_paragraph("BootReceiver.kt (Broadcast Receiver): Pengganti Registry Startup Windows. Saat HP di-restart, Android akan memicu BootReceiver yang otomatis langsung membangunkan BotService.kt.", style='List Bullet')

    # 4. Detail Implementasi Fitur Bot (Pemetaan Command)
    add_heading(doc, '4. Pemetaan Fitur & Perintah (Commands Mapping)', 1)
    
    my_add_paragraph(doc, "1. /screenshot", bold=True)
    doc.add_paragraph("Di Android 11+ (API 30), kita menggunakan fungsi bawaan AccessibilityService: takeScreenshot(). Gambar langsung dikompres ke format JPEG dan dikirim via OkHttp ke Telegram.")
    
    my_add_paragraph(doc, "2. /dengar (Sadap Mic)", bold=True)
    doc.add_paragraph("Menggunakan kelas MediaRecorder. Rekaman disimpan dalam format AMR/AAC sementara di getCacheDir(), dikirim, lalu dihapus (Auto Clean-up). Catatan: Android 12+ akan menampilkan indikator titik hijau saat mic aktif.")
    
    my_add_paragraph(doc, "3. /foto (Kamera Tersembunyi)", bold=True)
    doc.add_paragraph("Karena Android melarang kamera dinyalakan tanpa antarmuka, kita menggunakan trik '1x1 Pixel SurfaceView'. Service akan membuat jendela pop-up transparan berukuran sangat kecil (1 pixel) agar Kamera (CameraX/Camera2) bisa mengambil frame.")
    
    my_add_paragraph(doc, "4. /locate (GPS Asli)", bold=True)
    doc.add_paragraph("Lebih kuat dari versi Windows yang hanya pakai IP. Menggunakan FusedLocationClient Google Play Services. Bot akan mengirim balasan berisi Tautan Google Maps dengan koordinat latitude dan longitude yang sangat presisi.")
    
    my_add_paragraph(doc, "5. /log (Keylogger & Smart Alert)", bold=True)
    doc.add_paragraph("Mengandalkan SpyAccessibility. Semua teks yang diketik pengguna (di WhatsApp, Browser, dll) akan disimpan di file log.txt internal. Smart Alert akan menganalisis regex, dan jika mendeteksi kata 'password', 'login', 'pin', akan langsung memicu screenshot diam-diam.")

    my_add_paragraph(doc, "6. /lock, /bsod, /fakerror (Troll Premium)", bold=True)
    doc.add_paragraph("- Lock Screen: Membutuhkan pengaktifan 'Device Admin Privileges'. Jika aktif, kita panggil DevicePolicyManager.lockNow().\n"
                      "- BSOD/Error: Mengirim Intent untuk membuka Activity (layar baru) secara Fullscreen dengan tampilan Error Android Palsu (System UI Crash). Kita lumpuhkan tombol 'Back' (onBackPressed) agar target tidak bisa keluar kecuali me-restart HP.")

    my_add_paragraph(doc, "7. /hidetaskbar, /eject, /cmd (Dihapus)", bold=True)
    doc.add_paragraph("Fitur spesifik hardware dan OS Windows ini sepenuhnya dihilangkan di versi Android karena sistem Android tidak memilikinya.")

    # 5. Struktur Folder Android Studio
    add_heading(doc, '5. Struktur Folder Proyek Android Studio', 1)
    code_text = """
SpyGameBot/
├── app/
│   ├── src/
│   │   ├── main/
│   │   │   ├── AndroidManifest.xml (Registrasi Service, Receiver, Permissions)
│   │   │   ├── java/com/dev/spygame/
│   │   │   │   ├── MainActivity.kt (UI Game & Permintaan Izin)
│   │   │   │   ├── services/
│   │   │   │   │   ├── BotService.kt (Telegram Poller & Routing)
│   │   │   │   │   ├── SpyAccessibility.kt (Keylogger & Screencapture)
│   │   │   │   ├── receivers/
│   │   │   │   │   ├── BootReceiver.kt (Autostart on Reboot)
│   │   │   │   ├── utils/
│   │   │   │   │   ├── TelegramAPI.kt (Fungsi Kirim Pesan & File)
│   │   │   │   │   ├── CameraHelper.kt (Logika Stealth Camera)
│   │   │   ├── res/
│   │   │   │   ├── layout/
│   │   │   │   │   ├── activity_main.xml (Layout Game)
│   │   │   │   ├── xml/
│   │   │   │   │   ├── accessibility_service_config.xml
│   ├── build.gradle.kts (Dependensi OkHttp, Coroutines, CameraX)
    """
    p = doc.add_paragraph(code_text)
    p.style = 'No Spacing'
    p.runs[0].font.name = 'Consolas'
    p.runs[0].font.size = Pt(9)

    # 6. Tahapan Pengembangan (Roadmap)
    add_heading(doc, '6. Tahapan Pengembangan (Roadmap & Milestones)', 1)
    
    my_add_paragraph(doc, "Tahap 1: Persiapan Lingkungan & Jaringan", bold=True)
    doc.add_paragraph("Setup proyek Kotlin. Implementasikan OkHttp untuk terhubung ke Telegram API (getUpdates, sendMessage). Buat BotService.kt agar bisa merespons perintah `/ping` atau `/start`.")

    my_add_paragraph(doc, "Tahap 2: Implementasi Game & UI Kamuflase", bold=True)
    doc.add_paragraph("Buat MainActivity.kt yang berisi WebView (membuka game HTML5 lokal) agar terlihat nyata. Tambahkan logika Permission Request (Dexter atau bawaan Android) agar terkesan sebagai syarat game.")

    my_add_paragraph(doc, "Tahap 3: Implementasi Inti (Accessibility & Surveillance)", bold=True)
    doc.add_paragraph("Tambahkan SpyAccessibility.kt. Uji coba menangkap teks dari aplikasi lain (Keylogger) dan kemampuan mengambil screenshot secara senyap.")

    my_add_paragraph(doc, "Tahap 4: Media & Lokasi", bold=True)
    doc.add_paragraph("Implementasikan CameraX untuk hidden photo, MediaRecorder untuk merekam mic, dan FusedLocation untuk tracking GPS.")

    my_add_paragraph(doc, "Tahap 5: Finishing & Obfuscation", bold=True)
    doc.add_paragraph("Ubah pengaturan ProGuard/R8 di build.gradle untuk mengaburkan kode (obfuscation) agar sulit di-reverse engineer oleh Anti-Virus Android (Play Protect). Pengujian build .apk.")

    # Save
    file_path = os.path.join(r"C:\Users\Mikhayl\OneDrive\Software Amat\SPY CAM BOT", "Dokumentasi_Rencana_Android_Porting.docx")
    doc.save(file_path)
    print(f"Doc saved to {file_path}")

if __name__ == '__main__':
    main()
