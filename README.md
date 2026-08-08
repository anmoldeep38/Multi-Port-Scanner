\# Multi-Port Scanner with Banner Grabbing



\## Overview

A fast, multi-threaded port scanner and service identifier written in Python. This tool scans a specified range of ports on a target host, identifies open ports, and performs banner grabbing to extract service version information. 



\## Features

\* \*\*Multi-threaded Execution:\*\* Utilizes Python's `concurrent.futures` for high-speed, concurrent port scanning.

\* \*\*Banner Grabbing:\*\* Connects to open ports and captures the raw service banner, aiding in vulnerability assessment and reconnaissance.

\* \*\*Customizable Scans:\*\* Supports single target IP/hostnames, customizable port ranges, and adjustable thread counts via command-line arguments.



\## Prerequisites

\* Python 3.x

\* No external dependencies required (uses built-in standard libraries).



\## Usage

Run the script from the terminal, providing the target host. You can optionally specify the port range and the number of threads.



\*\*Basic Scan (Default ports 1-1024, 100 threads):\*\*

`python3 scanner.py scanme.nmap.org`



\*\*Custom Scan (Specific port range and thread count):\*\*

`python3 scanner.py scanme.nmap.org --ports 1-10000 --threads 200`



\## Output Example

```text

\[\*] Scanning scanme.nmap.org (1024 ports)

\[\*] Started: 2026-08-08 22:05:59

\-------------------------------------------------------

&#x20;\[+]    22/tcp OPEN SSH-2.0-OpenSSH\_6.6.1p1 Ubuntu-2ubuntu2.13

\-------------------------------------------------------

\[\*] Done: 2026-08-08 22:06:12

