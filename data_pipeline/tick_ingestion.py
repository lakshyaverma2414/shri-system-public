"""Public-safe tick ingestion utilities for the SHRI architecture demo.

This module intentionally simulates tick reception using a CSV replay flow.
It does not open broker sockets, subscribe to live exchange feeds, or depend
on private authentication infrastructure.
"""

from __future__ import annotations

import csv
import time
from pathlib import Path
from typing import Dict, Iterator, List


NUMERIC_FIELDS = {
    "spot_ltp",
    "option_ltp",
    "implied_volatility",
    "bid_qty",
    "ask_qty",
}


def _coerce_value(field_name: str, raw_value: str):
    """Convert known numeric CSV fields while leaving text fields untouched."""

    value = (raw_value or "").strip()
    if field_name in NUMERIC_FIELDS:
        try:
            return float(value)
        except ValueError:
            return 0.0
    return value


def load_sample_ticks(csv_path: str | Path) -> List[Dict[str, object]]:
    """Load fake tick rows from a CSV file for deterministic replay."""

    path = Path(csv_path)
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return [
            {field: _coerce_value(field, value) for field, value in row.items()}
            for row in reader
        ]


class TickIngestionService:
    """Replay tick data to simulate the behavior of a live tick receiver.

    The private SHRI environment ingests tick-level BankNifty option data from
    live infrastructure. This public version replays static rows to demonstrate
    the interface and data-flow responsibilities without exposing production
    connectivity or market-data handling internals.
    """

    def __init__(self, csv_path: str | Path, sleep_seconds: float = 0.0) -> None:
        self.csv_path = Path(csv_path)
        self.sleep_seconds = max(0.0, float(sleep_seconds))

    def stream_ticks(self) -> Iterator[Dict[str, object]]:
        """Yield fake tick records one row at a time."""

        for tick in load_sample_ticks(self.csv_path):
            yield tick
            if self.sleep_seconds:
                time.sleep(self.sleep_seconds)


if __name__ == "__main__":
    demo_path = Path(__file__).resolve().parents[1] / "examples" / "sample_tick_data.csv"
    service = TickIngestionService(demo_path)
    for item in service.stream_ticks():
        print(item)
