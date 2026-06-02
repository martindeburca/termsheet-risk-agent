# Stochastic volatility (Heston) and local-stochastic volatility

## Assumptions
Variance follows its own mean-reverting (CIR) diffusion, correlated with the spot process.
Parameters: long-run variance, mean-reversion speed, vol-of-vol, spot–vol correlation, and
initial variance. Produces a smile and realistic, non-degenerate forward-smile dynamics.
Local-stochastic volatility (LSV) adds a local-vol leverage function on top so that the model
both matches the vanilla surface exactly AND retains stochastic-vol forward dynamics.

## Calibration instruments
Heston is calibrated to the vanilla smile across strikes and maturities (often jointly with
the term structure of ATM vol and skew). LSV calibrates the stochastic-vol parameters to
forward-smile / barrier-sensitive instruments and then bootstraps the leverage function to
the vanilla surface.

## Risks not in model
- **Vol-of-vol parameter risk:** the price of forward-skew-sensitive products (autocallables,
  cliquets) depends heavily on vol-of-vol and spot–vol correlation, which are hard to pin down.
- **Jumps / gap risk:** pure diffusion Heston has no jumps; deep barrier and short-dated
  digital risk near a barrier is understated unless jumps are added.
- **Mixing weight (LSV) ambiguity:** the split between local and stochastic vol is not uniquely
  identified by vanillas, so exotic prices carry model/mixing risk.
- **Feller-condition / numerical issues:** small mean-reversion or large vol-of-vol can drive
  variance to zero, stressing the discretisation.
- **Rates assumed deterministic:** long-dated equity exotics also carry equity–rates hybrid risk.
