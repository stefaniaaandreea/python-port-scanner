# Python Port Scanner

A multithreaded TCP port scanner written in Python.

## Features

- Fast scanning using threading
- Detects open TCP ports
- Attempts service identification
- Optional banner grabbing

## Technologies

- Python
- Socket programming
- ThreadPoolExecutor

## How to run

python scanner.py

Enter the target IP address when prompted.

Example:

Enter target IP: 127.0.0.1

## Example Output

Port 135: OPEN | Service: Unknown
Port 445: OPEN | Service: Unknown

Open ports found: [135, 445]