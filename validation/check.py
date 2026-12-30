"""Compare the design matrix with a small offline model of new TCP flows."""
import csv
from pathlib import Path


def decide(source, destination, port):
    if (source, destination, port) == ("IT_CLIENT", "OT_SIM", 5020):
        return "ALLOW"
    return "DENY"


def main():
    with Path(__file__).with_name("flows.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if sorted(row["id"] for row in rows) != ["F01", "F02", "F03", "F04", "F05"]:
        raise SystemExit("Missing, duplicate or unexpected scenario ID")
    failures = 0
    for row in rows:
        result = decide(row["source"], row["destination"], int(row["tcp_port"]))
        match = result == row["expected"]
        failures += int(not match)
        print(row["id"], "OK" if match else "MISMATCH", result, "live:", row["live_result"])
    if failures:
        raise SystemExit(f"{failures} policy mismatches")


if __name__ == "__main__":
    main()
