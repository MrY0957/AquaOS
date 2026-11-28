import time
from AquaOS.Manager.mission_log import log_event


class RoverController:

    def __init__(self, battery, sensor, scheduler, swarm, emergency):
        self.battery = battery
        self.sensor = sensor
        self.scheduler = scheduler
        self.swarm = swarm
        self.emergency = emergency

        self.coordinates = None
        self.depth = 0
        self.tasks = []
        self.elapsed_min = 0
        self.waiting_tasks = {}

    # Option 1: Deploy Rover
    def set_location_depth(self):
        print("\n--- DEPLOY ROVER ---")
        coords = input("Enter Location (e.g., 10 34 567N, 91 45 120E): ").strip()
        if not coords:
            print("[Error] Location cannot be empty!")
            return

        try:
            depth = int(input("Enter Depth in meters (1-1000): ").strip())
            if not (1 <= depth <= 1000):
                print("[Error] Depth must be between 1 and 1000m!")
                return

            self.coordinates = coords
            self.depth = depth
            self.elapsed_min = 0
            self.waiting_tasks.clear()

            print(f"\n[Saved] Coordinates: {coords} | Depth: {depth}m")
            log_event(f"Rover deployed at {coords}, Depth {depth}m")
        except ValueError:
            print("[Error] Depth must be a valid number!")

    # Option 2: Add Task
    def add_task(self):
        print("\n--- ADD TASK TO ROVER ---")
        print(f"1. AquaMine (ROV-01 | Batt: {self.battery.get_unit_battery('ROV-01')}%)")
        print(f"2. OceanBuild (4 Rovers: ROV-B1..B4 | Batt: {self.battery.get_unit_battery('4 Rovers (ROV-B1..B4)')}%)")
        print(f"3. HydroSwarm (ROV-03 | Batt: {self.battery.get_unit_battery('ROV-03')}%)")

        task_map = {"1": "AquaMine", "2": "OceanBuild", "3": "HydroSwarm"}
        task = task_map.get(input("Select Task (1-3): ").strip())

        if not task:
            print("[Error] Invalid Task Choice!")
            return

        if task == "OceanBuild":
            for name, prio in [("Painting", 1), ("Inspection", 2), ("Construction", 3), ("Emergency Repair", 4)]:
                self.scheduler.add_task(name, prio)

        if task not in self.tasks:
            self.tasks.append(task)
            print(f"\n[Task Added] Current Queue: {self.tasks}")
            log_event(f"Task added: {task}")
        else:
            print("[Info] Task already added!")

    # Get dedicated rover unit
    def _get_rover_unit(self, task):
        return {
            "AquaMine": "ROV-01",
            "OceanBuild": "4 Rovers (ROV-B1..B4)",
            "HydroSwarm": "ROV-03"
        }.get(task, "ROV-01")

    # Run assigned rover module(s)
    def _run_module_tasks(self, task):
        if task == "AquaMine":
            print("\n--- [ROV-01] EXECUTING AQUAMINE ---")
            self.sensor.scan_sonar()
            self.sensor.detect_mineral()
            self.sensor.read_sensors()

        elif task == "OceanBuild":
            print("\n--- [4 ROVERS: ROV-B1..B4] EXECUTING OCEANBUILD ---")
            self.scheduler.show_tasks()
            while self.scheduler.tasks:
                self.scheduler.execute_task()

        elif task == "HydroSwarm":
            print("\n--- [ROV-03] EXECUTING HYDROSWARM ---")
            self.swarm.assign_tasks()
            self.swarm.show_status()

    # Ascend to base using unit's own battery
    def _ascend_unit(self, unit_name):
        print(f"\n>>> [ASCENDING] {unit_name} returning to Base from {self.depth}m...")
        for _ in range(2):
            time.sleep(1.0)
            self.elapsed_min += 15
            batt = self.battery.consume_ascent(unit_name, 8)
            print(f"[Ascent Time: {self.elapsed_min}m] [{unit_name}] Batt: {batt}% | Climbing to Base (0m)")

    # Ascend + Final Popup + Reset
    def _return_and_finish(self, unit_name, title, msg):
        self._ascend_unit(unit_name)
        self.emergency.show_popup(
            title, msg, self.coordinates, self.depth,
            self.elapsed_min, self.battery.get_unit_battery(unit_name), "Docked Safely at Base"
        )
        log_event(f"{title}: {msg}")
        self._reset_mission()

    # Reset Mission
    def _reset_mission(self):
        self.elapsed_min = 0
        self.waiting_tasks.clear()
        self.tasks.clear()
        self.scheduler.clear_tasks()
        self.swarm.reset()
        self.emergency.reset()
        print("\nMission State Reset!")

    # Option 3: Mission Control
    def mission_control(self):
        if not self.coordinates or not self.tasks:
            print("\n[Warning] Set Location/Depth and Add Task first!")
            return

        print("\n" + "=" * 64)
        print(f"Location: {self.coordinates} | Depth: {self.depth}m")
        for t in self.tasks:
            u = self._get_rover_unit(t)
            st = f"WAITING {self.waiting_tasks[t]['work']}%" if t in self.waiting_tasks else "READY"
            print(f"  - {t} [{u}: {self.battery.get_unit_battery(u)}% | {st}]")
        print("Rule: Work 25%/hr | Batt 5%/30m | 20% Reserve per Rover")
        print("=" * 64)

        cmd = input("Enter Command [START / RESUME / END]: ").strip().upper()

        if cmd == "END":
            if self.elapsed_min > 0:
                self._return_and_finish("ROV-01", "ROVER RETURNED TO BASE", "Ended by Operator")
            else:
                self.emergency.show_popup(
                    "ROVER RETURNED TO BASE", "Ended by Operator",
                    self.coordinates, self.depth, 0,
                    self.battery.battery, "Docked Safely at Base"
                )
                self._reset_mission()
            return

        elif cmd == "START":
            run_queue = [t for t in self.tasks if t not in self.waiting_tasks]
            if not run_queue:
                print("[Info] All queued tasks are currently WAITING. Use RESUME!")
                return
            log_event(f"Mission Started for READY tasks: {run_queue}")

        elif cmd == "RESUME":
            run_queue = [t for t in self.tasks if t in self.waiting_tasks]
            if not run_queue:
                print("[Info] No task is in WAITING state. Use START instead!")
                return
            log_event(f"Mission Resumed for WAITING tasks: {run_queue}")

        else:
            print("[Error] Type START, RESUME, or END!")
            return

        current_task, work_done = None, 0.0

        try:
            for task in run_queue:
                current_task = task
                unit = self._get_rover_unit(task)

                if self.battery.is_low(unit):
                    print(f"\n[ERROR] {unit} Battery is {self.battery.get_unit_battery(unit)}%! Recharge first.")
                    continue

                if task in self.waiting_tasks:
                    work_done = self.waiting_tasks.pop(task)["work"]
                    print(f"\n>>> [RESUMED] {unit} continuing {task} from {work_done:.1f}% at {self.depth}m...")
                else:
                    work_done = 0.0
                    print(f"\n>>> [DESCENT] {unit} sinking to {self.depth}m by weight (0% Batt Used)...")
                    time.sleep(1.0)
                    print(f">>> [RUNNING] {unit} active at {self.coordinates} ({self.depth}m) <<<")
                    self._run_module_tasks(task)

                # Work loop using BatteryManager & Emergency_Handler
                while not self.battery.is_low(unit) and work_done < 100.0:
                    time.sleep(1.0)
                    self.elapsed_min += 30
                    work_done = min(100.0, work_done + 12.5)
                    unit_batt = self.battery.consume(5, unit)
                    pressure, temp = self.emergency.calculate_env(self.depth, self.elapsed_min // 30)

                    print(
                        f"[Time: {self.elapsed_min}m] [{unit}] Work: {work_done:.1f}% | "
                        f"Batt: {unit_batt}% | Pressure: {pressure} ATM | Temp: {temp}C"
                    )

                    # Delegate emergency & battery checks to Emergency_Handler
                    sys_status = self.emergency.check_system(
                        unit_batt, pressure, temp, self.coordinates, self.depth, self.elapsed_min
                    )

                    if sys_status == "EMERGENCY":
                        print(f"\n>>> [BACKUP ROVER] Rescue-ROV-02 launched to recover {unit}!")
                        self._reset_mission()
                        return

                    elif sys_status == "WARNING":
                        self._ascend_unit(unit)
                        self._reset_mission()
                        return

                    # 100% Work Done -> Confirm & Ascend to Base!
                    if work_done >= 100.0:
                        self.emergency.show_popup(
                            "TASK 100% COMPLETED", f"{task} Work 100% Done!",
                            self.coordinates, self.depth, self.elapsed_min,
                            unit_batt, "Ascending & Returning to Base"
                        )
                        self._ascend_unit(unit)
                        log_event(f"{task} 100% completed and returned to base")
                        self.tasks.remove(task)
                        break

                    elif sys_status == "LOW_BATTERY":
                        self._ascend_unit(unit)
                        self._reset_mission()
                        return

                    # Every 3 Hours (180 mins) Check-in Message
                    if self.elapsed_min % 180 == 0:
                        hours = self.elapsed_min // 60
                        print(f"\n\033[1;33m>>> [3-HOUR CHECK-IN ({hours}h | {task}: {work_done:.1f}%)] {unit} awaiting command <<<\033[0m")
                        choice = input("Type [RESUME] for Waiting, [END] to Ascend, or [Enter] to Continue: ").strip().upper()

                        if choice == "RESUME":
                            self.waiting_tasks[task] = {"work": work_done}
                            print(f"\n\033[1;33m>>> [WAITING STATE] {unit} holding {task} at {self.depth}m ({work_done:.1f}% Done). <<<\033[0m")
                            log_event(f"{task} placed in WAITING state at {hours}h")
                            return

                        elif choice == "END":
                            self._return_and_finish(unit, "OPERATOR ENDED MISSION", f"Ended at {hours}h ({work_done:.1f}% Done)")
                            return

                        else:
                            print(f"\033[1;32m>>> [CONTINUING] {unit} continuing {task} at {self.depth}m...\033[0m\n")

            # Final Summary Check
            if not self.tasks:
                self.emergency.show_popup(
                    "ALL MISSIONS COMPLETED", "All Tasks Finished & Docked",
                    self.coordinates, self.depth, self.elapsed_min,
                    self.battery.battery, "All Rovers Docked Safely at Base"
                )
                log_event("All Missions Completed")
                self._reset_mission()
            else:
                print(f"\n\033[1;33m[Info] Active tasks finished! Waiting tasks remaining: {list(self.waiting_tasks.keys())}\033[0m")

        except KeyboardInterrupt:
            if current_task:
                self.waiting_tasks[current_task] = {"work": work_done}
            print(f"\n[WAITING] {current_task} held at {self.elapsed_min}m (Work: {work_done:.1f}%).")
            log_event("Mission Paused by Operator")
