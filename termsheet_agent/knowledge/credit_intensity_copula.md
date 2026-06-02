# Credit models (reduced-form intensity & default copula)

## Assumptions
Single-name default is driven by a stochastic (or piecewise-constant) hazard rate / intensity
calibrated to the name's CDS curve, with an assumed recovery rate. Multi-name dependence (baskets,
first-to-default, tranches) is imposed by a copula on default times — most commonly the Gaussian
copula parameterised by a pairwise default correlation (or base correlation from index tranches).
Used for credit-linked notes, first-to-default baskets and synthetic CDO tranches.

## Calibration instruments
The single-name CDS term structure (for the hazard-rate curve) plus a recovery assumption
(commonly 40%); for baskets/tranches, a default-correlation parameter or a base-correlation
surface bootstrapped from liquid index tranche quotes.

## Risks not in model
- **Default-correlation risk:** first-to-default and senior-tranche values are extremely sensitive
  to default correlation, which is not directly observable and rises toward 1 in systemic stress.
- **Recovery-rate risk:** recovery is usually a fixed assumption; realised recovery is uncertain
  and negatively correlated with default rates.
- **Correlation-skew / base-correlation model risk:** the Gaussian copula misprices the tranche
  correlation skew; the "correlation smile" is a known model artefact.
- **Wrong-way risk:** dependence between exposure and the reference/counterparty default (relevant
  if used inside CVA) is typically not captured.
- **Jump-to-default and contagion** beyond the static copula dependence.
