@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
cd /d "%~dp0"
cls

:: Enable ANSI Escape Colors in Windows CMD / Terminal
for /f %%a in ('echo prompt $E ^| cmd') do set "ESC=%%a"
set "CYAN=%ESC%[1;36m"
set "BLUE=%ESC%[1;34m"
set "GREEN=%ESC%[1;32m"
set "YELLOW=%ESC%[1;33m"
set "MAGENTA=%ESC%[1;35m"
set "RED=%ESC%[1;31m"
set "GRAY=%ESC%[1;30m"
set "WHITE=%ESC%[1;37m"
set "NC=%ESC%[0m"

:: 1. Top Status Bar & ASCII Banner (btop style box)
echo %GRAY%┌─%CYAN%AquaOS Kernel v2.0%GRAY%──────────────────────────────────────────────────%YELLOW%%TIME:~0,8%%GRAY%─┐%NC%
echo %GRAY%│%CYAN%     ___                        ____  _____                                    %GRAY%│%NC%
echo %GRAY%│%CYAN%    /   ^| ____ ___  ______ _   / __ \/ ___/   %WHITE%Adaptive Underwater Mission OS   %GRAY%│%NC%
echo %GRAY%│%CYAN%   / /^| ^|/ __ `/ / / / __ `/  / / / /\__ \    %GREEN%Arch: ARM64-Rover ^| 3.3 GHz      %GRAY%│%NC%
echo %GRAY%│%CYAN%  / ___ / /_/ / /_/ / /_/ /  / /_/ /___/ /    %MAGENTA%Sonar ^& Telemetry: ONLINE        %GRAY%│%NC%
echo %GRAY%│%CYAN% /_/  ^|_\__, /\__,_/\__,_/   \____//____/     %YELLOW%Kernel Mode: EMBEDDED-RT         %GRAY%│%NC%
echo %GRAY%└──────────%CYAN%/_/%GRAY%──────────────────────────────────────────────────────────────────┘%NC%

:: 2. Sonar & CPU Waveform Simulation
echo %GRAY%┌─%MAGENTA%sonar ^& cpu telemetry%GRAY%─────────────────────────────────────────────────────────┐%NC%
echo %GRAY%│%CYAN%  ..::^|::..      .::^|^|^|::.      ..::::^|::::..      .::^|^|^|::.      ..::^|::..    %GRAY%│%NC%
echo %GRAY%│%GREEN%  ::^|^|^|^|^|::    .::^|^|^|^|^|^|^|::.  .::^|^|^|^|^|^|^|^|^|^|^|::.  .::^|^|^|^|^|^|^|::.    ::^|^|^|^|^|::    %GRAY%│%NC%
echo %GRAY%│%YELLOW%  ''::^|::''      '::^|^|^|::'      ''::::^|::::''      '::^|^|^|::'      ''::^|::''    %GRAY%│%NC%
echo %GRAY%└───────────────────────────────────────────────────────────────────────────────┘%NC%

:: 3. Detect Python Executable (supports both 'python' and Windows 'py' launcher)
set "PY_VER=Missing"
set "PY_CMD=python"
for /f "delims=" %%v in ('python --version 2^>nul') do set "PY_VER=%%v"
if "%PY_VER%"=="Missing" (
    for /f "delims=" %%v in ('py --version 2^>nul') do (
        set "PY_VER=%%v"
        set "PY_CMD=py"
    )
)
set "PY_PAD=%PY_VER%                       "
set "PY_PAD=%PY_PAD:~0,23%"

