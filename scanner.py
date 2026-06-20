import os
import hashlib
import shutil
from datetime import datetime

SCAN_FOLDER = "samples"
QUARANTINE_FOLDER = "quarantine"
SIGNATURE_FILE = "signatures.txt"
REPORT_FILE = "scan_report.txt"


def calculate_hash(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def load_signatures():
    try:
        with open(SIGNATURE_FILE, "r") as f:
            return set(line.strip() for line in f if line.strip())
    except FileNotFoundError:
        print(f"[ERROR] {SIGNATURE_FILE} not found.")
        return set()


def scan():
    signatures = load_signatures()

    os.makedirs(QUARANTINE_FOLDER, exist_ok=True)

    safe_count = 0
    infected_count = 0
    scanned_count = 0

    report_lines = []
    report_lines.append("===== Antivirus Scan Report =====")
    report_lines.append(f"Scan Date: {datetime.now()}")
    report_lines.append("")

    for filename in os.listdir(SCAN_FOLDER):

        filepath = os.path.join(SCAN_FOLDER, filename)

        if os.path.isfile(filepath):

            scanned_count += 1

            print(f"\nScanning: {filename}")

            file_hash = calculate_hash(filepath)

            if file_hash in signatures:

                status = "INFECTED"

                print("[!] Threat Detected")

                destination = os.path.join(
                    QUARANTINE_FOLDER,
                    filename
                )

                shutil.move(filepath, destination)

                print("[+] File moved to quarantine")

                infected_count += 1

            else:

                status = "SAFE"

                print("[+] Safe")

                safe_count += 1

            report_lines.append(
                f"{filename} | {file_hash} | {status}"
            )

    report_lines.append("")
    report_lines.append("===== Summary =====")
    report_lines.append(f"Total Files    : {scanned_count}")
    report_lines.append(f"Safe Files     : {safe_count}")
    report_lines.append(f"Infected Files : {infected_count}")

    with open(REPORT_FILE, "w") as report:
        report.write("\n".join(report_lines))

    print("\n===== Scan Summary =====")
    print(f"Total Files    : {scanned_count}")
    print(f"Safe Files     : {safe_count}")
    print(f"Infected Files : {infected_count}")
    print(f"\n[+] Report saved as {REPORT_FILE}")


if __name__ == "__main__":
    scan()
