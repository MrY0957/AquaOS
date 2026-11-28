from AquaOS.Manager.mission_log import log_event

RED = "\033[1;31m"
YELLOW = "\033[1;33m"
WHITE = "\033[1;37m"
NC = "\033[0m"


class Emergency_Handler:

    def __init__(self):
        self.warning_active = False

    def show_popup(self, title, message, location, depth, elapsed, battery, action):
        # Emergency / Critical / Stranded alerts will always glow in RED
        upper_title = title.upper()
        is_red = any(word in upper_title for word in ["EMERGENCY", "CRITICAL", "STRANDED"])
        box_color = RED if is_red else YELLOW
        text_color = RED if is_red else WHITE

        print(f"\n{box_color}╔" + "═" * 58 + f"╗{NC}")
        print(f"{box_color}║{text_color}" + f"{title}".center(58) + f"{box_color}║{NC}")
        print(f"{box_color}╠" + "═" * 58 + f"╣{NC}")
        print(f"{box_color}║{text_color} Alert    : {message:<46}{box_color}║{NC}")
        print(f"{box_color}║{text_color} Location : {str(location):<46}{box_color}║{NC}")
        print(f"{box_color}║{text_color} Depth    : {str(depth) + 'm':<46}{box_color}║{NC}")
        print(f"{box_color}║{text_color} Time     : {str(elapsed) + 'm':<46}{box_color}║{NC}")
        print(f"{box_color}║{text_color} Battery  : {str(battery) + '%':<46}{box_color}║{NC}")
        print(f"{box_color}║{text_color} Action   : {action:<46}{box_color}║{NC}")
        print(f"{box_color}╚" + "═" * 58 + f"╝{NC}\n")

    # Calculate environmental pressure & temperature based on depth and time cycle
    def calculate_env(self, depth, cycle):
        pressure = 55 + (depth // 20) + (cycle * 2)
        temp = max(2, 20 - (depth // 35))
        return pressure, temp

    def check_system(self, battery, pressure, temp, location, depth, elapsed):
        if pressure > 125 or temp < 3:
            self.show_popup(
                "CRITICAL EMERGENCY - STRANDED",
                "Extreme Pressure / Temp!",
                location, depth, elapsed, battery,
                "Dispatching Backup Rescue Rover"
            )
            log_event(f"CRITICAL EMERGENCY at {location}")
            return "EMERGENCY"

        elif pressure > 105 or temp < 7:
            if not self.warning_active:
                self.show_popup(
                    "WARNING ALERT - RETURNING",
                    "High Pressure / Low Temp Detected!",
                    location, depth, elapsed, battery,
                    "Aborting Task & Returning to Base"
                )
                log_event(f"WARNING at {location}")
                self.warning_active = True
            return "WARNING"

        elif battery <= 20:
            self.show_popup(
                "LOW BATTERY - RETURNING",
                "20% Reserve Limit Reached!",
                location, depth, elapsed, battery,
                "Returning Using Last 20% Reserve"
            )
            log_event(f"LOW BATTERY RETURN at {location}")
            return "LOW_BATTERY"

        return "SAFE"

    def reset(self):
        self.warning_active = False
