# Canonical Proof Tests

Use these proof checks as the definition of done.

## M1 -- Ingestion + Staleness + Liquidity
- Ingestion returns required fields
- Staleness gate zeroes weight after max age
- Liquidity weight monotonic in liquidity metric

## M2 -- Macro Score + State Machine
- Score bounded in `[-1, 1]`
- Deadzone produces zero direction
- Persistence calculation correct
- Only valid state transitions allowed
- Logging includes regime diagnostics

## M3 -- Execution + Cost + Gates
- Cost model callable and finite
- Cost monotonic with size
- Spread/liquidity gate blocks or throttles
- Volatility shock gate throttles
- Data integrity gate flattens

## M4 -- mu/sigma + Kelly + Caps
- `mu/sigma` produced net-of-cost
- Kelly sign and scaling correct
- Caps always clamp
- Estimator is walk-forward (no lookahead)

## M5 -- Paper Trading + Reconciliation + Monitoring
- Paper loop runs deterministic ticks
- Reconciliation converges to target
- Slippage abort stops adding risk
- Kill switch flattens and pauses
- Monitoring emits health metrics

## M6 -- Walk-Forward Research
- Sequential train/test splits
- Past-only recalibration
- Metrics artifacts produced with required keys
- Gate status computed from metrics

## M7 -- Limited Live Strict Caps
- Strict caps profile active
- Exposure never exceeds live caps
- Kill switch logs and flattens
