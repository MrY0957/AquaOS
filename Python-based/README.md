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

## 📊 Project Presentation

> ### 🖥️ [▶️ Click Here to Launch Live Slideshow](https://1drv.ms/p/c/f78f928478210231/IQQf1Irlh7i-SYI5Oqaq18jiAZOytrCoxQTa26pkxts9dM4?wdAr=1.7777777777777777)
> *Opens the full-screen presentation directly in your browser without downloading.*

> ### 🎨 [▶️ Launch Full-Screen Live Slideshow (Canva)](https://www.canva.com/design/DAHcyXmlXhk/XUsgS6W7HTdX7hlQ18Ce5A/view)
> *Opens directly in clean and fast full-screen slideshow mode without the Canva editor.*

## 01. Abstraction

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
### 02. Project Overview
<div align="center">
<!-- Replace these example filenames with the actual image filenames -->
<img src="Image of AquaOS preview/AquaOS_ Autonomous Deep-Sea Command Center.png" width="100%" alt="AquaOS Project">
  
  **AquaOS — Adaptive Underwater Mission Operating Environment System**
</div>

#### Interface & System Screenshots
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

<img src="Image of AquaOS preview/unix cmd.jpg" width="100%" alt="Unix Monitor">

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

### 03. Project Structure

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

#### Core Objectives & System Modules

The primary objectives of **AquaOS** and their corresponding modules across `Manager/` and `System/` are:

| No. | Objective | Module / File | Responsibility |
|---|---|---|---|
| 0  | **System Control** | `main.py` | Drives the main application loop and interactive CLI menu |
| 01 | **Task Scheduling** | `Manager/task_scheduler.py` | Queues and executes underwater missions based on priority order |
| 02 | **Resource Management** | `Manager/battery_manager.py` | Simulates battery consumption, tracking, and recharge cycles |
| 03 | **Rover & Mission Execution** | `System/rover_controller.py` | Controls navigation, movement, and AquaMine/OceanBuild execution |
| 04 | **Sensor Monitoring** | `System/sensor_manager.py` | Simulates sonar, pressure, temperature, and mineral-density readings |
| 05 | **Swarm Coordination** | `System/swarm_manager.py` | Allocates tasks and coordinates operations among multiple ROVs |
| 06 | **Emergency Handling** | `Manager/emergency_handler.py` | Triggers battery and pressure emergency alerts based on safety rules |
| 07 | **Mission Logging** | `Manager/mission_log.py`<br>`mission.log` | Stores timestamped mission events and persistent records |
| 08 | **Unix Monitoring** | `System/unix_monitor.py` | Executes real Linux/Unix commands to inspect host system health |

Key Features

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
*The inner module filenames and preview filenames above represent the intended project organization; adjust them if your current repository uses different names.*

