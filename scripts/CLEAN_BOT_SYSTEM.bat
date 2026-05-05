@echo off
title SPY BOT - SYSTEM TOTAL CLEANER
color 0c

echo ========================================
echo        SYSTEM TOTAL CLEANER
echo ========================================
echo.
echo [!] PERINGATAN: Script ini akan menghapus seluruh jejak bot dari PC ini.
echo.
set /p confirm=">>> Siap membersihkan sistem? (Y/N): "
if /i "%confirm%" neq "Y" exit

echo.
echo [*] Menghentikan paksa semua proses aktif...
taskkill /F /IM WindowsHealthMonitor.exe /T 2>nul
taskkill /F /IM WinHelper.exe /T 2>nul
taskkill /F /IM ServiceTask.exe /T 2>nul
taskkill /F /IM SecurityHealthHost.exe /T 2>nul
timeout /t 1 /nobreak >nul
taskkill /F /IM WindowsHealthMonitor.exe /T 2>nul
taskkill /F /IM WinHelper.exe /T 2>nul
taskkill /F /IM ServiceTask.exe /T 2>nul
taskkill /F /IM SecurityHealthHost.exe /T 2>nul

echo [*] Mencabut akses startup dari Registry...
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "WindowsHealthMonitor" /f 2>nul
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "WindowsMediaService" /f 2>nul

echo [*] Menghapus tugas otomatis di Task Scheduler...
schtasks /delete /tn "WindowsSystemUpdater" /f 2>nul

echo [*] Menghapus semua folder tersembunyi dan logs...
rd /s /q "%APPDATA%\WindowsHealth" 2>nul
rd /s /q "%LOCALAPPDATA%\ServiceData" 2>nul
rd /s /q "%APPDATA%\SystemLogs" 2>nul

echo.
echo ========================================
echo [DONE] SISTEM BERSIH TOTAL! ✨
echo ========================================
echo.
pause
