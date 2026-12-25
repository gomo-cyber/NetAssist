# NetAssist

## Project Overview

NetAssist is a Python-based network troubleshooting application developed to help users investigate common network connectivity problems.

The project began as a basic interactive troubleshooting tool and has progressively incorporated real network diagnostic capabilities.

NetAssist is being developed as a practical learning project to explore Python programming, Windows networking tools, subprocess execution, and basic network troubleshooting.

## Project Versions

### Version 1.0 – Interactive Troubleshooting

Version 1 introduced a menu-driven troubleshooting system that uses predefined decision-tree logic to help users investigate common network problems.

Features include:

- Interactive troubleshooting menu.
- No internet connection troubleshooting.
- Website loading troubleshooting.
- Slow internet troubleshooting.
- Basic user input validation.
- Application exit functionality.

### Version 2.0 – Network Diagnostics

Version 2 expands the application by introducing actual network diagnostic functionality through Python's `subprocess` module and built-in Windows networking commands.

Features include:

- **Network Configuration:** Executes `ipconfig` to retrieve the computer's network configuration.
- **Connectivity Testing:** Uses `ping` to test communication with an external IP address (8.8.8.8).
- **Packet Statistics:** Extracts the number of packets sent, received and lost.
- **Packet Loss Calculation:** Calculates packet loss as a percentage.
- **Latency Analysis:** Extracts minimum, maximum and average round-trip time (RTT).
- **Diagnostic Interpretation:** Provides basic interpretations of packet loss and latency measurements.
- **Overall Connectivity Assessment:** Combines available packet loss and RTT measurements to provide a basic connectivity assessment.
- **Error Handling:** Handles unavailable diagnostic results without terminating the application unexpectedly.

## Technologies Used

- **Python:** Primary programming language.
- **Subprocess Module:** Executes Windows networking commands from Python.
- **Windows Command Line Utilities:** Uses `ipconfig` and `ping`.
- **Visual Studio Code:** Development environment.
- **Git and GitHub:** Version control and project hosting.

## Project Structure

```text
NetAssist Python/
│
├── src/
│   ├── NetAssist Version 1.py
│   └── NetAssist Version 2.py
│
├── Documentation/
│   └── Technical-Documentation.md
│
├── Evidence/
│
└── README.md
```

## Requirements

- Windows operating system.
- Python 3 installed.
- Visual Studio Code or another Python-compatible editor.
- Access to a terminal or command prompt.
- Network connection for external connectivity testing.

## How to Run the Application

1. Open the NetAssist project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Navigate to the `src` directory:

```powershell
cd src
```

4. Run the desired version.

**Version 1:**

```powershell
python "NetAssist Version 1.py"
```

**Version 2:**

```powershell
python "NetAssist Version 2.py"
```

5. Follow the instructions displayed in the terminal.

## Testing

Version 2 has been tested on a Windows 11 computer under different connectivity conditions.

Testing includes:

- Retrieving network configuration.
- Successful external connectivity testing.
- Packet loss and RTT extraction.
- Handling disconnected network conditions.
- Handling unavailable diagnostic measurements.
- Menu navigation and application exit.

## Known Limitations

NetAssist is an introductory network troubleshooting application and has several limitations:

- External connectivity testing currently uses a single destination: 8.8.8.8.
- Ping results do not establish whether every internet service or website is accessible.
- RTT measurements are not equivalent to internet download or upload speeds.
- Diagnostic interpretation uses basic predefined thresholds.
- Command output parsing depends on the expected Windows output format.
- DNS resolution testing has not yet been implemented.
- The application does not automatically identify the exact cause of every network problem.

## Future Development

Potential improvements include:

- Local network and default gateway connectivity testing.
- DNS resolution diagnostics.
- More comprehensive network troubleshooting.
- Improved diagnostic interpretation and error handling.
- Additional automated network tests.

## Project Status

**Current Version:** Version 2.0

**Development Stage:** Functional prototype – documentation and version control pending.

NetAssist is an ongoing practical project focused on developing Python programming skills and understanding fundamental network troubleshooting and diagnostics.