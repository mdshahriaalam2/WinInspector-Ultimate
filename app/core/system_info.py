"""System information collection utilities for WinInspector Ultimate."""

from __future__ import annotations

import platform
import socket
import subprocess
import sys
import uuid
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import psutil

from app.utils.errors import safe_call


@dataclass
class SystemSnapshot:
    """Structured system snapshot."""

    computer: dict[str, Any]
    cpu: dict[str, Any]
    memory: dict[str, Any]
    disk: dict[str, Any]
    network: dict[str, Any]
    battery: dict[str, Any]


class SystemInfoCollector:
    """Collect basic system diagnostics in a cross-platform-safe way."""

    def collect(self) -> dict[str, dict[str, Any]]:
        memory = safe_call(lambda: psutil.virtual_memory()) or SimpleNamespace(total=0, available=0, percent=0.0)
        disk_usage = safe_call(lambda: psutil.disk_usage("/"))
        battery = safe_call(lambda: psutil.sensors_battery())

        total_ram = getattr(memory, "total", 0) if memory else 0
        available_ram = getattr(memory, "available", 0) if memory else 0
        memory_percent = getattr(memory, "percent", 0.0) if memory else 0.0

        disk_total = getattr(disk_usage, "total", 0) if disk_usage else 0
        disk_used = getattr(disk_usage, "used", 0) if disk_usage else 0
        disk_percent = getattr(disk_usage, "percent", 0.0) if disk_usage else 0.0

        return {
            "computer": {
                "hostname": safe_call(lambda: socket.gethostname()) or "unknown",
                "username": safe_call(lambda: psutil.Process().username()) or "unknown",
                "architecture": safe_call(lambda: platform.machine()) or "unknown",
                "platform": safe_call(lambda: platform.platform()) or "unknown",
                "python_version": sys.version.split()[0],
                "machine_guid": str(uuid.getnode()),
            },
            "cpu": {
                "name": safe_call(lambda: platform.processor()) or safe_call(lambda: platform.system()) or "unknown",
                "cores": safe_call(lambda: psutil.cpu_count(logical=False)) or 1,
                "threads": safe_call(lambda: psutil.cpu_count(logical=True)) or 1,
                "usage": safe_call(lambda: psutil.cpu_percent(interval=None)) or 0.0,
            },
            "memory": {
                "total_gb": round(total_ram / (1024**3), 2) if total_ram else 0.0,
                "used_gb": round((total_ram - available_ram) / (1024**3), 2) if total_ram else 0.0,
                "percent": round(memory_percent, 2) if memory_percent else 0.0,
            },
            "disk": {
                "total_gb": round(disk_total / (1024**3), 2) if disk_total else 0.0,
                "used_gb": round(disk_used / (1024**3), 2) if disk_used else 0.0,
                "percent": round(disk_percent, 2) if disk_percent else 0.0,
            },
            "network": {
                "hostname": safe_call(lambda: socket.gethostname()) or "unknown",
                "ipv4": self._get_ipv4(),
                "public_ip": self._get_public_ip(),
            },
            "battery": {
                "present": battery is not None,
                "percent": getattr(battery, "percent", 0) if battery else 0,
                "plugged_in": bool(getattr(battery, "power_plugged", False)) if battery else False,
            },
        }

    def _get_ipv4(self) -> str:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.connect(("8.8.8.8", 80))
                return sock.getsockname()[0]
        except OSError:
            return "127.0.0.1"

    def _get_public_ip(self) -> str:
        try:
            result = subprocess.run(
                [sys.executable, "-c", "import urllib.request; print(urllib.request.urlopen('https://api.ipify.org', timeout=5).read().decode())"],
                capture_output=True,
                text=True,
                timeout=10,
                check=True,
            )
            return result.stdout.strip()
        except Exception:
            return "Unavailable"
