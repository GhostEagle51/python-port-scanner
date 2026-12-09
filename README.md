# Python Port Scanner

A lightweight TCP port scanner built with Python to explore network security, socket programming, and port scanning techniques.

## Project Status

Currently under active development.

## Features

- TCP port scanning
- Custom port range selection
- IPv4 address validation
- Port range validation
- Connection error handling
- Open, closed, timeout, and unknown status reporting
- Service name lookup for open ports
- Configurable connection timeout in the source code
- No external dependencies
- Detailed scan summary with port statistics
- Modular and reusable function-based architecture
- TXT report export with detailed scan results
- Scan statistics included in exported reports

## Technologies

- Python 3
- Socket
- Ipaddress
- Errno
- TCP/IP

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/GhostEagle51/python-port-scanner.git
cd python-port-scanner
```

Run the scanner:

```bash
python port_scanner.py
```

Enter the target IPv4 address and the port range.

## Example Output

```text
Enter the target IP address: 127.0.0.1
Enter the Start port number to scan: 7999
Enter the End port number to scan: 8002

Port 7999 is closed
Port 8000 is open - Service: Unknown
Port 8001 is closed
Port 8002 is closed
```

## Learning Objectives

- Understanding TCP connections and network communication
- Developing practical Python programming skills
- Understanding port scanning and network enumeration
- Implementing input validation and exception handling
- Learning Git and version control

## Limitations

Service names are retrieved from the operating system's service database. They do not necessarily identify the actual services running on the target ports.

The current implementation supports IPv4 and scans ports sequentially.

## Roadmap

- [x] Basic TCP port scanning
- [x] Custom port range
- [x] IPv4 validation
- [x] Error handling
- [x] Port status detection
- [x] Service name lookup
- [x] Scan duration measurement
- [x] Scan summary
- [x] Function-based code structure
- [x] Multithreaded scanning
- [x] TXT report export
- [ ] File error handling
- [ ] JSON report export
- [ ] Banner grabbing
- [ ] Automated testing

## Disclaimer

This project is intended for educational purposes and authorized security testing only. Scan only systems you own or have explicit permission to test.
