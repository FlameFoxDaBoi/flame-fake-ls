# 🦊 FlameFox's Linux Subsystem Boot (v0.0.1)

![Python](https://shields.io)
![Dependencies](https://shields.io)
![Platform](https://shields.io)
![License](https://shields.io)

A simulated **Kali Linux 2026 & Windows Subsystem for Linux (WSL)** boot sequence and interactive bash terminal written in pure Python, featuring ANSI color styling, multi-stage password authentication, a background security watchdog thread, and animated progress bars.

---

## 🎥 Live Demo

> **Tip:** Record your terminal running the boot sequence using [ScreenToGif](https://screentogif.com) or [VHS](https://github.com), save it to `assets/demo.gif`, and it will appear right here!

![Terminal Demo](assets/demo.gif)

---

## ⚙️ How It Works

```mermaid
flowchart TD
    A[Start Script] --> B[Spawn Background Watchdog Thread]
    B --> C{Allow Device Changes? Y/N}
    C -- N / Invalid --> D[Watchdog Revokes Access & Exits]
    C -- Y --> E{Publisher Auth Check}
    E -- Wrong > 10x --> D
    E -- Valid --> F[Boot Loading Bar]
    F --> G{Bash Account Login}
    G -- Valid --> H[Interactive Kali Bash Prompt]
```

---

## 🚀 Quick Start

Because this project uses **only Python's built-in standard library** (`time`, `random`, `threading`, `os`, `getpass`), no `pip install` steps are required.

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd flame-ls-kali
   ```

2. **Run the subsystem:**
   ```bash
   python main.py
   ```

---

## 💻 Supported Terminal Commands

| Command | Description |
| :--- | :--- |
| `sudo apt update latest` | Simulates fetching `kali-rolling` and GitHub release packages with a progress bar. |
| `sudo apt install nmap` | Simulates installing Nmap (triggers `ERR-2` if already installed). |
| `ping <target>` | Pings a specified host or IP address. |
| `help` | *(In development)* Displays available terminal commands. |

---

## 🗺️ Roadmap
- [x] Background `security_watchdog` daemon thread
- [x] Two-step UAC & Bash password authentication
- [x] Simulated `apt` package manager with progress bars
- [ ] Complete `ping` response simulation & `help` menu
- [ ] Add simulated `nmap` scan output
- [ ] Add other commands in update
- [ ] fix help (currently unavailable
