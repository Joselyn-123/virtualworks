#!/usr/bin/env python3
"""
Port Status Checker (task2)

Checks whether a TCP port on a given host is open or closed by attempting
a full TCP connection (the "connect scan" method).

Usage:
    python port_checker.py                      # interactive prompts
    python port_checker.py 80                   # checks port 80 on localhost
    python port_checker.py 443 -H example.com   # checks port 443 on example.com
    python port_checker.py 22 -H 192.168.1.10 -t 3

Only test systems you own or have permission to test.
"""

import argparse
import socket
import sys


def check_port(host: str, port: int, timeout: float = 2.0) -> str:
    """Return 'open', 'closed', or 'filtered' for a TCP port on host."""
    try:
        # create_connection resolves the hostname and tries to connect
        with socket.create_connection((host, port), timeout=timeout):
            return "open"
    except ConnectionRefusedError:
        # Host replied with RST: nothing is listening on that port
        return "closed"
    except socket.timeout:
        # No reply at all: usually a firewall silently dropping packets
        return "filtered"
    except socket.gaierror:
        raise ValueError(f"Could not resolve host '{host}'")
    except OSError as e:
        # Network unreachable, no route to host, etc.
        return f"unreachable ({e.strerror or e})"


def service_name(port: int) -> str:
    """Look up the common service name for a port, if known."""
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown service"


def valid_port(value: str) -> int:
    """Argparse/validation helper: ensure port is an integer in 1-65535."""
    try:
        port = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a valid number")
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("port must be between 1 and 65535")
    return port


def main() -> None:
    parser = argparse.ArgumentParser(description="Check if a TCP port is open or closed.")
    parser.add_argument("port", nargs="?", type=valid_port, help="port number (1-65535)")
    parser.add_argument("-H", "--host", default=None, help="target host (default: localhost)")
    parser.add_argument("-t", "--timeout", type=float, default=2.0, help="timeout in seconds (default: 2)")
    args = parser.parse_args()

    # Fall back to interactive input when arguments are not supplied
    host = args.host
    port = args.port
    if port is None:
        host = input("Enter host [localhost]: ").strip() or "localhost"
        while port is None:
            try:
                port = valid_port(input("Enter port number (1-65535): ").strip())
            except argparse.ArgumentTypeError as e:
                print(f"Invalid input: {e}")
    host = host or "localhost"

    try:
        status = check_port(host, port, args.timeout)
    except ValueError as e:
        sys.exit(f"Error: {e}")

    print(f"\nHost    : {host}")
    print(f"Port    : {port} ({service_name(port)})")
    print(f"Status  : {status.upper()}")

    if status == "filtered":
        print("Note    : No response before timeout, a firewall may be blocking it.")


if __name__ == "__main__":
    main()