### 04. Core Features
<table width="100%">
  <!-- 1. AquaMine -->
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="Image of AquaOS preview/aquamine.jpg" alt="AquaMine Simulation" width="100%"/>
    </td>
    <td width="60%" valign="top">
      <h3>🌊 AquaMine — Mineral Exploration</h3>
      <p>Simulates underwater mineral exploration operations.</p>
      <p><b>Features:</b></p>
      <ul>
        <li>Sonar scanning simulation</li>
        <li>Pressure and temperature monitoring</li>
        <li>Mineral-density detection</li>
        <li>Battery consumption tracking</li>
        <li>Mission completion logging</li>
      </ul>
    </td>
  </tr>
  <!-- 2. OceanBuild -->
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="Image of AquaOS preview/Ocean Build.jpg" alt="OceanBuild Simulation" width="100%"/>
    </td>
    <td width="50%" valign="top">
      <h3>🏗️ OceanBuild — Underwater Construction</h3>
      <p>Simulates underwater construction and maintenance operations.</p>
      <p><b>Priority-based task order:</b></p>
      <table width="100%">
        <thead>
          <tr>
            <th align="center">Priority</th>
            <th>Mission</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td align="center">4</td>
            <td>Emergency Repair</td>
          </tr>
          <tr>
            <td align="center">3</td>
            <td>Inspection</td>
          </tr>
          <tr>
            <td align="center">2</td>
            <td>Construction</td>
          </tr>
          <tr>
            <td align="center">1</td>
            <td>Painting</td>
          </tr>
        </tbody>
      </table>
      <p><b>Features:</b></p>
      <ul>
        <li>Pipeline inspection simulation</li>
        <li>Construction task management</li>
        <li>Emergency-first task scheduling</li>
        <li>Maintenance task queue</li>
      </ul>
    </td>
  </tr>

  <!-- 3. HydroSwarm -->
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="Image of AquaOS preview/hydroswarm.jpg" alt="HydroSwarm ROV" width="100%"/>
    </td>
    <td width="60%" valign="top">
      <h3>🤖 HydroSwarm — ROV Coordination</h3>
      <p>Coordinates multiple remotely operated vehicles through simulated task allocation.</p>
      <table width="100%">
        <thead>
          <tr>
            <th>ROV</th>
            <th>Assigned Mission</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>ROV-1</td>
            <td>Underwater Mapping</td>
          </tr>
          <tr>
            <td>ROV-2</td>
            <td>Pipeline Inspection</td>
          </tr>
          <tr>
            <td>ROV-3</td>
            <td>Sample Collection</td>
          </tr>
        </tbody>
      </table>
      <p><b>Features:</b></p>
      <ul>
        <li>Robot registration</li>
        <li>Task allocation</li>
        <li>ROV status monitoring</li>
        <li>Simulated swarm activity</li>
        <li>Mission activity logging</li>
      </ul>
    </td>
  </tr>
  <!-- 4. Battery Management -->
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="Image of AquaOS preview/battery manage.jpg" alt="Battery Management" width="100%"/>
    </td>
    <td width="60%" valign="top">
      <h3>🔋 Battery Management</h3>
      <ul>
        <li>Battery level initialization</li>
        <li>Mission-based battery consumption</li>
        <li>Battery recharge simulation</li>
        <li>Insufficient battery detection</li>
      </ul>
    </td>
  </tr>
  <!-- 5. Emergency Handling -->
  <tr>
    <td width="40%" align="center" valign="middle">
      <img src="Image of AquaOS preview/emergency Handling.jpg" alt="Emergency Handling" width="100%"/>
    </td>
    <td width="60%" valign="top">
      <h3>🚨 Emergency Handling</h3>
      <p>AquaOS uses predefined simulation rules to detect critical conditions.</p>
      <table width="100%">
        <thead>
          <tr>
            <th>Condition</th>
            <th>Simulated Response</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Battery below 20%</td>
            <td>Low Battery Alert</td>
          </tr>
          <tr>
            <td>Pressure above 120</td>
            <td>Critical Pressure Alert</td>
          </tr>
        </tbody>
      </table>
      <p><b>Example alerts:</b></p>
      <pre><code>!!! LOW BATTERY ALERT !!!
RETURN TO BASE!

!!! CRITICAL PRESSURE !!!
ASCEND IMMEDIATELY!</code></pre>
      <p><i>These thresholds are educational simulation rules, not real underwater safety limits.</i></p>
    </td>
  </tr>
  <!-- 6. Unix System Monitor (Full Width inside Main Table) -->
  <tr>
    <td colspan="2" valign="top">
      <h3>🖥️ Unix System Monitor</h3>
      <p align="center">
        <img src="Image of AquaOS preview/Unix cmd.png" alt="Unix System Monitor" width="100%"/>
      </p>
      <p>AquaOS integrates real Unix commands to monitor the host Linux system. One of the key features of AquaOS is its ability to execute actual Linux/Unix commands through Python's <code>subprocess</code> module.</p>
      <table width="100%">
        <thead>
          <tr>
            <th>Command</th>
            <th>Purpose</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><code>free -h</code></td>
            <td>Display RAM usage</td>
          </tr>
          <tr>
            <td><code>df -h</code></td>
            <td>Display disk usage</td>
          </tr>
          <tr>
            <td><code>ps aux</code></td>
            <td>Display running processes</td>
          </tr>
          <tr>
            <td><code>uptime</code></td>
            <td>Display system uptime</td>
          </tr>
          <tr>
            <td><code>tail -n 10 mission.log</code></td>
            <td>Display recent mission logs</td>
          </tr>
          <tr>
            <td><code>grep -i KEYWORD mission.log</code></td>
            <td>Search mission events</td>
          </tr>
          <tr>
            <td><code>date</code></td>
            <td>Display system date and time</td>
          </tr>
          <tr>
            <td><code>uname -a</code></td>
            <td>Display Linux system information</td>
          </tr>
          <tr>
            <td><code>whoami</code></td>
            <td>Display current username</td>
          </tr>
        </tbody>
      </table>
      <blockquote>
        <p>Unix monitoring commands operate on the actual Linux host system. Mission operations are simulated within the AquaOS application.</p>
      </blockquote>
    </td>
  </tr>
