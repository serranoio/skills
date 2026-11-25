# Unit Economics Reference

## Core Formula

```text
daily net = trades/day * contracts/trade * net EV cents/contract / 100
```

Equivalent:

```text
contracts/day = target daily net dollars * 100 / net EV cents/contract
contracts/trade = contracts/day / trades/day
```

## Symmetric Target/Stop EV

For a strategy with equal target and stop:

```text
gross EV cents = (win_rate * target_cents) - ((1 - win_rate) * stop_cents)
```

For `+10c / -10c`:

| Win rate | Gross EV |
| ---: | ---: |
| 55% | 1c |
| 60% | 2c |
| 65% | 3c |
| 70% | 4c |
| 75% | 5c |
| 80% | 6c |

Apply a live haircut before treating this as money. Fees, slippage, partial
fills, missed exits, stale liquidity, and market-regime change can easily erase
1c-3c per contract.

## Conservative Defaults

Use these unless project evidence supports stronger assumptions:

| Variable | Conservative range |
| --- | ---: |
| Verified tradeable rate | 55%-65% |
| Gross target/stop | 9c-11c |
| Net EV after costs | 1c-3c/contract |
| Usable trades/day | 20-100 early; 100-200 mature |
| Proof size | 1 contract/trade |
| Tiny canary size | 5-25 contracts/trade |
| Early-money size | 25-100 contracts/trade |
| Mature size | 100-250 contracts/trade |
| Job-replacement scale | often 50k-75k contracts/day at 2c-3c EV |

## Daily Target Table

Contracts/day required:

| Target/day | 1c EV | 2c EV | 3c EV | 4c EV | 5c EV |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $100 | 10,000 | 5,000 | 3,334 | 2,500 | 2,000 |
| $300 | 30,000 | 15,000 | 10,000 | 7,500 | 6,000 |
| $750 | 75,000 | 37,500 | 25,000 | 18,750 | 15,000 |
| $1,500 | 150,000 | 75,000 | 50,000 | 37,500 | 30,000 |
| $2,500 | 250,000 | 125,000 | 83,334 | 62,500 | 50,000 |

## Scenario Ladder

Use this table shape when discussing income:

| Scenario | Trades/day | Contracts/trade | Net EV | Daily net |
| --- | ---: | ---: | ---: | ---: |
| Proof | 50 | 1 | 2c | $1 |
| Tiny canary | 50 | 10 | 2c | $10 |
| Useful canary | 75 | 50 | 2c | $75 |
| Small income | 100 | 100 | 2c | $200 |
| Serious | 150 | 200 | 2.5c | $750 |
| Job replacement | 200 | 300 | 2.5c | $1,500 |
| Lower-volume high quality | 100 | 500 | 3c | $1,500 |

## Required Safety Gates

Do not treat a scenario as deployable unless it names:

- max contracts/trade
- max contracts/day
- max per-market exposure
- max open exposure
- max daily loss
- max market participation percentage
- minimum fill coverage
- slippage/fill-quality downgrade rule
- kill-switch and rollback rule
- human approval boundary for increasing risk

## Invalidation Checks

Call out what would invalidate the projection:

- fewer trades/day than assumed
- lower net EV after fees/slippage
- liquidity cannot absorb required size
- fill coverage drops as size increases
- drawdown exceeds daily stop too often
- edge concentrates in one fragile flow, market category, or regime
- operator burden exceeds the stated time target
- production execution is not actually enabled

