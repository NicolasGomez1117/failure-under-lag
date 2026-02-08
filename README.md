# Failure Under Lag

This repository studies how **observability lag and delayed state** produce
system-level failure modes that cannot be safely resolved by inference.

The core claim is simple:

> When state freshness is unknown, admissibility must fail closed.

## What this repo contains

- **Simulator** — deterministic incident simulation under delayed signals
- **Monitors** — invariants that detect unsafe execution under lag
- **Analysis** — expected vs actual failure-shape comparisons
- **Cases** — concrete incidents demonstrating lag-induced failure

## What this repo does NOT do

- No prediction
- No optimization
- No correctness guarantees
- No automated recovery

This is a **failure-bounding** repo, not a remediation system.

## Why this matters

Distributed systems fail not because logic is wrong,
but because decisions are made under **epistemically stale state**.

Lag is a first-class failure surface.