</table>

### 🏗️ 05. System Architecture

AquaOS uses a modular architecture where each component is responsible for a specific operation.
```mermaid
flowchart TD

    A[" AquaOS Main Interface"]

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

🔍 Architecture Overview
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

AquaOS follows a modular four-layer architecture.
```mermaid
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

Architecture Layers
| Layer | Component | Responsibility |
|---|---|---|
| Layer 1 | User Interface | Main menu and user interaction |
| Layer 2 | Mission Management | Exploration, construction, swarm coordination and scheduling |
| Layer 3 | System & Resource Management | Battery, sensors, emergency handling and logging |
| Layer 4 | Host Operating System | Real Linux/Unix command execution |
---

#### 06. How Unix System Monitoring Works

AquaOS connects Python with the host operating system through the `subprocess` module.

**Mission Workflow**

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
**Unix System Monitor Architecture**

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

Security Considerations
- Uses predefined command argument lists.
- Avoids `shell=True`.
- Does not accept arbitrary shell commands.
- Uses a timeout to prevent indefinite command execution.

---

## 07. Installation & Setup

### Requirements

- Python 3.x
- Linux / Unix environment
- Terminal access
- No external Python packages required for the described implementation

### 🚀 How to Clone & Run

#### 🐧 Linux / macOS
```bash
git clone https://github.com/MrY0957/AquaOS && cd AquaOS && bash AquaOS.sh
```

#### 🪟 Windows (CMD / PowerShell)
```cmd
git clone https://github.com/MrY0957/AquaOS && cd AquaOS && AquaOS.bat
```
🐧 Note (Linux-Native Project):** AquaOS is specifically built for **Linux / Unix** environments, as its system monitoring module executes native Linux commands (`free`, `df`, `ps`, `uname`).

> **💡 Tip (Linux):** Once cloned, open the `AquaOS` folder, **right-click `AquaOS.sh` (or `main.py`) and select "Run as a Program" / "Run in Console"** to launch AquaOS directly without manually opening the terminal.

> **💡 Tip (Windows):** While AquaOS is designed for Linux, you can still run the simulated missions on Windows by double-clicking **`AquaOS.bat`** inside the `AquaOS` folder *(Note: Native Unix monitoring features require Linux or WSL)*.

###### Technologies Used: **`🐍 Python 3.x`** &nbsp; **`🐧 Linux / Unix`** &nbsp; **`⚙️ subprocess`** &nbsp; **`🕒 datetime`** &nbsp; **`📄 File I/O (mission.log)`** &nbsp; **`🌿 Git`** &nbsp; **`🐙 GitHub`**


###### Development Roadmap

##### ✅ Completed
- [x] Interactive CLI mission control menu
- [x] Modular architecture (`Manager/` & `System/`)
- [x] Priority-based task scheduling
- [x] Battery resource and recharge simulation
- [x] Sensor, Swarm, and Emergency handling modules
- [x] Timestamped mission logging (`mission.log`)
- [x] Real Linux system monitoring (`unix_monitor.py`)

##### Future Improvements
- [ ] Graphical dashboard (GUI) instead of text-only CLI
- [ ] Advanced scheduling algorithms (e.g., Round Robin, SJF)
- [ ] Live sensor charts and mission performance reports
- [ ] Simulated communication between multiple ROVs
- [ ] More detailed Linux hardware monitoring

🎓 Academic Purpose
**AquaOS** is developed as an educational **Operating Systems** project.

It demonstrates core OS concepts—such as **task scheduling**, **resource management**, **logging**, and **system command execution**—through a practical Python application on Linux.

---
---

<div align="center">
  
#### 👨‍💻 Author & Repository
## YA
**AquaOS — Adaptive Underwater Mission Operating Environment System**

An educational project exploring the connection between Python software systems and Linux operating system concepts.

<br>

[![GitHub](https://img.shields.io/badge/GitHub-MrY0957-181717?style=for-the-badge&logo=github)](https://github.com/MrY0957)
[![Repository](https://img.shields.io/badge/Repository-AquaOS-0077B6?style=for-the-badge&logo=github)](https://github.com/MrY0957/AquaOS)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-ali0903y-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/ali0903y)

<br>

**⭐ If you find this project interesting, consider giving it a star!**

<br>

*Explore Deep. Think Modular. Build Smarter.*

🌊 **AQUAOS** 🌊
</div>

<!-- Symbol of YA -->
