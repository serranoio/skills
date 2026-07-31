---
name: strategy-stress-tester
description: "Run comprehensive stress tests on trading strategies using Monte Carlo scenarios, extreme market simulations, and worst-case analysis. Generates drawdown reports, identifies failure modes, and validates risk limits under adverse conditions."
---

# Strategy Stress Tester

Systematically break your strategy to understand its limits **before** deploying real capital.

## Philosophy

> If you haven't seen your strategy fail in simulation, you haven't tested it enough.

Stress testing reveals:
- Maximum realistic drawdown
- Failure modes (when/why it breaks)
- Parameter sensitivity
- Capital requirements
- Recovery characteristics

---

## Test Categories

### 1. Monte Carlo Simulation
### 2. Extreme Market Scenarios
### 3. Adversarial Stress Testing
### 4. Regime Persistence Testing
### 5. Correlation Breakdown
### 6. Liquidity Crisis Simulation

---

## 1. Monte Carlo Simulation

**Purpose:** Understand distribution of possible outcomes.

### Method: Bootstrap Resampling

```python
import numpy as np
import pandas as pd

# Load historical trade results
trades = load_trade_history()  # [+50, -30, +120, -45, ...]

def monte_carlo_simulation(trades, num_simulations=10000, initial_capital=1000):
    results = {
        'final_equity': [],
        'max_drawdown': [],
        'sharpe_ratio': [],
        'max_consecutive_losses': []
    }

    for _ in range(num_simulations):
        # Randomly resample trades with replacement
        sampled_trades = np.random.choice(trades, size=len(trades), replace=True)

        # Calculate equity curve
        equity = initial_capital + np.cumsum(sampled_trades)

        # Metrics
        results['final_equity'].append(equity[-1])

        # Max drawdown
        running_max = np.maximum.accumulate(equity)
        drawdown = (equity - running_max) / running_max
        results['max_drawdown'].append(drawdown.min())

        # Sharpe ratio
        returns = np.diff(equity) / equity[:-1]
        sharpe = (returns.mean() / returns.std()) * np.sqrt(252)
        results['sharpe_ratio'].append(sharpe)

        # Max consecutive losses
        losses = sampled_trades < 0
        max_consec = max_consecutive_true(losses)
        results['max_consecutive_losses'].append(max_consec)

    return pd.DataFrame(results)

# Run simulation
mc_results = monte_carlo_simulation(trades)

# Analyze distribution
print("Monte Carlo Results (10,000 simulations)")
print("=" * 50)
print(f"Final Equity:")
print(f"  Median: ${mc_results['final_equity'].median():.2f}")
print(f"  5th percentile: ${mc_results['final_equity'].quantile(0.05):.2f}")
print(f"  95th percentile: ${mc_results['final_equity'].quantile(0.95):.2f}")
print(f"\nMax Drawdown:")
print(f"  Median: {mc_results['max_drawdown'].median():.1%}")
print(f"  95th percentile (worst): {mc_results['max_drawdown'].quantile(0.05):.1%}")
print(f"\nMax Consecutive Losses:")
print(f"  Median: {mc_results['max_consecutive_losses'].median():.0f}")
print(f"  95th percentile: {mc_results['max_consecutive_losses'].quantile(0.95):.0f}")
```

**Output:**
```
Monte Carlo Results (10,000 simulations)
==================================================
Final Equity:
  Median: $1,185.50
  5th percentile: $892.30
  95th percentile: $1,520.80

Max Drawdown:
  Median: -12.5%
  95th percentile (worst): -23.8%

Max Consecutive Losses:
  Median: 5
  95th percentile: 9
```

**Interpretation:**
- In 95% of scenarios, you won't lose more than 23.8%
- You should be comfortable with 9 consecutive losses
- 5% chance of ending below $892 (11% loss)

---

## 2. Extreme Market Scenarios

**Purpose:** Test strategy under specific crisis conditions.

### Scenarios to Test

#### A. Flash Crash (-20% in 1 hour)
```python
def simulate_flash_crash(strategy, symbol="BTC/USDT"):
    # Generate synthetic crash data
    normal_data = load_recent_data(symbol, hours=24)
    crash_data = create_flash_crash(
        base_data=normal_data,
        drop_pct=-0.20,
        duration_minutes=60,
        recovery_hours=4
    )

    # Run strategy through crash
    result = backtest_strategy(strategy, crash_data)

    return {
        "max_drawdown": result.max_drawdown,
        "trades_during_crash": result.trades_during_crash,
        "recovery_time_hours": result.recovery_time,
        "final_pnl": result.final_pnl
    }
```

