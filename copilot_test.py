import os
import platform

def get_system_uptime():
    """
    Print the system uptime based on the operating system.
    """
    if platform.system() == 'Windows':
        # For Windows systems
        uptime_seconds = os.popen('systeminfo | find "System Boot Time"').read()
        print(f"System Uptime Info:\n{uptime_seconds}")
    else:
        # For Linux and macOS systems
        uptime_info = os.popen('uptime').read()
        print(f"System Uptime:\n{uptime_info}")

if __name__ == "__main__":
    get_system_uptime()
