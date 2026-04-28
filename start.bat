@echo off
echo ========================================
echo Starting JARVIS 1
echo ========================================
echo.

echo [1/3] Checking dependencies...
if not exist node_modules (
    echo Installing npm dependencies...
    call npm install
)
echo.

echo [2/3] Starting Python API Server...
start /B python api_server_simple.py
timeout /t 3 /nobreak > nul
echo API Server started on port 5000
echo.

echo [3/3] Starting Vite Dev Server...
start /B npm run dev
echo.
echo ========================================
echo Both servers started successfully!
echo ========================================
echo.
echo API Server: http://localhost:5000
echo Vite Server: http://localhost:5173
echo.
echo Press any key to stop all servers...
pause > nul

taskkill /F /IM python.exe > nul 2>&1
taskkill /F /IM node.exe > nul 2>&1

