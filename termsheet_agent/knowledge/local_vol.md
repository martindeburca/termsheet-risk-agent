# Local volatility (Dupire)

## Assumptions
Volatility is a deterministic function of spot and time, sigma(S, t), chosen so the model
exactly reprices the observed European option surface (via the Dupire equation). The single
driving Brownian motion is unchanged from Black–Scholes; only the diffusion coefficient is
made state- and time-dependent. Captures the static smile but implies a specific, and
typically unrealistic, forward-smile dynamic.

## Calibration instruments
Calibrated to the full implied-volatility surface (all liquid strikes and maturities) of the
underlying. Requires a smooth, arbitrage-free interpolated/extrapolated surface as input.

## Risks not in model
- **Forward-skew (forward-smile) risk:** local vol predicts a flattening forward smile, which
  understates the risk of forward-starting and cliquet-style payoffs and many autocallables.
- **Vol-of-vol / vega convexity:** volatility is deterministic, so products sensitive to the
  randomness of volatility (e.g. options on realised vol, forward vol agreements) are unpriced.
- **Spot–vol correlation dynamics:** the realised spot/vol joint dynamics differ from those a
  stochastic-vol model would imply, biasing barrier and digital risk.
- **Gap / jump risk near barriers:** continuous diffusion underprices the chance of jumping
  through a knock-out/knock-in level.
- **Surface instability:** Dupire local vol can be unstable in the wings, making Greeks noisy.
