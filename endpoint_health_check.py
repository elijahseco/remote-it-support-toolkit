#!/usr/bin/env python3
"""
Endpoint Health Check Utility
Collects baseline system, network, DNS, and M365/Entra endpoint reachability data
for remote Tier-1/2 troubleshooting and ticket documentation.
"""

from datetime import datetime, timezone
import platform
import socket
import subprocess


TARGETS = [
    ("Microsoft Login (Entra ID)", "login.microsoftonline.com", 443),
    ("Microsoft 365 Portal", "portal.office.com", 443),
    ("Microsoft Teams", "teams.microsoft.com", 443),
    ("Public DNS (Cloudflare)", "1.1.1.1", 443),
]


def check_dns(hostname: str) -> str:
    try:
        ip = socket.gethostbyname(hostname)
        return f"OK ({ip})"
    except socket.gaierror:
        return "FAILED (DNS resolution error)"


def check_tcp(host: str, port: int, timeout: float = 3.0) -> str:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return "REACHABLE"
    except OSError as exc:
        return f"UNREACHABLE ({exc.__class__.__name__})"


def ping_gateway() -> str:
    param = "-n" if platform.system().lower() == "windows" else "-c"
    try:
        result = subprocess.run(
            ["ping", param, "2", "8.8.8.8"],
            capture_output=True,
            text=True,
            timeout=6,
        )
        return "PASS" if result.returncode == 0 else "FAIL"
    except Exception as exc:
        return f"ERROR ({exc.__class__.__name__})"


def main() -> None:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    hostname = socket.gethostname()
    os_info = f"{platform.system()} {platform.release()} ({platform.machine()})"

    print("=" * 60)
    print("REMOTE ENDPOINT DIAGNOSTIC SUMMARY")
    print("=" * 60)
    print(f"Timestamp : {timestamp}")
    print(f"Hostname  : {hostname}")
    print(f"OS        : {os_info}")
    print(f"ICMP Ping : {ping_gateway()} (8.8.8.8)")
    print("-" * 60)
    print("DNS & HTTPS (443) Endpoint Checks:")

    for label, host, port in TARGETS:
        dns_status = check_dns(host)
        tcp_status = check_tcp(host, port)
        print(f"  - {label:<28} | DNS: {dns_status:<22} | TCP: {tcp_status}")

    print("=" * 60)
    print("Paste this output into ticket work notes before escalating.")


if __name__ == "__main__":
    main()