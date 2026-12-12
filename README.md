# AIxTech Crypto Trading System v167-Enhanced

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (RSI, MACD, Bollinger %B, Stochastic, Williams %R, ATR, ADX proxy, Ichimoku cloud proxy, Aroon, Chaikin Money Flow, Supertrend proxy, multi-horizon EMA, OBV-style volume proxies, volume delta, adaptive volatility/regime thresholds, liquidity and funding proxies), advanced multi-type anomaly detection, and strengthened zero-trust cyber and data security architecture. Research and educational purposes only. Builds on v166, v123-enhanced and prior versions + agent harness patterns from zeekiankok92.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Further enhancements over prior versions:

- Refined asset-class strategies with improved adaptive weighting based on regime (vol + trend + ADX + Aroon), multi-horizon confirmation, volume profile and liquidity proxies, better regime detection
- Additional indicators: Aroon oscillator, Chaikin Money Flow (CMF), Supertrend proxy for trend strength
- Advanced risk gates with expanded anomaly vetoes (price, volume, residual, entropy, spectral, liquidity shocks)
- Strengthened zero-trust security: expanded secret redaction (more patterns including mnemonics, addresses), HMAC-signed Merkle audit logs with key rotation stubs, adaptive rate limiting, circuit breakers, input validation
- Support for more asset classes: major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy
- Synthetic data mode by default for CI and safe development

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class high_vol
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT
