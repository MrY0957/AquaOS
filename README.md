
<div align="center">

# 🌊 AquaOS

### Adaptive Underwater Mission Operating Environment System

**Explore the Ocean. Manage Missions. Monitor the System.**

A lightweight Python-based operating environment for simulating
Autonomous Underwater Vehicle (AUV/ROV) missions on Linux.

<br/>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)](https://www.kernel.org/)
[![Shell](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![OS Project](https://img.shields.io/badge/Project-Operating%20Systems-0891B2?style=for-the-badge)]()
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)]()

<br/>

**[Explore Repository](https://github.com/MrY0957/AquaOS)**
&nbsp; • &nbsp;
**[View Source Code](https://github.com/MrY0957/AquaOS/tree/main)**
&nbsp; • &nbsp;
**[Report an Issue](https://github.com/MrY0957/AquaOS/issues)**

</div>

---

## 🌊 Project Overview

**AquaOS (Adaptive Underwater Mission Operating Environment System)** is an educational Operating Systems project designed to demonstrate how fundamental OS concepts can be applied in an underwater exploration environment.

The project simulates underwater operations performed by Autonomous Underwater Vehicles (AUVs) and Remotely Operated Vehicles (ROVs), while integrating real Linux/Unix commands for monitoring the host computer.

Instead of building a complete operating system from scratch, AquaOS provides a modular Python-based environment that demonstrates the interaction between mission management, task scheduling, resource allocation, system monitoring, and emergency handling.

### 🎯 Project Goals

- Demonstrate priority-based task scheduling.
- Simulate battery and resource management.
- Monitor underwater environmental sensor readings.
- Coordinate multiple underwater robotic vehicles.
- Implement rule-based emergency detection.
- Maintain persistent mission activity logs.
- Execute real Linux/Unix commands through Python.
- Understand the relationship between application software and the host operating system.

> **Project Scope:** AquaOS is not a replacement for Linux and does not directly control real submarine or underwater hardware. Underwater missions, sensors, battery levels, and ROV activities are simulated. Linux/Unix monitoring commands inspect the actual host computer.

---

## 📸 Project Preview

<div align="center">

### AquaOS — Mission Control Environment

<!-- Replace the image paths below with the actual filenames in your repository. -->

<img src="Image%20of%20AquaOS%20preview/main-menu.png" width="85%" alt="AquaOS Main Control Center"/>

*Main Control Center — AquaOS command-line interface*

</div>

### System Screenshots

<div align="center">

| Main Control Center | Unix System Monitor |
|:---:|:---:|
| ![Main Menu](Image%20of%20AquaOS%20preview/main-menu.png) | ![Unix Monitor](Image%20of%20AquaOS%20preview/unix-monitor.png) |
| Mission Selection | Linux Host Monitoring |

| Underwater Mission | HydroSwarm Coordination |
|:---:|:---:|
| ![Mission](Image%20of%20AquaOS%20preview/mission.png) | ![Swarm](Image%20of%20AquaOS%20preview/swarm.png) |

</div>

---

## ⚙️ Core Features

### 01. 🌊 AquaMine — Mineral Exploration

Simulates underwater mineral exploration missions.

**Features:**
- Underwater sonar scanning simulation.
- Environmental sensor monitoring.
- Mineral-density detection simulation.
- Mission-based battery consumption.
- Mission completion tracking and logging.

### 02. 🏗️ OceanBuild — Underwater Construction

Simulates underwater construction and maintenance operations.

**Features:**
- Pipeline inspection simulation.
- Construction task management.
- Priority-based mission execution.
- Emergency-first task handling.
- Resource consumption tracking.

### 03. 🤖 HydroSwarm — ROV Coordination

Demonstrates coordination between multiple remotely operated vehicles.

**Features:**
- Multiple ROV registration.
- Task allocation among robotic vehicles.
- ROV status monitoring.
- Simulated swarm operations.
- Mission activity tracking.

### 04. 🔋 Battery & Resource Management

Manages simulated underwater vehicle power resources.

**Features:**
- Battery initialization.
- Mission-based power consumption.
- Battery status monitoring.
- Recharge simulation.
- Low-battery detection.

### 05. 🚨 Emergency Handling

Implements predefined safety rules to detect simulated emergency conditions.

| Condition | System Response |
|:---|:---|
| Battery below 20% | Low Battery Alert |
| Pressure above 120 | Critical Pressure Alert |

**Example Emergency Output:**

```text
!!! LOW BATTERY ALERT !!!
RETURN TO BASE!

!!! CRITICAL PRESSURE !!!
ASCEND IMMEDIATELY!
```

*Note: These are educational simulation thresholds, not real underwater safety standards.*

### 06. 📡 Sensor Monitoring

Simulates environmental monitoring for underwater missions.

| Sensor | Purpose |
|:---|:---|
| Sonar | Underwater object detection simulation |
| Pressure | Water pressure monitoring |
| Temperature | Environmental temperature |
| Mineral Density | Mineral exploration simulation |

### 07. 🖥️ Real Unix System Monitoring

One of the most important features of AquaOS is its integration with the actual Linux/Unix operating system.

Using Python's `subprocess` module, AquaOS executes native system commands and displays their output through its command-line interface.

| Command | Function |
|:---|:---|
| `free -h` | Displays memory usage |
| `df -h` | Displays disk usage |
| `ps aux` | Displays running processes |
| `uptime` | Displays system uptime |
| `tail -n 10 mission.log` | Displays recent mission logs |
| `grep -i KEYWORD mission.log` | Searches mission records |
| `date` | Displays system date and time |
| `uname -a` | Displays kernel and system information |
| `whoami` | Displays current username |

**Important:** Mission simulations run inside AquaOS, whereas Unix commands inspect the real host operating system.

---

## 🏛️ System Architecture

AquaOS follows a modular architecture that separates user interaction, mission operations, resource management, and operating system integration.

### Four-Layer Architecture

```mermaid
flowchart TD
    A["🌊 AquaOS Main Control Center"]

    A --> B["Layer 1: User Interface"]
    B --> C["Layer 2: Mission Management"]
    C --> D["Layer 3: System & Resource Management"]
    D --> E["Layer 4: Host Operating System"]

    B --> B1["CLI Menu"]
    B --> B2["User Input"]

    C --> C1["AquaMine"]
    C --> C2["OceanBuild"]
    C --> C3["HydroSwarm"]
    C --> C4["Task Scheduler"]

    D --> D1["Battery Manager"]
    D --> D2["Sensor Manager"]
    D --> D3["Emergency Handler"]
    D --> D4["Mission Logger"]

    E --> E1["Unix System Monitor"]
    E1 --> E2["subprocess"]
    E2 --> E3["Linux Kernel"]
```

### Architecture Explanation

| Layer | Component | Responsibility |
|:---|:---|:---|
| Layer 1 | User Interface | Handles user input and CLI interaction |
| Layer 2 | Mission Management | Controls exploration, construction, and swarm missions |
| Layer 3 | System & Resource Management | Manages battery, sensors, emergencies, and logs |
| Layer 4 | Host Operating System | Executes real Linux/Unix system commands |

### Mission Execution Workflow

```mermaid
flowchart TD
    A([Start AquaOS]) --> B[Main Control Menu]
    B --> C{Select Operation}

    C -->|Mineral Exploration| D[AquaMine]
    C -->|Construction| E[OceanBuild]
    C -->|Swarm Coordination| F[HydroSwarm]
    C -->|System Monitor| G[Unix Monitor]

    D --> H[Task Scheduler]
    E --> H
    F --> H

    H --> I[Execute Mission]
    I --> J[Update Battery]
    J --> K[Check Emergency Conditions]
    K --> L[Write Mission Log]
    L --> B

    G --> M[Execute Linux Commands]
    M --> N[Display System Information]
    N --> B

    C -->|Exit| O([Shutdown])
```

---

## 📂 Project Structure

The repository currently provides separate `Bash-Shell-Script` and `Python-based` project sections.

```text
AquaOS/
│
├── Bash-Shell-Script/
│   └── [Bash implementation]
│
├── Python-based/
│   └── [Python implementation]
│
└── README.md
```

The two implementations organize the project around different execution approaches.

### Python-Based Implementation

The Python implementation uses modular components to separate mission management and system operations.

| Module | Responsibility |
|:---|:---|
| `main.py` | Main application entry point and CLI |
| `task_scheduler.py` | Priority-based task scheduling |
| `battery_manager.py` | Battery resource management |
| `emergency_handler.py` | Emergency detection |
| `sensor_manager.py` | Sensor simulation |
| `rover_controller.py` | ROV mission operations |
| `swarm_manager.py` | Multi-ROV coordination |
| `unix_monitor.py` | Linux system monitoring |
| `mission_log.py` | Persistent mission logging |

*The module names above describe the Python architecture; check the actual implementation folder for the exact filenames and paths.*

---

## 🔄 How Unix System Monitoring Works

AquaOS uses Python's built-in `subprocess` module to communicate with the host operating system.

### Execution Flow

```mermaid
flowchart LR
    A["AquaOS CLI"] --> B["Unix Monitor"]
    B --> C["Python subprocess"]
    C --> D["Linux Commands"]
    D --> E["Linux Operating System"]
    E --> F["Command Output"]
    F --> G["AquaOS Terminal"]
```

### Example Python Implementation

```python
import subprocess

def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

    except subprocess.TimeoutExpired:
        print("Command execution timed out.")

    except FileNotFoundError:
        print("Command not found.")
```

**Security considerations:**
- Uses predefined command argument lists.
- Avoids unnecessary `shell=True` execution.
- Captures standard output and error output.
- Uses execution timeouts.
- Avoids accepting arbitrary user-provided shell commands.

---

## 🚀 Installation & Setup

### Requirements

Before running AquaOS, make sure you have:

- Python 3.x
- Linux/Unix environment (recommended)
- Git
- Terminal access

No external Python packages are required for the standard-library-based implementation.

### 1. Clone the Repository

```bash
git clone https://github.com/MrY0957/AquaOS.git
```

### 2. Enter the Project Directory

```bash
cd AquaOS
```

### 3. Run the Python-Based Version

```bash
cd Python-based
python main.py
```

### 4. Run the Bash-Based Version

```bash
cd Bash-Shell-Script
chmod +x AquaOS.sh
./AquaOS.sh
```

*Adjust the launcher filename or directory if your current implementation uses a different name.*

---

## 🧪 Operating System Concepts Demonstrated

AquaOS provides practical examples of several fundamental Operating System concepts.

| OS Concept | AquaOS Implementation |
|:---|:---|
| Process / Task Scheduling | Priority-based mission scheduling |
| Resource Management | Battery allocation and consumption |
| Process Coordination | Multiple ROV coordination |
| Event Handling | Emergency detection |
| File Management | Persistent mission logging |
| System Calls / OS Interface | Python `subprocess` integration |
| System Monitoring | Memory, disk, process, and uptime commands |
| Modular System Design | Independent management modules |

---

## 🛠️ Technologies Used

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)

</div>

| Technology | Usage |
|:---|:---|
| Python 3 | Mission simulation and modular application logic |
| Bash | Shell-based execution |
| Linux/Unix | Host operating system |
| subprocess | Native command execution |
| datetime | Timestamp generation |
| File I/O | Mission log persistence |
| Git & GitHub | Version control and project hosting |

---

## 🗺️ Development Roadmap

### ✅ Implemented Project Components

- [x] Command-line mission control interface
- [x] Modular Python project structure
- [x] Priority-based task scheduling
- [x] Battery resource simulation
- [x] Sensor monitoring simulation
- [x] Multi-ROV swarm coordination
- [x] Rule-based emergency handling
- [x] Persistent mission logging
- [x] Linux/Unix system monitoring

### 🔮 Future Improvements

- [ ] Graphical user interface (GUI)
- [ ] Advanced scheduling algorithms (Round Robin, SJF)
- [ ] Live sensor visualization
- [ ] Advanced ROV communication simulation
- [ ] Mission performance analytics
- [ ] More detailed system resource monitoring
- [ ] Configurable mission scenarios

---

## 🎓 Academic Purpose

AquaOS was developed as an educational Operating Systems project to connect theoretical OS concepts with practical programming.

Through a simulated underwater mission environment, the project demonstrates how scheduling, resource management, monitoring, coordination, and logging can work together in a modular software system.

It also introduces the practical use of Python's `subprocess` module to execute native Linux/Unix commands and inspect the actual host operating system.

**The main learning objective is to understand how software components interact with operating system services through a practical project.**

---

## 👨‍💻 Author & Repository

<div align="center">

### YA

**AquaOS — Adaptive Underwater Mission Operating Environment System**

An educational project exploring the connection between Python software systems and Linux operating system concepts.

[![GitHub Repository](https://img.shields.io/badge/GitHub-MrY0957%2FAquaOS-181717?style=for-the-badge&logo=github)](https://github.com/MrY0957/AquaOS)

⭐ If you find this project interesting, consider giving the repository a star!

### 🌊 Explore Deep. Think Modular. Build Smarter.

**A Q U A O S**

</div>
