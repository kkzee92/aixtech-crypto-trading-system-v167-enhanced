# Cyber and Data Security Architecture (Enhanced Zero-Trust v167+)

## Threat Model

- API key compromise or leakage
- Data exfiltration of portfolio/positions/strategies
- Market data manipulation / oracle / flash crash attacks
- Strategy reverse engineering or IP theft
- Insider threats / privilege escalation
- Supply-chain / dependency vulnerabilities
- Anomalous market regimes or high-frequency exploits
- Cross-asset class contagion (e.g., DeFi exploits affecting spot)
- Liquidity shocks and funding rate anomalies (perp)

## Security Layers (Zero-Trust)

### 1. Identity & Access Management
- API keys stored only in encrypted vault stubs (Fernet / HashiCorp Vault / AWS KMS compatible)
- Short-lived tokens and scoped permissions (read/trade only; never withdrawal)
- Principle of least privilege per strategy module and asset class
- MFA stubs and IP whitelisting ready

### 2. Data Protection
- AES-256-GCM (via cryptography/Fernet) for data at rest (positions, logs, configs)
- TLS 1.3 for all external communications
- Field-level encryption for sensitive metrics
- No plaintext secrets in logs or memory longer than needed
- Expanded secret redaction in outputs (keys, mnemonics, addresses, tokens, passwords)

### 3. Runtime Protection
- Sandboxed strategy execution with resource limits
- Strict input validation and sanitization on all market data / external feeds
- Circuit breakers on anomalous volume, price velocity, or drawdown
- Adaptive rate limiting on order/signal endpoints and API calls
- Anomaly detection (statistical, autocorrelation, velocity proxies, entropy, spectral, liquidity) integrated pre-signal

### 4. Monitoring & Response
- Immutable append-only HMAC-signed Merkle audit logs
- Real-time anomaly detection on trades, API usage, and market feeds
- Alerting on key access, unusual drawdown, or regime shifts
- Continuous integrity checks
- Key rotation stubs

### 5. Secure Development
- Dependency scanning, SBOM generation stubs
- Signed commits / verified builds
- Secrets scanning in CI
- Paper-only default; live mode gated

## Asset Class Considerations

- **Spot/Major**: Mean-reversion/momentum with volume filters, multi-horizon confirmation.
- **Futures/Perpetuals**: Higher leverage risk — funding awareness proxies, reduced sizing, ATR-normalized, higher MACD weight.
- **DeFi/Yield**: Smart contract risk, IL filters, oracle risk, APY awareness, higher BB weight.
- **Stables**: Tight thresholds, high BB weight for mean reversion.
- **High-vol/Alts**: Wider thresholds, higher stoch/RSI/Aroon weight.

This architecture prioritizes research safety and zero-trust principles over live execution.
