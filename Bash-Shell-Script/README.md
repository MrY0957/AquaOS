<div align= "center">
    
# 🌊 AquaOS — Bash Shell Script Edition

### Adaptive Underwater Mission Operating Environment System (Mini Shell)

**Explore the Ocean. Manage Missions. Monitor the System — Natively on Linux.**

A lightweight, single-file Bash Shell Script implementation of **AquaOS** that demonstrates core Operating System concepts—process creation (`PID`), concurrency (`wait`), priority scheduling (`sort`), and resource limits—alongside real-time Unix host monitoring.

[![Shell](https://img.shields.io/badge/GNU-GNU)](https://gnu.org)
[![Platform](https://img.shields.io/badge/Platform-platform?style=flat&color=blue)](https://kernel.org)
[![Interface](https://img.shields.io/badge/INTERFACE-interface?style=flat&color=black)]()
[![Project](https://img.shields.io/badge/AquaOS-project?style=flat&color=orange)]()

[![GitHub Repo](https://img.shields.io/badge/GitHub-MrY0957%2FAquaOS-181717?style=flat&logo=github)](https://github.com/MrY0957/AquaOS)
[![Last Commit](https://img.shields.io/github/last-commit/MrY0957/AquaOS?style=flat&color=blue)](https://github.com/MrY0957/AquaOS/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/MrY0957/AquaOS?style=flat&color=success)](https://github.com/MrY0957/AquaOS/Bash-Shell-Script)
[![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey?style=flat)]()


---
</div>

## 📊 Project Presentation
> ### 🎨 [▶️ Launch Full-Screen Live Slideshow (Canva)]([https://www.canva.com/design/DAHcyXmlXhk/XUsgS6W7HTdX7hlQ18Ce5A/view](https://www.canva.com/design/DAHcyXmlXhk/XUsgS6W7HTdX7hlQ18Ce5A/view))
> *Opens directly in clean and fast full-screen slideshow mode without the Canva editor.*


## 01. Abstraction

**AquaOS (Bash Edition)** eliminates high-level language runtimes and wrapper modules by interacting directly with the Linux/Unix shell kernel. Packaged cleanly inside a single executable script (`run.sh`), it combines simulated underwater ROV (Remotely Operated Vehicle) missions with live host system diagnostics.

**Core OS Concepts Demonstrated:**
* **Process Management:** Spawns background child processes (`&`) and tracks real Linux `PID`s (`$$`, `$!`).
* **Concurrency & Synchronization:** Executes parallel ROV tasks simultaneously and synchronizes completion using `wait`.
* **Priority Task Scheduling:** Orders queued missions (`1 = Highest`) via native Unix `sort -n` pipelines.
* **Resource & Deadlock Prevention:** Enforces battery limits (`< 20%` lockout) to prevent resource exhaustion.
* **Persistent File I/O:** Records timestamped execution logs and PIDs in `mission.log`.
* **Real-Time Unix Monitoring:** Inspects host RAM, disk, and uptime directly via native commands.

---

## 02. Project Structure

```text
Bash-Shell-Script/
├── run.sh          # Main interactive CLI kernel, dashboard & mission functions
├── mission.log     # Runtime persistent log file (auto-generated)
└── README.md       # Documentation
```

---

## 03. Core Modules & OS Mapping

| Function in `run.sh` | OS Concept | Mechanism / Commands Used |
| :--- | :--- | :--- |
| `show_dashboard()` | System Telemetry & PCB View | Displays live host RAM (`free`), Disk (`df`), Battery, and module `PID` (`$$`) |
| `aquamine_mission()` | Process Creation | Launches background ROV process (`&`), captures real child `PID` (`$!`) |
| `hydroswarm_mission()` | Concurrency & Sync | Spawns 3 parallel ROV subshells (`ROV-1`, `ROV-2`, `ROV-3`) + `wait` |
| `priority_scheduler()` | Priority Scheduling | Sorts tasks (`Emergency_Repair` before `Painting_Hull`) via `sort -n` |
| `check_battery_and_log()` | Resource Allocation & I/O | Deducts `20%` battery per mission, blocks if `< 20%`, logs via `date` |
| `unix_monitor()` | Host Kernel Inspection | Executes `uptime`, `free -h`, `df -h /`, and `tail -n 5 mission.log` |

---

## 04. System Workflow

```mermaid
flowchart TD
    A["Start ./run.sh"] --> B["Dashboard & PID Verification"]
    B --> C{"Select CLI Option [1-6]"}
    C -->|"1. AquaMine"| D["Spawn Background ROV (&) -> Track PID (\$!)"]
    C -->|"2. HydroSwarm"| E["Run 3 Parallel ROVs -> Sync via wait"]
    C -->|"3. Scheduler"| F["Sort Tasks by Priority (sort -n)"]
    C -->|"4. Unix Monitor"| G["Inspect Host (free, df, uptime, tail)"]
    D & E --> H["Deduct 20% Battery & Check < 20% Alert"]
    F & H --> I["Append Timestamped Log to mission.log"]
    G & I --> B
```

---

## 05. Quick Start

### Requirements
* Linux / Unix environment (or WSL)
* GNU Bash (`bash`)
* Standard Unix coreutils (`free`, `df`, `uptime`, `sort`, `awk`, `tail`)

### Clone & Run
```bash
git clone https://github.com/MrY0957/AquaOS
cd AquaOS/Bash-Shell-Script
chmod u+x run.sh
./run.sh
```
> **💡 Tip:** Once inside the `Bash-Shell-Script` folder, you can also **right-click `run.sh` and select "Run as a Program" / "Run in Console"** to launch the AquaOS Mini Shell directly without manually opening the terminal.
---

## 06. Technologies & Tools Used
![GNU Bash](https://img.shields.io/badge/GNU-GNU?style=flat)
![Linux](https://img.shields.io/badge/Arch%2fLinux-linux?style=flat&color=orange)
![Terminal](https://img.shields.io/badge/Terminal-terminal?style=flat&color=black)
![Git](https://img.shields.io/badge/GIT-git?style=flat&color=black)
![GitHub](https://img.shields.io/badge/GitHub-github?style=flat&color=white)

---
## 👨‍💻 Author
<div align='center' >
  
**YA**
<br> *Operating Systems Project*  

<br>

[![GitHub](https://img.shields.io/badge/GitHub-MrY0957-181717?style=for-the-badge&logo=github)](https://github.com/MrY0957)
[![Repository](https://img.shields.io/badge/Repository-AquaOS-0077B6?style=for-the-badge&logo=github)](https://github.com/MrY0957/AquaOS)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-ali0903y-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/ali0903y)
<br>

*Explore Deep. Think Modular. Build Smarter.* 🌊

</div>
