# Basic Antivirus Simulation (Signature Scanner)

## Overview

This project is a Python-based antivirus simulator that demonstrates how traditional signature-based antivirus software detects malicious files.

The scanner calculates the SHA-256 hash of files and compares them against a database of known malicious signatures. If a match is found, the file is flagged as infected and moved to a quarantine folder.

## Features

* SHA-256 file hashing
* Signature-based malware detection
* Automatic quarantine of infected files
* Scan report generation
* Command-line execution
* Summary statistics

## Technologies Used

* Python 3
* hashlib
* os
* shutil
* datetime

## Project Structure

antivirus_simulator/
├── scanner.py
├── hash_generator.py
├── signatures.txt
├── scan_report.txt
├── samples/
└── quarantine/

## How It Works

1. Read files from the samples folder.
2. Generate SHA-256 hashes.
3. Compare hashes against signatures.txt.
4. Detect malicious files.
5. Move infected files to quarantine.
6. Generate a scan report.

## Run

python3 scanner.py

## Example Output

Scanning: safe.txt
[+] Safe

Scanning: malware.txt
[!] Threat Detected
[+] File moved to quarantine

===== Scan Summary =====
Total Files    : 2
Safe Files     : 1
Infected Files : 1

## Learning Outcomes

* File hashing
* Malware signature matching
* Python file handling
* Cybersecurity fundamentals
* Incident containment using quarantine
