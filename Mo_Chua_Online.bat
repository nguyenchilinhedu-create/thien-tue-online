@echo off
chcp 65001 >nul
title May Chu Chua Online 3D
echo ==========================================================
echo    DANG KHOI DONG HE THONG CHUA ONLINE 3D (PORT 8080)...
echo ==========================================================
cd /d "d:\Thien Vipassana\ChuaOnline"

:: Kiem tra neu port 8080 chua duoc bat thi khoi dong server
netstat -ano | findstr :8080 | findstr LISTENING >nul
if %errorlevel% neq 0 (
    echo [1/2] Dang khoi dong Web Server Python tai cong 8080...
    if exist "C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe" (
        start "Python Server 8080" /min "C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe" -m http.server 8080 --directory "d:\Thien Vipassana\ChuaOnline"
    ) else (
        start "Python Server 8080" /min python -m http.server 8080 --directory "d:\Thien Vipassana\ChuaOnline"
    )
    timeout /t 2 /nobreak >nul
) else (
    echo [1/2] May chu cong 8080 da dang hoat dong san sang.
)

echo [2/2] Dang mo trinh duyet vao dia chi http://localhost:8080...
start http://localhost:8080
echo ==========================================================
echo    HOAN TAT! He thong da duoc mo tren trinh duyet.
echo ==========================================================
timeout /t 3 >nul