#### B. Prolonged Chop (30 days sideways)
```python
def simulate_prolonged_chop(strategy):
    # Generate synthetic ranging data
    chop_data = create_ranging_market(
        days=30,
        range_pct=0.05,  # ±5% range
        frequency="high"  # Many false breakouts
    )

    result = backtest_strategy(strategy, chop_data)

    return {
        "total_trades": result.num_trades,
        "win_rate": result.win_rate,
        "net_pnl": result.net_pnl,
        "death_by_1000_cuts": result.net_pnl < -50  # Slow bleed
    }
```

#### C. Volatility Explosion (ATR doubles overnight)
```python
def simulate_volatility_spike(strategy):
    normal_data = load_recent_data()
    vol_data = multiply_volatility(normal_data, factor=2.0)

    result = backtest_strategy(strategy, vol_data)

    return {
        "stop_outs": result.num_stop_outs,
        "slippage_cost": result.total_slippage,
        "survived": result.final_equity > initial_capital * 0.8
    }
```

#### D. Exchange Outage (Can't exit positions)
```python
def simulate_exchange_outage(strategy):
    # Force positions to remain open during outage
    data = load_recent_data()

    # Insert 2-hour outage at worst possible time
    outage_result = backtest_with_outage(
        strategy=strategy,
        data=data,
        outage_duration_hours=2,
        timing="worst_case"  # When largest position is open
    )

    return {
        "unrealized_loss_during_outage": outage_result.max_unrealized_loss,
        "final_loss_after_exit": outage_result.final_loss,
        "survival": outage_result.final_equity > 0
    }
```

---

## 3. Adversarial Stress Testing

**Purpose:** Find the market conditions that kill your strategy.

```python
import optuna

def adversarial_test(strategy):
    """
    Use optimization to find worst-case market parameters.
    """

    def objective(trial):
        # Let optimizer choose market parameters
        trend_strength = trial.suggest_float("trend", -0.5, 0.5)
        volatility = trial.suggest_float("volatility", 0.5, 3.0)
        chop_frequency = trial.suggest_int("chop", 0, 100)

        # Generate synthetic market with these params
        adversarial_data = generate_market(
            trend=trend_strength,
            volatility=volatility,
            chop=chop_frequency
        )

        # Run strategy
        result = backtest_strategy(strategy, adversarial_data)

        # Optimizer tries to MINIMIZE final equity
        return result.final_equity

    # Find worst-case market
    study = optuna.create_study(direction="minimize")
    study.optimize(objective, n_trials=500)

    print("Worst-case market conditions found:")
    print(study.best_params)
    print(f"Final equity: ${study.best_value:.2f}")

    return study.best_params
```

**Output:**
```
Worst-case market conditions found:
  trend: -0.03 (slight downtrend)
  volatility: 1.8 (elevated)
  chop: 87 (high noise)

Final equity: $723.50 (-27.7% loss)
```

**Interpretation:**
Your strategy hates: mildly bearish + choppy + elevated volatility.

---

## 4. Regime Persistence Testing

**Purpose:** What if regime detector is wrong?

```python
def test_regime_mismatch(strategy):
    """
    Force strategy to use wrong regime classification.
    """
    data = load_historical_data()
    true_regimes = classify_regimes(data)

    mismatches = {
        "trending_as_ranging": [],
        "ranging_as_trending": [],
        "chaos_ignored": []
    }

    # Test 1: Misclassify trends as ranging
    wrong_regimes = true_regimes.copy()
    wrong_regimes[true_regimes == "trending"] = "ranging"

    result = backtest_strategy(strategy, data, regime_override=wrong_regimes)
    mismatches["trending_as_ranging"] = result.final_equity

    # Test 2: Misclassify ranging as trending
    wrong_regimes = true_regimes.copy()
    wrong_regimes[true_regimes == "ranging"] = "trending"

    result = backtest_strategy(strategy, data, regime_override=wrong_regimes)
    mismatches["ranging_as_trending"] = result.final_equity

    # Test 3: Ignore chaos (trade anyway)
    wrong_regimes = true_regimes.copy()
    wrong_regimes[true_regimes == "chaos"] = "trending"

    result = backtest_strategy(strategy, data, regime_override=wrong_regimes)
    mismatches["chaos_ignored"] = result.final_equity

    return mismatches
```

