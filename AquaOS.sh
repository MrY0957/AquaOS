#!/bin/bash

cd "$(dirname "$0")"

# ANSI Color Codes (btop inspired palette)
CYAN='\033[1;36m'
BLUE='\033[1;34m'
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
MAGENTA='\033[1;35m'
RED='\033[1;31m'
GRAY='\033[1;30m'
WHITE='\033[1;37m'
NC='\033[0m'

clear

# 1. Top Status Bar & ASCII Banner (btop style box)
echo -e "${GRAY}┌─${CYAN}AquaOS Kernel v2.0${GRAY}──────────────────────────────────────────────────${YELLOW}$(date +%H:%M:%S)${GRAY}─┐${NC}"
echo -e "${GRAY}│${CYAN}     ___                        ____  _____                                    ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}    /   | ____ ___  ______ _   / __ \/ ___/   ${WHITE}Adaptive Underwater Mission OS   ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}   / /| |/ __ \`/ / / / __ \`/  / / / /\__ \    ${GREEN}Arch: ARM64-Rover | 3.3 GHz      ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN}  / ___ / /_/ / /_/ / /_/ /  / /_/ /___/ /    ${MAGENTA}Sonar & Telemetry: ONLINE        ${GRAY}│${NC}"
echo -e "${GRAY}│${CYAN} /_/  |_\__, /\__,_/\__,_/   \____//____/     ${YELLOW}Kernel Mode: EMBEDDED-RT         ${GRAY}│${NC}"
echo -e "${GRAY}└──────────${CYAN}/_/${GRAY}──────────────────────────────────────────────────────────────────┘${NC}"

# 2. Sonar & CPU Waveform Simulation
echo -e "${GRAY}┌─${MAGENTA}sonar & cpu telemetry${GRAY}─────────────────────────────────────────────────────────┐${NC}"
echo -e "${GRAY}│${CYAN}  ..::|::..      .::|||::.      ..::::|::::..      .::|||::.      ..::|::..    ${GRAY}│${NC}"
echo -e "${GRAY}│${GREEN}  ::|||||::    .::|||||||::.  .::|||||||||||::.  .::|||||||::.    ::|||||::    ${GRAY}│${NC}"
echo -e "${GRAY}│${YELLOW}  ''::|::''      '::|||::'      ''::::|::::''      '::|||::'      ''::|::''    ${GRAY}│${NC}"
echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"

# 3. Left & Right Panels: Onboard Resource Bars (btop style)
PY_VER=$(python3 --version 2>/dev/null || echo 'Missing')
echo -e "${GRAY}┌─${YELLOW}onboard resources${GRAY}───────────────────────┐ ┌─${BLUE}kernel boot verification${GRAY}──────────┐${NC}"
printf "${GRAY}│${WHITE} Mem : ${GREEN}████████████${GRAY}░░░░░░░░ ${CYAN}60%% (308MB) ${GRAY}│ │ ${WHITE}Runtime : ${GREEN}%-23s ${GRAY}│${NC}\n" "$PY_VER"
echo -e "${GRAY}│${WHITE} Disk: ${MAGENTA}██████${GRAY}░░░░░░░░░░░░░░ ${CYAN}30% (610MB) ${GRAY}│ │ ${WHITE}Log File: ${GREEN}mission.log [READY]      ${GRAY}│${NC}"
echo -e "${GRAY}│${WHITE} Batt: ${GREEN}████████████████████${GRAY} ${CYAN}100% (FULL) ${GRAY}│ │ ${WHITE}Swarm   : ${CYAN}3 ROV Nodes Linked     ${GRAY}│${NC}"
echo -e "${GRAY}└────────────────────────────────────────┘ └────────────────────────────────────┘${NC}"

# 4. Process & Module Verification Table
echo -e "${GRAY}┌─${GREEN}proc & module verification${GRAY}────────────────────────────────────────────────────┐${NC}"
printf "${GRAY}│ ${WHITE}%-6s %-48s %-12s %-8s ${GRAY}│${NC}\n" "PID" "MODULE PATH" "TYPE" "STATUS"
echo -e "${GRAY}├───────────────────────────────────────────────────────────────────────────────┤${NC}"

REQUIRED_FILES=(
    "main.py|Kernel"
    "AquaOS/Manager/battery_manager.py|Manager"
    "AquaOS/Manager/emergency_handler.py|Manager"
    "AquaOS/Manager/mission_log.py|Manager"
    "AquaOS/Manager/task_scheduler.py|Manager"
    "AquaOS/System/rover_controller.py|System"
    "AquaOS/System/sensor_manager.py|System"
    "AquaOS/System/swarm_manager.py|System"
    "AquaOS/System/unix_monitor.py|System"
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
        echo -e "${RED}[CRITICAL ERROR] Missing critical module: $file${NC}"
        exit 1
    fi
    ((pid++))
done
echo -e "${GRAY}└───────────────────────────────────────────────────────────────────────────────┘${NC}"

# 5. Package & Log Initialization
touch AquaOS/__init__.py AquaOS/Manager/__init__.py AquaOS/System/__init__.py
touch mission.log

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[ERROR] Python3 is not installed!${NC}"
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
python3 main.py

