# Design Explanation

## Why This Public Version Exists

The SHRI platform is designed as a research-grade quantitative trading system. Its value comes from the interaction between real-time market-state construction, stochastic simulation, and a private decision layer.

This public repository is meant to show the engineering architecture without disclosing the alpha-bearing internals.

## What The Private System Uses

At a high level, the private SHRI environment uses:

- BankNifty options and related underlying market data
- tick-level data handling with a real-time pipeline mindset
- staged processing from market data to evaluation output
- stochastic simulation techniques
- randomized quasi-Monte Carlo style numerical methods
- volatility-aware modeling for short-horizon option behavior

## What Is Hidden On Purpose

The following are intentionally removed from the public version:

- simulation internals and path-generation logic
- model calibration details
- proprietary state variables and decision policy
- production trading and execution rules
- live infrastructure hooks and credentials

## What Remains Valuable Publicly

Even without the internal alpha logic, the system still demonstrates:

- clean modular boundaries
- realistic pipeline decomposition
- BankNifty and tick-level market structure awareness
- separation between ingestion, transport, simulation, and execution
- public-facing documentation of a professional quant system

## Public Safety Principle

The public modules preserve interfaces and system shape, but every model-driven output is explicitly a placeholder. That keeps the repository useful as an engineering artifact while protecting the proprietary parts of SHRI.
