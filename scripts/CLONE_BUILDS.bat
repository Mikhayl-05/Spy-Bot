@echo off
title SPY BOT - BUILD FOLDER CLONER
color 0b

echo ========================================
echo        BUILD FOLDER CLONER
echo ========================================
echo.
echo [i] Tool ini akan menggandakan folder 'Build-1' sebanyak yang diinginkan.
echo.

set /p count=">>> Masukkan jumlah clone yang diinginkan: "
set "source=Build-1"

if not exist "%source%" (
    echo.
    echo [!] ERROR: Folder '%source%' tidak ditemukan!
    echo Harap build bot kamu dulu dan beri nama folder hasilnya 'Build-1'.
    echo.
    pause
    exit /b
)

echo.
echo [*] Memulai proses penggandaan %count% folder...
echo.

for /L %%i in (2, 1, %count%) do (
    echo [+] Creating: Build-%%i ...
    xcopy /E /I /Y "%source%" "Build-%%i" >nul
)

echo.
echo ========================================
echo [SUCCESS] BERHASIL MEMBUAT %count% CLONE! ✨
echo ========================================
echo.
pause
