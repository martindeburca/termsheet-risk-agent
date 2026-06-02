# Black–Scholes (constant volatility)

## Assumptions
The underlying follows geometric Brownian motion with constant volatility and constant
risk-free rate. Markets are frictionless, continuous trading is possible, and there are no
arbitrage opportunities. Returns are lognormal; volatility does not depend on strike or
maturity. Suitable only for simple European payoffs on a single underlying where smile and
term-structure effects are immaterial.

## Calibration instruments
Calibrated to a single at-the-money implied volatility per expiry (or a flat vol). No smile
information is used. The discount curve is taken from money-market / swap instruments.

## Risks not in model
- **Volatility smile / skew:** a single vol cannot reprice out-of-the-money options; any
  payoff sensitive to strikes away from ATM is mispriced.
- **Term structure of volatility:** constant vol ignores that implied vol varies by maturity.
- **Stochastic volatility / vol-of-vol:** no dynamics for volatility itself; forward-volatility
  and vega-convexity products are unpriced.
- **Jumps / gap risk:** continuous paths cannot capture overnight gaps relevant to barriers.
- **Rates and dividends as constants:** ignores stochastic rates and discrete/uncertain dividends.
