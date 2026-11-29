
<div align="center">

# 🌊 AquaOS

### Adaptive Underwater Mission Operating Environment System

**Explore the Ocean. Manage Missions. Monitor the System.**

A lightweight Python-based underwater mission simulation environment  
that demonstrates core Operating System concepts through modular mission management and real Linux system monitoring.

<br>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Unix-black?style=for-the-badge&logo=linux&logoColor=white)](https://www.kernel.org/)
[![Interface](https://img.shields.io/badge/Interface-CLI-00A6A6?style=for-the-badge&logo=windowsterminal&logoColor=white)]()
[![Project](https://img.shields.io/badge/Project-Operating%20Systems-0077B6?style=for-the-badge)]()

[![GitHub Repo](https://img.shields.io/badge/GitHub-MrY0957%2FAquaOS-181717?style=flat&logo=github)](https://github.com/MrY0957/AquaOS)
[![Last Commit](https://img.shields.io/github/last-commit/MrY0957/AquaOS?style=flat&color=blue)](https://github.com/MrY0957/AquaOS/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/MrY0957/AquaOS?style=flat&color=success)](https://github.com/MrY0957/AquaOS)
[![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey?style=flat)]()

---

### 🐠 Underwater Mission Simulation Meets Real Linux System Monitoring

</div>

## 🌌 01. Project Overview

**AquaOS (Adaptive Underwater Mission Operating Environment System)** is a lightweight, modular Python-based operating environment designed to simulate underwater exploration and operational missions.

The project combines simulated underwater mission management with real Linux/Unix system monitoring.

It demonstrates fundamental Operating System concepts through a command-line interface, including:

- Priority-Based Task Scheduling
- Battery and Resource Management
- Multi-Sensor Monitoring
- Multi-ROV Swarm Coordination
- Rule-Based Emergency Handling
- Persistent Mission Logging
- Real-Time Host System Monitoring

AquaOS provides an educational environment for understanding how different system components interact in a modular software architecture.

> **Project Scope:** AquaOS is not a replacement for Linux and does not directly control real submarine hardware. Underwater sensors, battery levels, ROV activities, and missions are simulated. Unix monitoring commands inspect the actual host computer.

---

## 🖼️ 02. Project Preview

<div align="center">

<!-- Replace these example filenames with the actual image filenames -->

<img src="Image of AquaOS preview/AquaOS_ Autonomous Deep-Sea Command Center.png" width="100%" alt="AquaOS Project">

**AquaOS — Underwater Mission Control Environment**

</div>

### 📸 Interface & System Screenshots
<img src="Image of AquaOS preview/MenuFile.png" width="100%" alt="AquaOS Interface">

<div align="center">

<table>
<tr>
<td width="50%" align="center">

**Main Control Center**

<img src="Image of AquaOS preview/main menu.png" width="100%" alt="AquaOS Main Menu">

</td>
<td width="50%" align="center">

**Unix System Monitor**

<img src="Image of AquaOS preview/Unix cmd.png" width="100%" alt="Unix Monitor">

</td>
</tr>

<tr>
<td width="50%" align="center">

**Underwater Mission**

<img src="Image of AquaOS preview/AquaOS2.png" width="100%" alt="Underwater Mission">

</td>
<td width="50%" align="center">

**HydroSwarm Coordination**

<img src="Image of AquaOS preview/AquaOS10.png" width="100%" alt="Swarm Coordinator">

</td>
</tr>
</table>

</div>

---

## 🎯 03. Project Objectives

The primary objectives of AquaOS are:

| No. | Objective | Description |
|:---:|---|---|
| 01 | Task Scheduling | Execute missions based on priority |
| 02 | Resource Management | Simulate battery consumption and recharge |
| 03 | Sensor Monitoring | Monitor simulated underwater sensor readings |
| 04 | Swarm Coordination | Allocate tasks among multiple ROVs |
| 05 | Emergency Handling | Generate alerts based on predefined conditions |
| 06 | Mission Logging | Store timestamped mission events |
| 07 | Unix Monitoring | Execute real Linux commands to inspect the host |

---

## ⚙️ 04. Core Features

### 🌊 AquaMine — Mineral Exploration

Simulates underwater mineral exploration operations.

**Features:**
- Sonar scanning simulation
- Pressure and temperature monitoring
- Mineral-density detection
- Battery consumption tracking
- Mission completion logging

### 🏗️ OceanBuild — Underwater Construction

Simulates underwater construction and maintenance operations.

**Priority-based task order:**

| Priority | Mission |
|:---:|---|
| 4 | Emergency Repair |
| 3 | Inspection |
| 2 | Construction |
| 1 | Painting |

**Features:**
- Pipeline inspection simulation
- Construction task management
- Emergency-first task scheduling
- Maintenance task queue

### 🤖 HydroSwarm — ROV Coordination

Coordinates multiple remotely operated vehicles through simulated task allocation.

| ROV | Assigned Mission |
|---|---|
| ROV-1 | Underwater Mapping |
| ROV-2 | Pipeline Inspection |
| ROV-3 | Sample Collection |

**Features:**
- Robot registration
- Task allocation
- ROV status monitoring
- Simulated swarm activity
- Mission activity logging

### 🔋 Battery Management

- Battery level initialization
- Mission-based battery consumption
- Battery recharge simulation
- Insufficient battery detection

### 🚨 Emergency Handling

AquaOS uses predefined simulation rules to detect critical conditions.

| Condition | Simulated Response |
|---|---|
| Battery below 20% | Low Battery Alert |
| Pressure above 120 | Critical Pressure Alert |

**Example alerts:**

```text
!!! LOW BATTERY ALERT !!!
RETURN TO BASE!

!!! CRITICAL PRESSURE !!!
ASCEND IMMEDIATELY!
```

*These thresholds are educational simulation rules, not real underwater safety limits.*

### 🖥️ Unix System Monitor

One of the key features of AquaOS is its ability to execute actual Linux/Unix commands through Python's `subprocess` module.

| Command | Purpose |
|---|---|
| `free -h` | Display RAM usage |
| `df -h` | Display disk usage |
| `ps aux` | Display running processes |
| `uptime` | Display system uptime |
| `tail -n 10 mission.log` | Display recent mission logs |
| `grep -i KEYWORD mission.log` | Search mission events |
| `date` | Display system date and time |
| `uname -a` | Display Linux system information |
| `whoami` | Display current username |
# 8. 🖥️ Unix System Monitor

AquaOS integrates real Unix commands to monitor the host Linux system.

| Command | Function |
|---|---|
| `free -h` | Display memory usage |
| `df -h` | Display disk usage |
| `ps aux` | Display running processes |
| `uptime` | Display system uptime |
| `tail` | Display recent log entries |

> Unix monitoring commands operate on the actual Linux host system.
> Mission operations are simulated within the AquaOS application.

---


---
# 🏗️ System Architecture

AquaOS uses a modular architecture where each component is responsible
for a specific operation.

```mermaid
flowchart TD

    A["🌊 AquaOS Main Interface"]

    A --> B["Mission Management"]
    A --> C["Sensor Manager"]
    A --> D["Task Scheduler"]
    A --> E["Swarm Manager"]
    A --> F["Emergency Handler"]
    A --> G["Unix System Monitor"]
    A --> H["Mission Logger"]

    B --> I["Battery Manager"]
    D --> I

    B --> J["Mission Execution"]
    E --> J
    F --> J

    G --> K["Linux Host System"]

    K --> L["Memory Monitoring"]
    K --> M["Disk Monitoring"]
    K --> N["Process Monitoring"]
    K --> O["System Information"]

    H --> P["mission.log"]

    classDef main fill:#075985,color:#ffffff,stroke:#38bdf8
    classDef module fill:#164e63,color:#ffffff,stroke:#67e8f9
    classDef system fill:#1e293b,color:#ffffff,stroke:#64748b

    class A main
    class B,C,D,E,F,G,H,I,J module
    class K,L,M,N,O,P system
```

## 🔍 Architecture Overview

| Component | Responsibility |
|---|---|
| `main.py` | Main interface and application coordination |
| `battery_manager.py` | Simulated battery resource management |
| `sensor_manager.py` | Sensor-related operations |
| `task_scheduler.py` | Priority-based task scheduling |
| `swarm_manager.py` | Swarm coordination |
| `emergency_handler.py` | Emergency handling |
| `mission_log.py` | Mission activity logging |
| `unix_monitor.py` | Linux system monitoring |

---
## 🏗️ 05. System Architecture

AquaOS follows a modular four-layer architecture.
flowchart TD
    %% Top Node
    A["🌊 AQUAOS<br/>Underwater Mission Control Center"]

    %% UI & Control Layer
    A --> B["USER INTERFACE<br/>(main.py)"]
    A --> C["MAIN CONTROL<br/>(CLI Menu)"]
    B <--> C

    %% Mission Management Layer
    C --> D["MISSION MANAGEMENT<br/>(task_scheduler.py)"]
    D --> E1["AquaMine<br/>(rover_controller.py)"]
    D --> E2["OceanBuild<br/>(rover_controller.py)"]
    D --> E3["HydroSwarm<br/>(swarm_manager.py)"]

    %% System & Resource Management Layer
    E1 & E2 & E3 --> F["SYSTEM & RESOURCE MANAGEMENT"]
    F --> G1["Battery Manager<br/>(battery_manager.py)"]
    F --> G2["Sensors Manager<br/>(sensor_manager.py)"]
    F --> G3["Emergency Handler<br/>(emergency_handler.py)"]

    %% Telemetry & OS Interface Layer
    G1 & G2 & G3 --> H1["Mission Logger<br/>(mission_log.py -> mission.log)"]
    G1 & G2 & G3 --> H2["Unix Monitor<br/>(unix_monitor.py)"]

    %% Kernel Execution Layer
    H2 --> I["subprocess.run([...])"]
    I --> J["Linux / Unix OS Kernel"]

```

### Architecture Layers

| Layer | Component | Responsibility |
|---|---|---|
| Layer 1 | User Interface | Main menu and user interaction |
| Layer 2 | Mission Management | Exploration, construction, swarm coordination and scheduling |
| Layer 3 | System & Resource Management | Battery, sensors, emergency handling and logging |
| Layer 4 | Host Operating System | Real Linux/Unix command execution |

---

## 🔄 06. How Unix System Monitoring Works

AquaOS connects Python with the host operating system through the `subprocess` module.

### Execution Flow

# 🔄 Mission Workflow

```mermaid
flowchart TD

    A["Start AquaOS"] --> B["Main Menu"]

    B --> C["Select Mission"]

    C --> D["Create Mission Task"]

    D --> E["Task Scheduler"]

    E --> F["Execute Mission"]

    F --> G["Update Battery"]

    G --> H["Log Mission Event"]

    H --> I["Return to Main Menu"]

    I --> B

    B --> J["Unix System Monitor"]

    J --> K["Execute Linux Commands"]

    K --> L["Display System Information"]

    L --> I

    B --> M["Exit AquaOS"]

    classDef start fill:#0891b2,color:#ffffff
    classDef process fill:#164e63,color:#ffffff
    classDef stop fill:#334155,color:#ffffff

    class A start
    class B,C,D,E,F,G,H,I,J,K,L process
    class M stop
```

---

## 🖥️ Unix System Monitor Architecture

AquaOS integrates with the host Unix/Linux kernel using Python's `subprocess` module to execute diagnostic commands safely and capture output in real time:

```mermaid
flowchart TD
    A["🖥️ AquaOS Main Menu<br/>(main.py)"] --> B["📊 Unix System Monitor"]
    B --> C["🐍 unix_monitor.py"]
    C --> D["⚙️ subprocess.run([...])"]
    D --> E["🐧 Linux Executes Command"]
    E --> F["📥 Command Output Captured<br/>(stdout / stderr)"]
    F --> G["📺 Output Displayed in AquaOS"]
```

### Example Implementation (`unix_monitor.py`)

```python
import subprocess

def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=15
        )

        print(result.stdout)

    except FileNotFoundError:
        print("Command Not Found!")

    except subprocess.CalledProcessError:
        print("Unable to Execute Command!")

    except subprocess.TimeoutExpired:
        print("Command Timed Out!")
```

### Security Considerations

- Uses predefined command argument lists.
- Avoids `shell=True`.
- Does not accept arbitrary shell commands.
- Uses a timeout to prevent indefinite command execution.

---

## 📁 07. Project Structure

## ✨ Key Features

- **Resource & Task Management (`Manager/`)**:
  - `task_scheduler.py` — Schedules and prioritizes system/rover tasks.
  - `battery_manager.py` — Monitors power consumption and battery health.
  - `emergency_handler.py` — Detects critical faults and triggers failsafe protocols.
  - `mission_log.py` — Records system events and telemetry into `mission.log`.
- **Hardware & System Control (`System/`)**:
  - `rover_controller.py` — Controls navigation and movement commands.
  - `sensor_manager.py` — Reads and processes environmental sensor inputs.
  - `swarm_manager.py` — Coordinates communication across multiple rover units.
  - `unix_monitor.py` — Executes native Linux/Unix diagnostics directly from AquaOS.

---

```text
AquaOS/
├── Manager/
│   ├── __init__.py
│   ├── battery_manager.py
│   ├── emergency_handler.py
│   ├── mission_log.py
│   └── task_scheduler.py
├── System/
│   ├── __init__.py
│   ├── rover_controller.py
│   ├── sensor_manager.py
│   ├── swarm_manager.py
│   └── unix_monitor.py
├── AquaOS.bat          # Windows launcher
├── AquaOS.sh           # Linux/macOS launcher
├── main.py             # Main entry point
├── mission.log         # Runtime log file
└── README.md
```

---
*The inner module filenames and preview filenames above represent the intended project organization; adjust them if your current repository uses different names.*

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Main application and menu control |
| `battery_manager.py` | Battery consumption and recharge simulation |
| `sensor_manager.py` | Sonar, pressure, temperature and mineral-density simulation |
| `scheduler.py` | Priority-based task scheduling |
| `swarm_manager.py` | ROV task allocation and coordination |
| `emergency_handler.py` | Battery and pressure emergency alerts |
| `mission_logger.py` | Timestamped mission event logging |
| `unix_monitor.py` | Real Linux system monitoring |
| `mission.log` | Persistent mission event records |

---

## 💻 08. Installation & Setup

### Requirements

- Python 3.x
- Linux / Unix environment
- Terminal access
- No external Python packages required for the described implementation

## 🚀 How to Clone & Run

### 🐧 Linux / macOS
```bash
git clone https://github.com && cd AquaOS && bash AquaOS.sh
```

### 🪟 Windows (CMD / PowerShell)
```cmd
git clone https://github.com && cd AquaOS && AquaOS.bat
```

> **💡 Tip (Windows):** Once cloned, you can also open the `AquaOS` folder and simply **double-click `AquaOS.bat`** anytime to launch AquaOS without using the terminal.


---

# 🚀 Application Interface

When AquaOS starts, it provides an interactive mission control menu.
<img src="AquaOS/Image of AquaOS preview/MenuFile.png" width="100%" alt="AquaOS Underwater Mission Operating Environment Menu File">

# 🪨 Example: Mineral Exploration
<img src="AquaOS/Image of AquaOS preview/AquaOS4.png" width="100%" alt="Mineral Exploration">
```text
Mission Selected: Mineral Exploration

Mission Task: Scan Mineral Zone
Priority: 3

Executing Mission...

Mission Executed Successfully!

Battery Consumption: Updated
Mission Log: Updated
```

---

# 🏗️ Example: Construction Mission

```text
Mission Selected: Construction Mission

Mission Task: Pipeline Inspection
Priority: 5

Executing Mission...

Mission Executed Successfully!

Battery Consumption: Updated
Mission Log: Updated
```

---

# 🖥️ Unix System Monitor

The Unix System Monitor provides an interactive interface for executing
system monitoring commands.
<img src="AquaOS/Image of AquaOS preview/Unix cmd.png" width="100%" alt="Unix Command">

```text
========================================
      AquaOS - Unix System Monitor
========================================

1. Memory Monitoring
2. Disk Monitoring
3. Process Monitoring
4. Back to Main Menu

Select an option:
```

### Memory Monitoring

```bash
free -h
```

Displays memory usage information from the Linux system.

### Disk Monitoring

```bash
df -h
```

Displays filesystem disk usage.

### Process Monitoring

```bash
ps aux
```

Displays currently running processes.

---

# 🖼️ Project Visuals

<div align="center">

### 🌊 AquaOS Mission Environment

<img src="AquaOS/Image of AquaOS preview/AquaOS1.png" width="100%" alt="Mineral Exploration">

</div>

---

<div align="center">

### 🖥️ AquaOS Application Preview

<img src="AquaOS/Image of AquaOS preview/MenuFile.png" width="100%" alt="Mineral Exploration">

</div>

---

<div align="center">

### 🏗️ AquaOS System Architecture

| Component | Responsibility |
|---|---|
| `main.py` | Main interface and application coordination |
| `battery_manager.py` | Simulated battery resource management |
| `sensor_manager.py` | Sensor-related operations |
| `task_scheduler.py` | Priority-based task scheduling |
| `swarm_manager.py` | Swarm coordination |
| `emergency_handler.py` | Emergency handling |
| `mission_log.py` | Mission activity logging |
| `unix_monitor.py` | Linux system monitoring |

---

</div>

---

<div align="center">

### ⚓ Underwater Mission Workflow

```mermaid
flowchart TD

    A["Start AquaOS"] --> B["Main Menu"]

    B --> C["Select Mission"]

    C --> D["Create Mission Task"]

    D --> E["Task Scheduler"]

    E --> F["Execute Mission"]

    F --> G["Update Battery"]

    G --> H["Log Mission Event"]

    H --> I["Return to Main Menu"]

    I --> B

    B --> J["Unix System Monitor"]

    J --> K["Execute Linux Commands"]

    K --> L["Display System Information"]

    L --> I

    B --> M["Exit AquaOS"]

    classDef start fill:#0891b2,color:#ffffff
    classDef process fill:#164e63,color:#ffffff
    classDef stop fill:#334155,color:#ffffff

    class A start
    class B,C,D,E,F,G,H,I,J,K,L process
    class M stop
```

---


</div>

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Linux | Host operating system |
| `subprocess` | Unix command execution |
| `datetime` | Date and time operations |
| File Handling | Persistent mission logs |
| Git | Version control |
| GitHub | Project hosting and documentation |

---

# 🧠 Operating System Concepts

| Concept | Demonstration |
|---|---|
| Task Scheduling | Priority-based mission scheduler |
| Resource Management | Simulated battery management |
| System Monitoring | Unix command integration |
| Process Monitoring | `ps` command |
| Memory Monitoring | `free` command |
| Disk Monitoring | `df` command |
| Logging | Persistent mission event records |
| Modular Programming | Separate Python modules |

---

# 🗺️ Development Roadmap

- [x] Interactive mission control interface
- [x] Modular Python architecture
- [x] Mission task scheduling
- [x] Battery resource simulation
- [x] Mission logging
- [x] Unix system monitoring
- [x] Sensor management module
- [x] Swarm coordination module
- [x] Emergency handling module
- [ ] Advanced mission simulation
- [ ] Improved sensor data visualization
- [ ] Advanced scheduling algorithms
- [ ] Mission performance analytics
- [ ] GUI monitoring dashboard
- [ ] Expanded system monitoring

---

# 🔮 Future Development

Potential future improvements for AquaOS include:

- Real-time underwater mission dashboards.
- Advanced scheduling algorithms.
- Simulated underwater communication.
- Mission analytics and performance reports.
- Improved emergency handling.
- GUI-based system monitoring.
- Enhanced Linux resource monitoring.
- Expanded autonomous mission simulation.

---

# 🎓 Academic Purpose

AquaOS is developed as an educational Operating Systems project.

It demonstrates how operating system concepts can be explored through
a practical Python-based application that combines simulated mission
operations, scheduling, resource management, modular architecture and
real Unix system monitoring.

The project is intended to provide practical experience with Linux,
Python programming, system-level operations and software design.

---

# 👨‍💻 Developer

<div align="center">

### MrY0957

**Python Developer | Linux Enthusiast | Software Engineering Learner**

Exploring software development, operating systems, automation and
system-oriented programming through practical projects.

</div>

---

# ⭐ Support

If you find AquaOS interesting or useful for learning operating system
concepts, consider giving the repository a ⭐.

<div align="center">

## 🌊 AquaOS

### A Smart OS for the Deep

**Explore the Depths. Monitor the System. Execute the Mission.**

</div>
## 🕹️ 09. Application Menu

The main control center provides access to the primary mission modules.

```text
================================
             AQUAOS
================================

1. AquaMine
2. OceanBuild
3. HydroSwarm
4. Sensor Monitor
5. Battery Status
6. Unix System Monitor
7. System Status
8. Exit

Select Mission:
```

### Unix Monitor Menu

```text
===== AQUAOS UNIX MONITOR =====

1. Memory
2. Disk
3. Processes
4. Uptime
5. Recent Mission Logs
6. Search Mission Logs
7. Back

Select Option:
```

---

## 🧪 10. Testing & Validation

The following test cases can be used to validate AquaOS functionality.

| Test Case | Input / Action | Expected Result |
|---|---|---|
| Task Priority | Add priorities 3 and 5 | Priority 5 executes first |
| Low Battery | Battery = 15% | Return-to-base alert |
| High Pressure | Pressure = 125 | Ascend alert |
| Swarm Allocation | Start HydroSwarm | Three ROV tasks assigned |
| Unix Memory | Select Memory | Executes `free -h` |
| Mission Logging | Complete a mission | Timestamp saved to log |

### Additional Validation

- Battery must remain between 0% and 100%.
- Empty task queues should not crash the application.
- Missing commands should display helpful errors.
- Mission logs should persist after restarting the application.
- Repeated menu selections should be checked for unintended duplicate tasks.

---

## 🗓️ 11. Development Roadmap

| Week | Development Focus | Expected Outcome |
|:---:|---|---|
| 01 | Python OOP and project structure | Main menu |
| 02 | Battery, sensors and emergency handler | Resource management |
| 03 | Scheduler and mission modules | Priority-based missions |
| 04 | HydroSwarm coordination | Multi-ROV simulation |
| 05 | Linux command integration | Unix system monitor |
| 06 | Logging, integration and documentation | Completed project |

---

## 🚀 12. Demo Workflow

A typical AquaOS demonstration can follow this sequence:

1. Initialize the AquaOS environment.
2. Inspect host RAM, disk and system uptime.
3. Monitor active Linux processes.
4. Start an AquaMine exploration mission.
5. Execute an OceanBuild task through priority scheduling.
6. Assign missions to three ROVs using HydroSwarm.
7. Trigger simulated emergency conditions.
8. Save and inspect mission history.

---

## 🔮 13. Future Improvements

Potential future development ideas include:

- Interactive terminal dashboard
- Graphical User Interface (GUI)
- More advanced priority scheduling algorithms
- Dynamic sensor simulation
- Improved battery and resource allocation
- ROV failure and recovery simulation
- Mission history visualization
- More detailed system performance monitoring
- Unit testing and automated integration testing

---

## 📚 14. Learning Outcomes

Through AquaOS, the project demonstrates practical applications of:

- Python Object-Oriented Programming
- Modular Software Design
- Operating System Fundamentals
- Priority-Based Scheduling
- Resource Management
- Process Management
- Linux/Unix Command Execution
- Python `subprocess` Module
- Exception Handling
- File Handling and Persistent Logging

---

## 👨‍💻 15. Author & Repository

<div align="center">

### Developed by MrY0957

**AquaOS — Adaptive Underwater Mission Operating Environment System**

An educational project exploring the connection between Python software systems and Linux operating system concepts.

<br>

[![GitHub](https://img.shields.io/badge/GitHub-MrY0957-181717?style=for-the-badge&logo=github)](https://github.com/MrY0957)
[![Repository](https://img.shields.io/badge/Repository-AquaOS-0077B6?style=for-the-badge&logo=github)](https://github.com/MrY0957/AquaOS)

<br>

**⭐ If you find this project interesting, consider giving it a star!**

<br>

*Explore Deep. Think Modular. Build Smarter.*

🌊 **AQUAOS** 🌊

</div>
