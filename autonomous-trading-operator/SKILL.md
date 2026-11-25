---
name: autonomous-trading-operator
description: Evaluate automated trading configs as autonomous income systems using realistic unit economics, sizing, liquidity, risk gates, promotion stages, and operator-time constraints. Use when the user asks whether a trading engine can replace salary, hit a daily profit target, scale a strategy, promote a config, estimate trades/day or contracts/trade, model EV/win-rate scenarios, or reduce daily operation to 10-30 minutes.
---

# Autonomous Trading Operator

## Overview

Use this skill to force trading-income discussions out of vibes and into unit
economics, scale, liquidity, drawdown, and operational burden.

## Core Rule

Never answer from win rate alone. Convert every claim into:

```text
daily net = trades/day * contracts/trade * net EV cents/contract / 100
```

Read `references/unit-economics.md` when the user asks for concrete numbers,
tables, daily targets, salary-replacement math, or scenario ladders.

## Workflow

1. Identify the current execution stage:
   `draft`, `backtest`, `simulated_paper`, `demo_exchange`,
   `promotion_ready`, `active`, or `production_realized`.

2. Estimate unit economics:
   target cents, stop cents, win rate, gross EV, fee/slippage haircut, and net
   EV per contract.

3. Build scenarios:
   proof, tiny canary, useful canary, small income, serious income, and job
   replacement.

4. Check scale:
   trades/day, contracts/trade, contracts/day, per-market liquidity, and market
   participation.

5. Apply safety gates:
   max daily loss, max open exposure, max per-trade size, kill switch, rollback
   condition, and explicit human approval for risk increases.

6. State what would invalidate the scenario:
   lower volume, worse EV, bad fills, liquidity collapse, drawdown, operational
   burden, or execution mode not actually being enabled.

## Default Stance

Use conservative assumptions unless repo evidence proves otherwise:

- 55%-65% verified tradeable rate.
- 1c-3c net EV per contract after costs.
- Size starts tiny and earns the right to grow.
- Liquidity is the bottleneck until proven otherwise.
- Backtests are proof candidates, not money.
- AI may propose promotions, but human approval is required before increasing
  real-money risk.

## Output Requirements

For income, scale, or promotion questions, include:

- The formula.
- A scenario table.
- What must be true for the target to be real.
- What invalidates the projection.
- The next config/system gate to prove.

## Repo-Aware Checks

When inside a trading-engine repo, inspect the code before giving strong
claims about current capability. Look for:

- current target/stop settings
- active config source of truth
- execution modes
- requested quantity or sizing logic
- production-realized enablement
- safety-switch blockers
- promotion/readiness gates
- paper/demo/realized profit evidence sources

If the current system only trades one contract, blocks production execution, or
lacks sizing/risk knobs, say so plainly and separate proof-engine capability
from money-engine capability.
