"""Read one instrument against an explicit venue-session schedule."""
import csv
import io
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class Close:
    """Positive closing price at the end of a venue-local session."""
    session: date
    price: Decimal


class PriceProvider(Protocol):
    """Adapters must deliver a complete, strictly chronological series."""
    def history(self) -> tuple[Close, ...]: ...


@dataclass(frozen=True)
class CsvProvider:
    """Read session and close columns, requiring exact schedule agreement."""
    prices: Path
    calendar: Path

    def history(self) -> tuple[Close, ...]:
        """Reject gaps, reordering, duplicate sessions and invalid prices."""
        return parse_closes(self.prices.read_bytes(), self.calendar.read_bytes())


def parse_closes(prices: bytes, calendar: bytes) -> tuple[Close, ...]:
    """Validate immutable input snapshots used to fingerprint the report."""
    expected = tuple(date.fromisoformat(line) for line in
                     calendar.decode("utf-8").splitlines())
    if not expected or tuple(sorted(set(expected))) != expected:
        raise ValueError("Calendar must contain unique, increasing session dates")
    with io.StringIO(prices.decode("utf-8"), newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != ["session", "close"]:
            raise ValueError("Expected CSV header session,close")
        bars = []
        for session, raw in rows:
            try:
                price = Decimal(raw)
            except InvalidOperation as exc:
                raise ValueError("Invalid decimal price") from exc
            if not price.is_finite() or price <= 0:
                raise ValueError("Prices must be finite and positive")
            bars.append(Close(date.fromisoformat(session), price))
    if tuple(bar.session for bar in bars) != expected:
        raise ValueError("Price dates must match the complete calendar in order")
    return tuple(bars)
