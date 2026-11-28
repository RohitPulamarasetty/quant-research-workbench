"""Run the offline single-instrument price study."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from .analytics import summarize
from .data import parse_closes


def main() -> None:
    """Report the study as JSON, including the inputs and their provenance."""
    sample = Path(__file__).resolve().parents[1] / "datasets" / "samples"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prices", type=Path)
    parser.add_argument("--calendar", type=Path)
    parser.add_argument("--periods", type=int, default=252)
    args = parser.parse_args()
    if bool(args.prices) != bool(args.calendar):
        parser.error("Supply both --prices and --calendar for a local study")
    prices = args.prices or sample / "closes.csv"
    calendar = args.calendar or sample / "sessions.txt"
    try:
        price_bytes = prices.read_bytes()
        calendar_bytes = calendar.read_bytes()
        report = summarize(parse_closes(price_bytes, calendar_bytes), args.periods)
        report["source"] = "user-supplied CSV" if args.prices else "synthetic teaching fixture"
        for key, content in (("prices_sha256", price_bytes), ("calendar_sha256", calendar_bytes)):
            report[key] = hashlib.sha256(content).hexdigest()
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
