#!/bin/bash

BATTERY=100
LOG_FILE="mission.log"

log_event() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [PID:$$] $1" >> "$LOG_FILE"
}

check_battery_and_log() {
    log_event "$1 | Battery: ${BATTERY}%"
    if [ "$BATTERY" -lt 20 ]; then
        echo -e "\e[31m!!! LOW BATTERY ALERT (${BATTERY}%) !!! RETURN TO BASE!\e[0m"
        log_event "ALERT: Low Battery (${BATTERY}%)"
    fi
}

show_dashboard() {
    clear
    MEM_USED=$(free -h | awk '/^Mem:/ {print $3 "/" $2}')
    DISK_USED=$(df -h / | awk 'NR==2 {print $5}')
    echo "============================================================"
    echo "  🌊 AQUA-OS MINI SHELL KERNEL v2.0   |   TIME: $(date '+%H:%M:%S')"
    echo "============================================================"
    echo "  [ONBOARD RESOURCES]  MEM: $MEM_USED  |  DISK: $DISK_USED  |  BATT: ${BATTERY}%"
    echo "------------------------------------------------------------"
    echo "  PID      MODULE / FUNCTION           TYPE        STATUS"
    echo "  $$    aquamine_mission()          SYSTEM      [ OK ]"
    echo "  $$    hydroswarm_mission()        SYSTEM      [ OK ]"
    echo "  $$    priority_scheduler()        MANAGER     [ OK ]"
    echo "  $$    unix_monitor()              SYSTEM      [ OK ]"
    echo "  $$    check_battery_and_log()     MANAGER     [ OK ]"
    echo "============================================================"
}

aquamine_mission() {
    if [ "$BATTERY" -lt 20 ]; then
        echo -e "\e[31m[ERROR] Insufficient battery (${BATTERY}%)! Recharge first.\e[0m"
        return
    fi
    echo -e "\e[36m[AquaMine] Deploying ROV-Alpha...\e[0m"
    sleep 1 &
    ROVER_PID=$!
    echo " -> Active Rover Process PID: $ROVER_PID (Scanning seabed minerals...)"
    wait $ROVER_PID
    BATTERY=$((BATTERY - 20))
    echo -e "\e[32m[SUCCESS] Mineral scan complete! Battery is now ${BATTERY}%.\e[0m"
    check_battery_and_log "AquaMine Mission Completed (ROV PID: $ROVER_PID)"
}

hydroswarm_mission() {
    if [ "$BATTERY" -lt 20 ]; then
        echo -e "\e[31m[ERROR] Insufficient battery (${BATTERY}%)! Recharge first.\e[0m"
        return
    fi
    echo -e "\e[36m[HydroSwarm] Spawning 3 concurrent ROV processes...\e[0m"
    (sleep 1) & PID1=$!
    (sleep 1) & PID2=$!
    (sleep 1) & PID3=$!
    echo " -> ROV-1 [PID: $PID1]: Underwater Mapping"
    echo " -> ROV-2 [PID: $PID2]: Pipeline Inspection"
    echo " -> ROV-3 [PID: $PID3]: Sample Collection"
    wait $PID1 $PID2 $PID3
    BATTERY=$((BATTERY - 20))
    echo -e "\e[32m[SUCCESS] Swarm tasks synced & completed! Battery: ${BATTERY}%.\e[0m"
    check_battery_and_log "HydroSwarm Executed (PIDs: $PID1, $PID2, $PID3)"
}

priority_scheduler() {
    echo -e "\e[36m[Task Scheduler] Sorting tasks by OS Priority (1 = Highest)...\e[0m"
    TASKS="3|Painting_Hull\n1|Emergency_Repair\n2|Pipeline_Inspection"
    echo -e "$TASKS" | sort -n | while IFS="|" read -r prio task; do
        echo " -> Executing [Priority $prio]: $task"
        sleep 1
    done
    echo -e "\e[32m[SUCCESS] All queued tasks executed in priority order.\e[0m"
    check_battery_and_log "Priority Scheduler Executed"
}

unix_monitor() {
    echo -e "\e[33m--- REAL HOST LINUX SYSTEM MONITOR ---\e[0m"
    echo "[1] System Uptime:" && uptime
    echo -e "\n[2] Memory Usage (free -h):" && free -h
    echo -e "\n[3] Disk Usage (df -h /):" && df -h /
    echo -e "\n[4] Recent Mission Logs (tail -n 5):"
    [ -f "$LOG_FILE" ] && tail -n 5 "$LOG_FILE" || echo "No logs yet."
    log_event "Unix System Monitor Accessed"
}

# Main CLI Loop
while true; do
    show_dashboard
    echo "  AquaOS Mini Control Interface:"
    echo "  1. Run AquaMine Mission (-20% Batt)"
    echo "  2. Run HydroSwarm Coordination (-20% Batt)"
    echo "  3. Run Priority Task Scheduler"
    echo "  4. Unix System Monitor & Logs"
    echo "  5. Recharge Battery (100%)"
    echo "  6. Exit"
    echo "------------------------------------------------------------"
    read -p "  Select an option [1-6]: " choice
    echo ""
    case $choice in
        1) aquamine_mission ;;
        2) hydroswarm_mission ;;
        3) priority_scheduler ;;
        4) unix_monitor ;;
        5) BATTERY=100; echo "Battery recharged to 100%!"; log_event "Battery Recharged to 100%" ;;
        6) echo "Shutting down AquaOS Mini Shell..."; exit 0 ;;
        *) echo "Invalid option!" ;;
    esac
    echo ""
    read -p "Press [Enter] to return to Control Center..."
done
