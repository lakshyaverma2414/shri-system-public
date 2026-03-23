# SHRI - Quantitative Trading System (Public Version)

`shri-system-public` is a public-safe architecture showcase for SHRI, a quantitative trading platform built around BankNifty options, tick-level market data, and simulation-guided evaluation for short-horizon volatility expansion research.

This repository is intentionally designed for GitHub presentation. It demonstrates system structure, clean interfaces, and real-time pipeline thinking while withholding the proprietary model internals and decision policy that drive the private production system.

## What This Repository Demonstrates

- BankNifty options as the primary instrument domain
- Tick-level data replay and normalization
- A real-time style streaming pipeline with Redis/Kafka-style component boundaries
- Feature-processing handoff into a stochastic simulation interface
- A neutral signal evaluation layer that stays non-tradable in public
- Example configuration, example data, and example output for portfolio review

## Public Safety Boundary

The public version does not include:

- RQMC implementation details
- GPU kernels or CUDA code
- stochastic-volatility internals
- calibration parameters or tuning workflows
- proprietary decision policy
- live broker connectivity, credentials, or execution code

## Architecture Snapshot

```text
Market Data (BankNifty tick-level options)
    |
    v
Streaming Layer (Redis/Kafka style)
    |
    v
Feature Processing
    |
    v
Stochastic Simulation Engine
    |
    v
Signal Evaluation Layer
    |
    v
Execution Decision (abstracted)
```

The local demo keeps the same architectural shape using safe stand-ins:

- `data_pipeline/tick_ingestion.py` replays fake tick data
- `data_pipeline/redis_stream.py` simulates stream transport in memory
- `simulation/stochastic_engine.py` defines the public-safe simulation boundary
- `execution/signal_engine.py` produces a neutral evaluation-only result

## Repository Layout

```text
shri-system-public/
  .gitignore
  README.md
  architecture/system_design.md
  config/config_example.json
  data_pipeline/tick_ingestion.py
  data_pipeline/redis_stream.py
  examples/sample_output.json
  examples/sample_tick_data.csv
  execution/signal_engine.py
  notes/design_explanation.md
  simulation/stochastic_engine.py
```

## Quick Start

Run the demo from the repository root:

```bash
cd shri-system-public
python -B execution/signal_engine.py
```

The demo replays fake BankNifty option ticks, pushes them through the mock streaming layer, calls the placeholder stochastic engine, and prints a neutral `EVALUATION_ONLY` output.

## Notes

- The repository is intentionally non-tradable.
- All data in `examples/` is fake and illustrative.
- The goal is to present a credible quantitative systems architecture without exposing proprietary alpha logic.
