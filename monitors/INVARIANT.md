# Invariant: Accrual-Lag Safety Boundary

## Invariant statement
A diagnostic publication time must not exceed the freshest confirmed accrual time plus the configured maximum lag. If confirmed accrual time is older than that boundary, the diagnostic is considered stale and must not be treated as current. This invariant is enforced as a hard boundary, not a probabilistic warning.

When state updates lag decision points, diagnostic outputs cease to be valid guides for action.

## Kernel variables
- `diagnostic_time`: timestamp of the diagnostic output being evaluated
- `accrual_time_confirmed`: freshest confirmed accrual timestamp
- `max_allowed_lag`: maximum permitted gap between confirmed accrual and diagnostic
- `evaluation_time`: time at which the check is performed

## Observability limits
- The monitor only reasons over timestamps it can observe; it cannot prove the absence of missing accrual updates.
- If the confirmed accrual timestamp is delayed or misreported, the invariant can only reflect that observation.
- The invariant does not validate semantic correctness of accrual content.

## Explicit non-claims
- This is not a completeness or accuracy proof for the accrual stream.
- This is not a data quality monitor for upstream systems.
- This does not replace operational judgment during incident response.
