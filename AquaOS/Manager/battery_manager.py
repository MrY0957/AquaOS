class BatteryManager:

    def __init__(self):
        self.battery = 100
        self.units = {
            "ROV-01": 100,
            "4 Rovers (ROV-B1..B4)": 100,
            "ROV-03": 100
        }

    def show_battery(self):
        print(f"Main Battery Level: {self.battery}%")
        for unit, level in self.units.items():
            print(f"  - {unit}: {level}%")
        return self.battery

    def get_unit_battery(self, unit):
        return self.units.get(unit, self.battery)

    def is_low(self, unit, reserve=20):
        return self.get_unit_battery(unit) <= reserve

    def consume(self, amount, unit=None, reserve=20):
        if amount <= 0:
            print("ERROR: Consumption must be positive!")
            return False

        # If a specific rover unit is passed from RoverController
        if unit:
            curr = self.get_unit_battery(unit)
            if curr <= reserve:
                return curr
            new_val = max(reserve, curr - amount)
            self.units[unit] = new_val
            self.battery = new_val
            return new_val

        # Original behavior if called without unit
        if amount > self.battery:
            print("ERROR: Insufficient Battery!")
            return False

        self.battery -= amount
        print(f"Battery Consumed: {amount}%")
        self.show_battery()
        return True

    def consume_ascent(self, unit, amount=8):
        curr = max(0, self.get_unit_battery(unit) - amount)
        self.units[unit] = curr
        self.battery = curr
        return curr

    def recharge(self, amount=100):
        if amount <= 0:
            print("ERROR: Recharge amount must be positive!")
            return False

        self.battery = min(100, self.battery + amount)
        # Recharge all individual rover units as well
        for unit in self.units:
            self.units[unit] = min(100, self.units[unit] + amount)

        print("Battery Recharged for All Rovers!")
        self.show_battery()
        return True