**Output:**
```
Regime Mismatch Results:
  Baseline (correct regimes): $1,200
  Trending as ranging: $950 (-21%)
  Ranging as trending: $820 (-32%)  ← MOST DANGEROUS
  Chaos ignored: $780 (-35%)        ← CATASTROPHIC
```

**Interpretation:**
- Trading trending strategy in ranging markets = disaster
- Trading during chaos = account killer
- Regime detection is **critical**

---

## 5. Correlation Breakdown

**Purpose:** Test when BTC/ETH correlation breaks.

```python
def test_correlation_breakdown(strategy, symbols=["BTC/USDT", "ETH/USDT"]):
    """
    Simulate scenarios where correlation changes.
    """
    data = load_multi_asset_data(symbols)

    # Normal correlation: 0.85
    normal_result = backtest_strategy(strategy, data)

    # Force negative correlation
    data_negative_corr = invert_correlation(data, symbols)
    negative_result = backtest_strategy(strategy, data_negative_corr)

    # Force zero correlation (independent)
    data_no_corr = randomize_correlation(data, symbols)
    no_corr_result = backtest_strategy(strategy, data_no_corr)

    return {
        "normal_corr": normal_result.final_equity,
        "negative_corr": negative_result.final_equity,
        "no_corr": no_corr_result.final_equity
    }
```

---

## 6. Liquidity Crisis Simulation

**Purpose:** What if slippage is 10x normal?

```python
def test_liquidity_crisis(strategy):
    data = load_historical_data()

    # Backtest with different slippage assumptions
    slippage_scenarios = [
        {"name": "Normal", "slippage": 0.05},
        {"name": "Stressed", "slippage": 0.20},
        {"name": "Crisis", "slippage": 0.50},
        {"name": "Extreme", "slippage": 1.00}
    ]

    results = []
    for scenario in slippage_scenarios:
        result = backtest_strategy(
            strategy,
            data,
            slippage_pct=scenario["slippage"] / 100
        )
        results.append({
            "scenario": scenario["name"],
            "slippage": scenario["slippage"],
            "final_equity": result.final_equity,
            "total_slippage_cost": result.total_slippage
        })

    return pd.DataFrame(results)
```

**Output:**
```
Scenario    Slippage  Final Equity  Slippage Cost
Normal      0.05%     $1,200        $45
Stressed    0.20%     $1,050        $180
Crisis      0.50%     $920          $450
Extreme     1.00%     $750          $900
```

---

## Usage

```
/strategy-stress-tester [test_type] [strategy]
```

**Examples:**
```
/strategy-stress-tester monte-carlo ema-crossover
/strategy-stress-tester flash-crash all-strategies
/strategy-stress-tester adversarial mean-reversion
/strategy-stress-tester full-suite --report=pdf
```

---

## Output Report

```markdown
# Stress Test Report: EMA Crossover Strategy
Date: 2024-01-15
Initial Capital: $1,000

## Monte Carlo Summary (10,000 simulations)
- Median final equity: $1,185
- 5th percentile: $892 (worst case)
- Max drawdown (95th percentile): -23.8%
- Max consecutive losses: 9

## Extreme Scenarios
✓ Flash Crash (-20%): Survived, final equity $980
✗ Prolonged Chop (30d): Failed, death by 1000 cuts, equity $720
✓ Volatility Spike (2x): Survived, final equity $910
✗ Exchange Outage (2h): Failed, forced liquidation, equity $650

## Regime Mismatch
✗ CRITICAL: Trading trending strategy in ranging markets = -32% loss
✗ CATASTROPHIC: Ignoring chaos regime = -35% loss

## Recommendations
1. Increase initial capital to $1,500 (survive worst-case DD)
2. Add stronger ranging market filter (avoid chop death)
3. Tighten chaos detection (prevent trading in ambiguous conditions)
4. Add exchange outage protection (emergency stops)

## Deployment Readiness: ⚠️ NOT READY
Critical issues must be resolved before live trading.
```

---

## Validation Checklist

Strategy passes stress testing if:
- [ ] Monte Carlo 5th percentile > -30%
- [ ] Survives flash crash with <40% DD
- [ ] Survives 30-day chop with <20% loss
- [ ] Survives 2x volatility with <30% DD
- [ ] Regime mismatch losses < 40%
- [ ] Extreme slippage (1%) still profitable

**If any check fails:** DO NOT DEPLOY.

---

## Integration

Run stress tests:
1. After parameter optimization
2. Before live deployment
3. Monthly (re-test on new data)
4. After any code changes

