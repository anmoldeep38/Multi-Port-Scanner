#!/usr/bin/env python3
"""Port scanner with banner grabbing."""
import socket, argparse, concurrent.futures, datetime
from typing import Optional

def grab_banner(host: str, port: int, timeout: float=2) -> Optional[str]:
    """Attempt to grab service banner from open port."""
    try:
        with socket.socket() as s:
            s.settimeout(timeout)
            s.connect((host, port))
            s.send(b"\r\n")
            banner = s.recv(1024).decode("utf-8", "ignore").strip()
            return banner[:80] if banner else "open (no banner)"
    except Exception:
        return None

def scan_port(host: str, port: int) -> dict:
    """Scan a single port and return result dict."""
    banner = grab_banner(host, port)
    return {
        "port": port,
        "state": "open" if banner is not None else "closed",
        "banner": banner or ""
    }

def main():
    parser = argparse.ArgumentParser(description="Port scanner")
    parser.add_argument("host", help="Target hostname or IP")
    parser.add_argument("--ports", default="1-1024",
                        help="Port range, e.g. 1-1024 or 22,80,443")
    parser.add_argument("--threads", type=int, default=100)
    args = parser.parse_args()

    # Parse port range
    if "-" in args.ports:
        start, end = map(int, args.ports.split("-"))
        ports = range(start, end + 1)
    else:
        ports = [int(p) for p in args.ports.split(",")]

    print(f"\n[*] Scanning {args.host} ({len(list(ports))} ports)")
    print(f"[*] Started: {datetime.datetime.now()}")
    print("-" * 55)

    # Threaded scanning for speed
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as ex:
        futures = {ex.submit(scan_port, args.host, p): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result["state"] == "open":
                print(f" [+] {result['port']: >5}/tcp OPEN {result['banner']}")

    print("-" * 55)
    print(f"[*] Done: {datetime.datetime.now()}")

if __name__ == "__main__":
    main()