# Multi-factor rates models (two-factor Gaussian / multi-curve)

## Assumptions
Two or more correlated Gaussian factors drive the curve, so the model can reproduce imperfect
correlation between rates of different tenors (curve steepening/flattening). Calibrated to the
initial curve plus swaptions and, for spread products, to instruments that carry curve-shape
information. Multi-curve frameworks separately model discounting (OIS) and forward (e.g. IBOR
/ term-rate) curves with a basis between them.

## Calibration instruments
Initial OIS discount curve and forward curve(s); a swaption grid spanning expiries and tenors;
for CMS-spread products, also CMS spread options or a correlation assumption between the two
rates. The basis between curves is calibrated to basis swaps.

## Risks not in model
- **Rate–rate correlation risk:** the price of CMS-spread and steepener notes is dominated by
  the assumed correlation between the two CMS rates, which is hard to observe and unstable.
- **CMS convexity adjustment risk:** depends on the swaption smile; a model without a rates
  smile mis-estimates the convexity correction.
- **Basis risk:** OIS-vs-IBOR (or term-rate) basis can move independently and may be held static.
- **Volatility smile of rates:** Gaussian factors have no skew; out-of-the-money strike risk
  remains.
- **Number-of-factors risk:** two factors may still be too few for products sensitive to the
  full covariance structure of the curve.
