"""Check a TCP connection. Kept local through .git/info/exclude."""

import argparse
import socket


def main():
    parser = argparse.ArgumentParser(description="Check TCP connectivity to a host and port.")
    parser.add_argument("host", help="Hostname or IP address")
    parser.add_argument("port", type=int, help="TCP port (1–65535)")
    args = parser.parse_args()

    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")

    try:
        with socket.create_connection((args.host, args.port), timeout=3):
            print("Connection successful")
        return 0
    except ConnectionRefusedError:
        print("Connection refused")
    except socket.timeout:
        print("Connection timed out")
    except OSError as error:
        print(f"Connection error: {error}")

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
