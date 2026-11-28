# Manager Modules
from AquaOS.Manager.battery_manager import BatteryManager
from AquaOS.Manager.emergency_handler import Emergency_Handler
from AquaOS.Manager.mission_log import log_event
from AquaOS.Manager.task_scheduler import TaskScheduler

# System Modules
from AquaOS.System.rover_controller import RoverController
from AquaOS.System.sensor_manager import SensorManager
from AquaOS.System.swarm_manager import SwarmManager
from AquaOS.System.unix_monitor import unix_monitor



# Initialize Modules

battery = BatteryManager()
sensor = SensorManager()
scheduler = TaskScheduler()
swarm = SwarmManager()
emergency = Emergency_Handler()


# Initialize Rover Controller

rover = RoverController(
    battery,
    sensor,
    scheduler,
    swarm,
    emergency
)


# Main Menu

CYAN = "\033[1;36m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
GRAY = "\033[1;30m"
WHITE = "\033[1;37m"
NC = "\033[0m"

# while True লুপের ভেতরের মেনু অংশ:
while True:
    print(f"\n{GRAY}┌─{CYAN}AquaOS Main Control Interface{GRAY}─────────────────────┐{NC}")
    print(f"{GRAY}│ {GREEN}1.{NC} {WHITE}Deploy Rover (Set Lat/Lon & Depth){NC}             {GRAY}│{NC}")
    print(f"{GRAY}│ {GREEN}2.{NC} {WHITE}Add Task{NC}                                       {GRAY}│{NC}")
    print(f"{GRAY}│ {GREEN}3.{NC} {WHITE}Mission Control (START / END / RESUME){NC}         {GRAY}│{NC}")
    print(f"{GRAY}│ {GREEN}4.{NC} {WHITE}Sensor Monitor{NC}                                 {GRAY}│{NC}")
    print(f"{GRAY}│ {GREEN}5.{NC} {WHITE}Battery Status & Recharge{NC}                      {GRAY}│{NC}")
    print(f"{GRAY}│ {GREEN}6.{NC} {WHITE}Unix System Monitor{NC}                            {GRAY}│{NC}")
    print(f"{GRAY}│ {RED}7.{NC} {WHITE}Exit{NC}                                           {GRAY}│{NC}")
    print(f"{GRAY}└───────────────────────────────────────────────────┘{NC}")


    choice = input("Enter Choice: ").strip()

    print(f"DEBUG: choice = {repr(choice)}")

    # Deploy Rover

    if choice == "1":

        rover.set_location_depth()

    # Add Task

    elif choice == "2":

        rover.add_task()

    # Mission Control

    elif choice == "3":

        rover.mission_control()

    # Sensor Monitor

    elif choice == "4":

        sensor.read_sensors()

    # Battery

    elif choice == "5":

        battery.show_battery()

        answer = input(
            "Recharge battery to 100%? (y/n): "
        ).strip().lower()

        if answer == "y":

            battery.recharge(100)

    # Unix System Monitor

    elif choice == "6":

        unix_monitor(rover)

    # Exit

    elif choice == "7":

        print("\nExiting AquaOS...")

        break

    else:

        print("\nInvalid Choice!")