:: Left & Right Panels: Onboard Resource Bars (btop style)
echo %GRAY%┌─%YELLOW%onboard resources%GRAY%───────────────────────┐ ┌─%BLUE%kernel boot verification%GRAY%──────────┐%NC%
echo %GRAY%│%WHITE% Mem : %GREEN%████████████%GRAY%░░░░░░░░ %CYAN%60%% (308MB) %GRAY%│ │ %WHITE%Runtime : %GREEN%%PY_PAD% %GRAY%│%NC%
echo %GRAY%│%WHITE% Disk: %MAGENTA%██████%GRAY%░░░░░░░░░░░░░░ %CYAN%30%% (610MB) %GRAY%│ │ %WHITE%Log File: %GREEN%mission.log [READY]      %GRAY%│%NC%
echo %GRAY%│%WHITE% Batt: %GREEN%████████████████████%GRAY% %CYAN%100%% (FULL) %GRAY%│ │ %WHITE%Swarm   : %CYAN%3 ROV Nodes Linked     %GRAY%│%NC%
echo %GRAY%└────────────────────────────────────────┘ └────────────────────────────────────┘%NC%

:: 4. Process & Module Verification Table
echo %GRAY%┌─%GREEN%proc ^& module verification%GRAY%────────────────────────────────────────────────────┐%NC%
echo %GRAY%│ %WHITE%PID    MODULE PATH                                      TYPE         STATUS   %GRAY%│%NC%
echo %GRAY%├───────────────────────────────────────────────────────────────────────────────┤%NC%

set "pid=101"
for %%E in (
    "main.py|Kernel"
    "AquaOS/Manager/battery_manager.py|Manager"
    "AquaOS/Manager/emergency_handler.py|Manager"
    "AquaOS/Manager/mission_log.py|Manager"
    "AquaOS/Manager/task_scheduler.py|Manager"
    "AquaOS/System/rover_controller.py|System"
    "AquaOS/System/sensor_manager.py|System"
    "AquaOS/System/swarm_manager.py|System"
    "AquaOS/System/unix_monitor.py|System"
) do (
    for /f "tokens=1,2 delims=|" %%A in (%%E) do (
        set "f=%%A"
        set "t=%%B"
        set "p_pad=!pid!      "
        set "p_pad=!p_pad:~0,6!"
        set "f_pad=!f!                                                "
        set "f_pad=!f_pad:~0,48!"
        set "t_pad=!t!            "
        set "t_pad=!t_pad:~0,12!"

        ping -n 1 -w 120 127.0.0.1 >nul
        if exist "!f!" (
            echo %GRAY%│ %CYAN%!p_pad! %WHITE%!f_pad! %YELLOW%!t_pad! %GREEN%[ OK ]   %GRAY%│%NC%
        ) else (
            echo %GRAY%│ %CYAN%!p_pad! %WHITE%!f_pad! %YELLOW%!t_pad! %RED%[FAIL]   %GRAY%│%NC%
            echo %GRAY%└───────────────────────────────────────────────────────────────────────────────┘%NC%
            echo %RED%[CRITICAL ERROR] Missing critical module: !f!%NC%
            pause
            exit /b 1
        )
        set /a pid+=1
    )
)
echo %GRAY%└───────────────────────────────────────────────────────────────────────────────┘%NC%

:: 5. Package & Log Initialization
if not exist "AquaOS\__init__.py" type nul > "AquaOS\__init__.py"
if not exist "AquaOS\Manager\__init__.py" type nul > "AquaOS\Manager\__init__.py"
if not exist "AquaOS\System\__init__.py" type nul > "AquaOS\System\__init__.py"
if not exist "mission.log" type nul > "mission.log"

if "%PY_VER%"=="Missing" (
    echo %RED%[ERROR] Python is not installed or not in PATH!%NC%
    pause
    exit /b 1
)

:: 6. Boot Progress Bar
echo.
<nul set /p ="%CYAN%[BOOTING KERNEL] %GRAY%["
for /l %%i in (1,1,45) do (
    <nul set /p ="%GREEN%█"
)
echo %GRAY%] %GREEN%100%%%NC%
echo.
timeout /t 1 /nobreak >nul

:: 7. Launch Main AquaOS Interface
%PY_CMD% main.py
pause
