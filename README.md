# Port Status Checker

A Python networking utility developed as part of the **VirtualWorks Cyber Security Internship** (`task2`). This script checks whether a specified TCP port on a target host is open or closed, demonstrating basic network socket communication and port scanning concepts.

## Features
- **Custom Host & Port Input:** Allows checking any IP address or domain name (defaults to `127.0.0.1` for local testing) across valid TCP ports (`1–65535`).
- **Input & Error Validation:** Handles invalid port ranges, non-numeric entries, unresolvable hostnames, and connection timeouts gracefully.
- **Zero External Dependencies:** Built using Python's standard `socket` module.

## Prerequisites
- Python 3.x

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/virtualworks-port-status-checker.git
   cd virtualworks-port-status-checker
