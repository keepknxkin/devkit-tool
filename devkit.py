import sys
import os
import datetime

def banner():
    print("\n=== DEVKIT TOOL ===\n")

def system_info():
    print("Python CLI DevKit running")

def scan():
    for f in os.listdir("."):
        print(f)

def create_project(name):
    os.makedirs(name, exist_ok=True)
    print(f"Project {name} created")

def main():
    banner()

    if len(sys.argv) < 2:
        print("Commands: info | scan | project <name>")
        return

    cmd = sys.argv[1]

    if cmd == "info":
        system_info()
    elif cmd == "scan":
        scan()
    elif cmd == "project":
        create_project(sys.argv[2])

if __name__ == "__main__":
    main()