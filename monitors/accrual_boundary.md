# Accrual Boundary Invariant

## Invariant Statement
- Between accrual events, observable state is limited to stored state and can lag behind real-time state; failure direction is increasing lag.
- Reversibility occurs only when a new accrual event updates stored state.

## Kernel Variables
- last_accrual_time
- current_time
- lag_start
- lag_end

## Failure Trajectory
- Monotonic and bounded: diagnostic validity degrades as lag widens and is only valid within an unspecified lag bound.

## Observability Limits
- Observable between accrual events: stored state at the last accrual update.
- Not observable between accrual events: real-time state.
- Ambiguity handling: Not asserted by this invariant.

## Degrees of Freedom Eliminated
- Time-agnostic validity of diagnostics based only on stored state.
- Hidden-state inference without lag dependence.
- Continuous-state observability between accrual events.

## Explicit Non-Claims
- Outcomes or impacts.
- Policies, thresholds, alerts, or interventions.
- Causal narratives beyond time, state, lag, observability, and reversibility.
