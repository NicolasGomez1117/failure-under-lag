# Accrual Lag Reliability Monitor

## What this is
This is a sealed, operator-facing reliability artifact and presentation surface focused on one failure mode: diagnostics that appear "fresh" while the accrual stream is delayed. It makes that failure mode visible and encodes a simple, auditable safety boundary.

## Operational problem
When accrual updates arrive late, downstream diagnostics can look current even though they are computed from stale accrual inputs. That mismatch can drive decisions on data that has not actually landed yet.

## Guarded invariant
The artifact encodes a single invariant: a diagnostic must not be newer than the freshest confirmed accrual input beyond an allowed lag window. If the accrual stream is behind, the diagnostic is treated as stale rather than trusted.

## Why the presentation is minimal
This repository presents a frozen artifact, not a framework. The surface area is intentionally small so SRE, infra, and systems operators can audit assumptions quickly, run the script without scaffolding, and avoid hidden dependencies.

## How to run
Run the script locally:

```bash
python3 accrual_status.py
```

The script is intended to be executable as-is in its current directory. It emits its own status and exit behavior; see the script header for precise inputs and outputs.

## What this does not claim
- This does not forecast or optimize accrual behavior.
- This does not define or own a broader monitoring framework.
- This does not guarantee correctness of upstream data production.
