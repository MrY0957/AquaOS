class SensorManager:

    def __init__(self):

        self.sonar = 0
        self.pressure = 85
        self.temperature = 12
        self.mineral_density = 0

    def scan_sonar(self):

        self.sonar = 95

        print("Sonar Scanning Completed!")

    def detect_mineral(self):

        self.mineral_density = 78

        print("Mineral Detection Completed!")

    def read_sensors(self):

        print("\n--- SENSOR DATA ---")

        print("Sonar:", self.sonar)
        print("Pressure:", self.pressure, "ATM")
        print("Temperature:", self.temperature, "C")
        print("Mineral Density:", self.mineral_density, "%")
