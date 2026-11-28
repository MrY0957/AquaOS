
class SwarmManager:

    def __init__(self):

        self.robots = {
            "ROV-1": "STANDBY",
            "ROV-2": "STANDBY",
            "ROV-3": "STANDBY"
        }

    def assign_tasks(self):

        self.robots["ROV-1"] = "UNDERWATER MAPPING"
        self.robots["ROV-2"] = "PIPELINE INSPECTION"
        self.robots["ROV-3"] = "SAMPLE COLLECTION"

        print("Swarm Tasks Assigned!")

    def show_status(self):

        print("\n--- HYDROSWARM STATUS ---")

        for robot, task in self.robots.items():

            print(robot, ":", task)

    def reset(self):

        for robot in self.robots:

            self.robots[robot] = "STANDBY"

        print("All Robots Returned to STANDBY!")
