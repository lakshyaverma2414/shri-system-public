"""Demonstration-only signal layer for the public SHRI repository."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Dict


REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from data_pipeline.redis_stream import MockRedisStream
from data_pipeline.tick_ingestion import TickIngestionService
from simulation.stochastic_engine import StochasticEngine


class SignalEngine:
    """Call the placeholder simulation engine and emit a neutral result.

    The real SHRI execution layer applies proprietary policy on top of
    simulation output and live market context. This public version deliberately
    avoids tradable behavior and returns only neutral, non-executable output.
    """

    def __init__(self, stochastic_engine: StochasticEngine | None = None) -> None:
        self.stochastic_engine = stochastic_engine or StochasticEngine()

    def evaluate_market(
        self,
        market_state: Dict[str, object],
        model_params: Dict[str, object] | None = None,
    ) -> Dict[str, object]:
        """Produce a neutral signal payload from the public-safe engine."""

        model_params = dict(model_params or {})
        simulation_output = self.stochastic_engine.run_simulation(market_state, model_params)

        decision = str(model_params.get("neutral_action", "EVALUATION_ONLY")).upper()
        if decision not in {"EVALUATION_ONLY", "HOLD"}:
            decision = "EVALUATION_ONLY"

        return {
            "timestamp": market_state.get("timestamp", "unknown"),
            "instrument": market_state.get("instrument", "BANKNIFTY_OPTION"),
            "decision": decision,
            "decision_mode": "public_placeholder",
            "logic_status": "intentionally_withheld",
            "simulation": simulation_output,
            "rationale": (
                "Placeholder evaluation only. The production SHRI decision "
                "policy and execution logic are intentionally withheld."
            ),
        }


def _load_example_config(repo_root: Path) -> Dict[str, object]:
    """Load the example configuration used by the demo entrypoint."""

    config_path = repo_root / "config" / "config_example.json"
    with config_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def run_demo() -> Dict[str, object]:
    """Replay fake ticks through the public pipeline and return one result."""

    config = _load_example_config(REPO_ROOT)
    stream_config = dict(config.get("stream", {}))
    execution_config = dict(config.get("execution", {}))
    topic = str(stream_config.get("topic", "sample-ticks"))

    stream = MockRedisStream()
    ingestion = TickIngestionService(REPO_ROOT / "examples" / "sample_tick_data.csv")

    for tick in ingestion.stream_ticks():
        stream.publish(topic, tick)

    latest_market_state = stream.latest(topic) or {}
    engine = SignalEngine()
    return engine.evaluate_market(latest_market_state, execution_config)


if __name__ == "__main__":
    print(json.dumps(run_demo(), indent=2))
