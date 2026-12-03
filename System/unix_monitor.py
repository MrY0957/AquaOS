import os
import time
import subprocess

LOG_FILE = "mission.log"
OS_BOOT_TIME = time.time()

# ANSI Colors (btop theme)
CYAN = "\033[1;36m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
MAGENTA = "\033[1;35m"
RED = "\033[1;31m"
GRAY = "\033[1;30m"
WHITE = "\033[1;37m"
NC = "\033[0m"

def make_bar(percent, width=20, color=GREEN):
    filled = int((percent / 100) * width)
    return f"{color}{'█' * filled}{GRAY}{'░' * (width - filled)}{NC}"

def unix_monitor(rover=None):
    while True:
        print(f"\n{GRAY}┌─{CYAN}AquaOS - Embedded Unix System Monitor{GRAY}────────────────────────────────────┐{NC}")
        print(f"{GRAY}│ {WHITE}Commands:{NC} {GREEN}free{NC} (Mem) | {MAGENTA}df{NC} (Disk) | {YELLOW}ps{NC} (Proc) | {CYAN}uptime{NC} | {BLUE}grep{NC} | {BLUE}tail{NC} | {RED}exit{NC} {GRAY}│{NC}")
        print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

        sub = input(f"{GREEN}AquaOS@rover{NC}:{CYAN}~${NC} ").strip().lower()

        # 1. free -> AquaOS Onboard Memory with Progress Bar
        if sub == "free":
            active_tasks = len(rover.tasks) if rover else 0
            used_mem = 128 + (active_tasks * 24)
            total_mem = 512
            free_mem = total_mem - used_mem
            pct = int((used_mem / total_mem) * 100)

            print(f"\n{GRAY}┌─{YELLOW}mem (AquaOS Onboard RAM){GRAY}────────────────────────────────────────────────┐{NC}")
            print(f"{GRAY}│ {WHITE}Total: {CYAN}{total_mem} MB{NC}  |  {WHITE}Used: {YELLOW}{used_mem} MB ({pct}%){NC}  |  {WHITE}Free: {GREEN}{free_mem} MB{NC}                 {GRAY}│{NC}")
            print(f"{GRAY}│ {WHITE}Usage: {make_bar(pct, 36, GREEN)}  {CYAN}{pct}%{NC}                        {GRAY}│{NC}")
            print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

        # 2. df -> AquaOS Project Directory Disk Usage
        elif sub == "df":
            try:
                folder_size = subprocess.check_output(["du", "-sh", "."], text=True).split()[0]
            except Exception:
                folder_size = "56K"
            log_bytes = os.path.getsize(LOG_FILE) if os.path.exists(LOG_FILE) else 0

            print(f"\n{GRAY}┌─{MAGENTA}disks (AquaOS Embedded Filesystem){GRAY}───────────────────────────────────────┐{NC}")
            print(f"{GRAY}│ {WHITE}Mount: {CYAN}/aquaos_root{NC}   |  {WHITE}Project Used: {GREEN}{folder_size:<6}{NC} |  {WHITE}Log Size: {YELLOW}{log_bytes:<6} Bytes{NC} {GRAY}│{NC}")
            print(f"{GRAY}│ {WHITE}Disk : {make_bar(18, 36, MAGENTA)}  {CYAN}18% (2.0 GB Cap){NC}           {GRAY}│{NC}")
            print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

       
        # 3. ps -> AquaOS Process Monitor
        elif sub == "ps":

            print(f"\n{GRAY}┌─{GREEN}AquaOS Process Monitor{GRAY}─────────────────────────────────────────────┐{NC}")
            print(f"{WHITE}{'PID':<7} {'USER':<10} {'STAT':<12} {'MEM':<8} {'COMMAND':<30}{NC}")
            print(f"{GRAY}├──────────────────────────────────────────────────────────────────────────┤{NC}")

            # AquaOS Kernel
            print(f"{CYAN}{'101':<7} {'aquaos':<10} {'RUNNING':<12} {'42MB':<8} {'AquaOS Kernel':<30}{NC}")

            # Rover Tasks
            if rover and rover.tasks:

                for idx, task in enumerate(rover.tasks, start=102):

                    if task in rover.waiting_tasks:
                        status = "WAITING"

                    elif task in rover.running_tasks:
                        status = "RUNNING"

                    else:
                        status = "READY"

                    unit = rover._get_rover_unit(task)

                    print(
                        f"{YELLOW}{idx:<7} {'aquaos':<10} "
                        f"{status:<12} {'24MB':<8} "
                        f'{task + " (" + unit + ")":<30}{NC}'
                    )

            else:
                print(f"{GRAY}No active Rover processes.{NC}")

            print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

        # 4. uptime -> AquaOS System Uptime & Battery Load
        elif sub == "uptime":
            elapsed = int(time.time() - OS_BOOT_TIME)
            mins, secs = divmod(elapsed, 60)
            hrs, mins = divmod(mins, 60)
            batt = rover.battery.battery if rover else 100

            print(f"\n{GRAY}┌─{CYAN}uptime & telemetry{GRAY}───────────────────────────────────────────────────────┐{NC}")
            print(f"{GRAY}│ {WHITE}Uptime : {GREEN}{hrs}h {mins}m {secs}s{NC}   |   {WHITE}Active Rover: {CYAN}1{NC}   |   {WHITE}Battery: {make_bar(batt, 15, GREEN)} {CYAN}{batt}%{NC}  {GRAY}│{NC}")
            print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

        # 5. grep -> Search Mission Logs
        
        elif sub == "grep":

            if not os.path.exists(LOG_FILE):
                print("Mission log file not found!")
                continue

            search_options = {
                "1": ("Rover Deployment", "Rover deployed"),
                "2": ("Task Added", "Task added"),
                "3": ("Mission Started", "Mission Started"),
                "4": ("Mission Resumed", "Mission Resumed"),
                "5": ("Waiting Tasks", "WAITING"),
                "6": ("Mission Completed", "100% completed"),
                "7": ("Mission Paused", "Mission Paused")
            }

            print("\n===== Mission Log Search =====")

            for key, (label, keyword) in search_options.items():
                print(f"{key}. {label}")

            print("8. Custom Keyword")
            print("9. Back")

            search_choice = input("\nSelect Option: ").strip()

            if search_choice == "9":
                continue

            if search_choice in search_options:
                label, keyword = search_options[search_choice]

            elif search_choice == "8":
                keyword = input("Enter Custom Keyword: ").strip()

                if not keyword:
                    print("Keyword cannot be empty!")
                    continue

            else:
                print("Invalid choice!")
                continue

            results = []

            with open(LOG_FILE, "r") as file:
                for line in file:
                    if keyword.lower() in line.lower():
                        results.append(line.strip())

            print(f"\n===== Search Results: {keyword} =====")

            if results:
                for result in results:
                    print(result)

                print(f"\nTotal Results Found: {len(results)}")
            else:
                print("No matches found.")

        # 6. tail -> View Recent Mission Logs
        elif sub == "tail":
            if not os.path.exists(LOG_FILE):
                print(f"{RED}[Error] '{LOG_FILE}' does not exist yet!{NC}")
            else:
                lines = input(f"{YELLOW}Number of recent lines (default 10): {NC}").strip()
                count = int(lines) if lines.isdigit() else 10
                with open(LOG_FILE, "r") as f:
                    all_lines = f.readlines()
                print(f"\n{GRAY}┌─{BLUE}tail -n {count} {LOG_FILE}{GRAY}──────────────────────────────────────────────────┐{NC}")
                for line in all_lines[-count:]:
                    print(f"{CYAN}  • {WHITE}{line.strip()}{NC}")
                print(f"{GRAY}└──────────────────────────────────────────────────────────────────────────┘{NC}")

        elif sub in ["exit", "back", "quit"]:
            print(f"\n{YELLOW}Returning to Main Menu...{NC}")
            break
        elif sub == "":
            continue
        else:
            print(f"{RED}[Error] Invalid command '{sub}'! Try: free, df, ps, uptime, grep, tail, exit{NC}")
