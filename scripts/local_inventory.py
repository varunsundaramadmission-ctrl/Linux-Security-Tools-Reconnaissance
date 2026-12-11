#!/usr/bin/env python3
"""
Local-only learning script.
Displays basic information about the computer on which it is run.
It does not scan networks, contact remote hosts, or collect traffic.
Run only on your own computer or a system you are authorized to administer.
"""
import os
import platform
import shutil
from datetime import datetime

def main():
    print("LOCAL SYSTEM INVENTORY — LEARNING EXERCISE")
    print("Timestamp:", datetime.now().isoformat(timespec="seconds"))
    print("Operating system:", platform.system())
    print("OS release:", platform.release())
    print("Machine architecture:", platform.machine())
    print("Python version:", platform.python_version())
    print("Current working directory:", os.getcwd())

    total, used, free = shutil.disk_usage(os.path.expanduser("~"))
    gib = 1024 ** 3
    print(f"Home filesystem total: {total / gib:.2f} GiB")
    print(f"Home filesystem used:  {used / gib:.2f} GiB")
    print(f"Home filesystem free:  {free / gib:.2f} GiB")
    print("\nThis script reports local system details only.")
    print("Review the output before sharing; it may contain private information.")

if __name__ == "__main__":
    main()
