# Trading Strategies per Asset Class (Enhanced v167)

Multi-factor adaptive signals combining:
- RSI, MACD histogram, Bollinger %B, Stochastic, Williams %R
- ATR, ADX proxy, Ichimoku cloud proxy
- Aroon oscillator, Chaikin Money Flow (CMF), Supertrend proxy
- Multi-horizon EMAs (9/21/50/200)
- OBV-style volume slope, volume delta, liquidity proxy
- Adaptive volatility thresholds and regime detection (vol + trend + ADX + Aroon)

Asset-class specific weighting and threshold multipliers:
- Major/Spot: balanced weights with enhanced multi-horizon
- High-vol / Small-alt: higher stoch/RSI/Aroon, wider thresholds
- Stable: high BB weight, tight thresholds
- Perp: higher MACD weight, funding/liquidity awareness
- DeFi/Yield: balanced with slight BB/CMF emphasis

Signals are paper-only with mandatory risk/security gates (anomaly, rate limit, circuit breaker, input validation, position size stubs).

All strategies research-oriented; backtest carefully with realistic costs. No live execution.
