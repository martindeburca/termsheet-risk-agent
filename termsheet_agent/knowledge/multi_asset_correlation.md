# Multi-asset / correlation models

## Assumptions
Several underlyings are modelled jointly, each with its own (possibly stochastic or local)
volatility, coupled through a correlation matrix. Used for worst-of / best-of baskets,
rainbow options, and multi-underlying autocallables. The marginal smiles can be matched per
asset (e.g. each with local or local-stochastic vol), while the dependence is imposed via
instantaneous correlations or a copula.

## Calibration instruments
Per-asset vanilla surfaces (for the marginals); pairwise correlations estimated from
historical returns or implied from liquid multi-asset quotes (e.g. index vs single-name, or
quanto/correlation swaps where available). Quanto adjustments use FX–asset correlations and
FX volatility.

## Risks not in model
- **Correlation risk:** worst-of payoffs are short correlation and highly sensitive to the
  correlation assumption, which is typically estimated, not quoted, and rises toward 1 in stress.
- **Correlation skew / term structure:** a single constant correlation ignores that realised
  correlation depends on the move size and horizon.
- **Dispersion / idiosyncratic-vol risk:** mispecified marginal smiles distort basket dispersion.
- **Quanto risk:** for cross-currency payoffs, FX–underlying correlation and FX vol enter the
  quanto drift adjustment and are easily overlooked.
- **Gap/jump and barrier interaction:** simultaneous jumps across assets (contagion) are absent
  in a pure diffusion correlation model.
