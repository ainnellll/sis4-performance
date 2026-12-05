"""env_info.py - prints the test conditions to paste into the README."""
import os
import platform
from importlib.metadata import PackageNotFoundError, version

try:
    locust_version = version("locust")
except PackageNotFoundError:
    locust_version = "not installed"

print("OS:            ", platform.platform())
print("Processor:     ", platform.processor() or "unknown")
print("CPU cores:     ", os.cpu_count())
print("Python:        ", platform.python_version())
print("Locust:        ", locust_version)
print("Target + Locust run on the SAME machine (127.0.0.1)")
