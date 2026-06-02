# One-factor short-rate models (LGM / Hull–White)

## Assumptions
A single Gaussian factor drives the whole yield curve; the short rate (or the LGM state
variable) is normally distributed with a deterministic, time-dependent mean-reversion and
volatility. The model is calibrated to fit the initial discount curve exactly and a set of
calibrating swaptions. LGM (linear Gaussian Markov) is the Hull–White model in a numerically
convenient parameterisation. Adequate for single-callable / Bermudan rates products whose
risk is dominated by the level of rates and a representative volatility.

## Calibration instruments
The initial discount/forward curve (exactly), plus a chosen set of co-terminal or co-initial
European swaptions (and sometimes caps/floors) to pin the mean-reversion and volatility term
structure. The calibration basket should match the exercise dates of the product.

## Risks not in model
- **Decorrelation / multi-factor risk:** one factor forces perfect correlation across the
  curve, so spread, CMS-spread, and curve-steepener payoffs are mispriced — these need a
  multi-factor model.
- **Volatility smile of rates:** a Gaussian short rate has no skew; products sensitive to the
  swaption/cap smile (e.g. CMS convexity, out-of-the-money strikes) carry smile risk.
- **Mean-reversion parameter risk:** Bermudan exercise value depends strongly on mean reversion,
  which is weakly identified by the calibration basket.
- **Calibration-basket dependence:** prices of the callable can shift materially with the choice
  of calibrating swaptions (co-terminal vs co-initial).
- **Negative rates / Gaussian tails:** normal rates allow arbitrarily negative values; relevant
  for floors and deep-ITM/OTM strikes.
