# SABR model (stochastic-alpha-beta-rho)

## Assumptions
A forward rate (or FX rate) follows a CEV-type diffusion whose volatility is itself stochastic,
with parameters alpha (vol level), beta (the CEV backbone exponent), rho (forward–vol correlation)
and nu (vol-of-vol). It is the industry-standard tool for interpolating and extrapolating the
swaption / cap-floor (and FX) implied-volatility smile for a single expiry–tenor.

## Calibration instruments
The market smile of swaptions or caps (or FX options) for each expiry/tenor — i.e. a few strikes
per slice. Beta is usually fixed by convention (e.g. 0.5) rather than fitted.

## Risks not in model
- **Not a term-structure model:** SABR fits one smile slice and has no dynamics linking different
  expiries, so it cannot, on its own, price callable or path-dependent products — it must be
  embedded in an LMM or short-rate model for exotics.
- **Wing-arbitrage risk:** the classic Hagan expansion can produce negative probability density at
  very low / negative strikes, mispricing deep-OTM and low-strike risk.
- **Parameter instability:** nu and rho are sensitive and can jump between recalibrations.
- **Backbone (beta) assumption risk:** the chosen beta fixes how the smile moves with the forward,
  affecting delta/vega hedges.
