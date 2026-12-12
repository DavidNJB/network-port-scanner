# Network Port Scanner

A simple command-line TCP port scanner written in Python. Give it a hostname or IP address and it checks which ports are open on that target.

> **Legal notice:** Only scan systems you own or have explicit permission to test. Scanning networks without authorization may be illegal. This project is for learning and educational purposes.

## Features

- Accepts a target as a command-line argument, or prompts for one if none is given
- Resolves hostnames to IP addresses (e.g. `localhost` or `example.com`)
- Scans TCP ports 1 to 65534 and prints each open port as it is found
- Shows the scan start time
- Handles unresolvable hostnames, unreachable hosts, and `Ctrl+C` cleanly
- ASCII-art banner using `pyfiglet`

## Requirements

- Python 3.6 or newer
- [pyfiglet](https://pypi.org/project/pyfiglet/)

## Installation

```bash
git clone https://github.com/DavidNJB/network-port-scanner.git
cd network-port-scanner
pip install pyfiglet
```

## Usage

Pass the target as an argument:

```bash
python main.py 127.0.0.1
```

Or run it without an argument and enter the target when prompted:

```bash
python main.py
Enter target hostname or IP: localhost
```

### Example output

```
Resolved target: 127.0.0.1
--------------------------------------------------
Scanning Target: 127.0.0.1
Scanning started at: 2026-12-12 17:45:02.123456
--------------------------------------------------
Port 135 is open
Port 445 is open
```

Press `Ctrl+C` at any time to stop the scan.

## How it works

1. The target hostname is resolved to an IPv4 address with `socket.gethostbyname()`.
2. For each port, the script opens a TCP socket and calls `connect_ex()`.
3. A return value of `0` means the connection succeeded, so the port is reported as open.
4. Each connection attempt times out after 1 second.

## Limitations

- Ports are scanned one at a time, so a full scan of a host that drops packets can take a very long time. Test against `localhost` or a device on your own network first.
- Only TCP and IPv4 are supported.

## Ideas for improvement

- Multithreading to scan many ports at once
- A custom port range option (e.g. `--ports 1-1024`)
- Service name detection and banner grabbing
- Saving results to a file

## Technologies

- Python 3
- `socket`, `sys`, `datetime` (standard library)
- `pyfiglet`

## Author

[DavidNJB](https://github.com/DavidNJB)
