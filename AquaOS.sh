#!/bin/bash

cd "$(dirname "$0")"

# ANSI Color Codes (btop inspired bright bold palette)
CYAN='\033[1;96m'
BLUE='\033[1;94m'
GREEN='\033[1;92m'
YELLOW='\033[1;93m'
MAGENTA='\033[1;95m'
RED='\033[1;91m'
GRAY='\033[1;90m'
WHITE='\033[1;97m'
NC='\033[0m'

clear

# 1. Top Status Bar & Tall Sleek ASCII Banner (btop style box)
echo -e "${GRAY}┌─${CYAN}AQUA-OS KERNEL v2.0${GRAY}──────────────────────────────────────────────────${YELLOW}$(date +%H:%M:%S)${GRAY}─┐${NC}"
echo -e "${GRAY}│                                                                               ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}       ___                           ____     _____                            ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}      /   |  ____ _ __  __ ____ _   / __ \   / ___/   ${WHITE}ADAPTIVE UNDERWATER OS   ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}     / /| | / __ \`// / / // __ \`/  / / / /   \__ \    ${GREEN}ARM64-ROVER | 3.3 GHz    ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}    / ___ |/ /_/ // /_/ // /_/ /  / /_/ /   ___/ /    ${MAGENTA}SONAR & TELEMETRY: ON    ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}   /_/  |_|\__, / \__,_/ \__,_/   \____/   /____/     ${YELLOW}KERNEL MODE: EMBEDDED-RT ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}             /_/                                      ${BLUE}ALL SUBSYSTEMS: NOMINAL  ${GRAY}│${NC}"
echo -e "${GRAY}│                                                                               ${GRAY}│${NC}"
echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"

# 2. Sonar & CPU Waveform Simulation
echo -e "${GRAY}┌─${MAGENTA}SONAR & CPU TELEMETRY${GRAY}─────────────────────────────────────────────────────────┐${NC}"
echo -e "${GRAY}│${CYAN}  ..::|::..      .::|||::.      ..::::|::::..      .::|||::.      ..::|::..    ${GRAY}│${NC}"
echo -e "${GRAY}│${GREEN}  ::|||||::    .::|||||||::.  .::|||||||||||::.  .::|||||||::.    ::|||||::    ${GRAY}│${NC}"
echo -e "${GRAY}│${YELLOW}  ''::|::''      '::|||::'      ''::::|::::''      '::|||::'      ''::|::''    ${GRAY}│${NC}"
echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"

# 3. Left & Right Panels: Onboard Resource Bars (btop style)
PY_VER=$(python3 --version 2>/dev/null | tr '[:lower:]' '[:upper:]' || echo 'MISSING')
echo -e "${GRAY}┌─${YELLOW}ONBOARD RESOURCES${GRAY}───────────────────────┐ ┌─${BLUE}KERNEL BOOT VERIFICATION${GRAY}──────────┐${NC}"
printf "${GRAY}│${WHITE} MEM : ${GREEN}████████████${GRAY}░░░░░░░░ ${CYAN}60%% (308MB) ${GRAY}│ │ ${WHITE}RUNTIME : ${GREEN}%-23s ${GRAY}│${NC}\n" "$PY_VER"
echo -e "${GRAY}│${WHITE} DISK: ${MAGENTA}██████${GRAY}░░░░░░░░░░░░░░ ${CYAN}30% (610MB) ${GRAY}│ │ ${WHITE}LOG FILE: ${GREEN}MISSION.LOG [READY]      ${GRAY}│${NC}"
echo -e "${GRAY}│${WHITE} BATT: ${GREEN}████████████████████${GRAY} ${CYAN}100% (FULL) ${GRAY}│ │ ${WHITE}SWARM   : ${CYAN}3 ROV NODES LINKED     ${GRAY}│${NC}"
echo -e "${GRAY}└────────────────────────────────────────┘ └────────────────────────────────────┘${NC}"

# 4. Process & Module Verification Table
echo -e "${GRAY}┌─${GREEN}PROC & MODULE VERIFICATION${GRAY}────────────────────────────────────────────────────┐${NC}"
printf "${GRAY}│ ${WHITE}%-6s %-48s %-12s %-8s ${GRAY}│${NC}\n" "PID" "MODULE PATH" "TYPE" "STATUS"
echo -e "${GRAY}├───────────────────────────────────────────────────────────────────────────────┤${NC}"

REQUIRED_FILES=(
    "main.py|KERNEL"
    "AquaOS/Manager/battery_manager.py|MANAGER"
    "AquaOS/Manager/emergency_handler.py|MANAGER"
    "AquaOS/Manager/mission_log.py|MANAGER"
    "AquaOS/Manager/task_scheduler.py|MANAGER"
    "AquaOS/System/rover_controller.py|SYSTEM"
    "AquaOS/System/sensor_manager.py|SYSTEM"
    "AquaOS/System/swarm_manager.py|SYSTEM"
    "AquaOS/System/unix_monitor.py|SYSTEM"
)

pid=101
for entry in "${REQUIRED_FILES[@]}"; do
    file="${entry%%|*}"
    mtype="${entry##*|}"
    sleep 0.12
    if [ -f "$file" ]; then
        printf "${GRAY}│ ${CYAN}%-6s ${WHITE}%-48s ${YELLOW}%-12s ${GREEN}%-8s ${GRAY}│${NC}\n" "$pid" "$file" "$mtype" "[ OK ]"
    else
        printf "${GRAY}│ ${CYAN}%-6s ${WHITE}%-48s ${YELLOW}%-12s ${RED}%-8s ${GRAY}│${NC}\n" "$pid" "$file" "$mtype" "[FAIL]"
        echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"
        echo -e "${RED}[CRITICAL ERROR] MISSING CRITICAL MODULE: $file${NC}"
        exit 1
    fi
    ((pid++))
done
echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"

# 5. Package & Log Initialization
touch AquaOS/__init__.py AquaOS/Manager/__init__.py AquaOS/System/__init__.py
touch mission.log

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] PYTHON3 IS NOT INSTALLED!${NC}"
    exit 1
fi

# 6. Boot Progress Bar
echo -ne "\n${CYAN}[BOOTING KERNEL] ${GRAY}["
for i in {1..45}; do
    echo -ne "${GREEN}█"
    sleep 0.025
done
echo -e "${GRAY}] ${GREEN}100%${NC}\n"
sleep 0.5

# 7. Launch Main AquaOS Interface
python3 main.py "$@"