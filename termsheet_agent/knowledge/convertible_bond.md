# Convertible bonds (equity-credit hybrid)

## Assumptions
A convertible is a corporate bond plus an embedded equity conversion option, often with issuer
call and investor put rights. It is priced in a coupled equity-credit framework — typically a
PDE or lattice on the share price carrying a credit (default-intensity / credit-spread) component
and a discount curve. The bond floor comes from the credit-risky cash flows; the upside comes from
the conversion option.

## Calibration instruments
Equity volatility (a representative level or a local-vol surface), the issuer credit spread / CDS,
the risk-free curve, dividend and stock-borrow/repo assumptions, and the contractual call/put
schedule and conversion ratio.

## Risks not in model
- **Equity–credit correlation:** as the share falls the credit spread should widen (distress); a
  model with deterministic credit captures this only crudely, mispricing the bond floor in stress.
- **Credit / default risk:** issuer spread moves and jump-to-default directly hit the bond floor.
- **Equity-volatility smile and forward vol:** the conversion option is smile- and forward-vol
  sensitive, especially for long maturities.
- **Rates and dividend risk** over the (long, and conversion-shortened) life.
- **Soft-call / path dependence:** trigger-based issuer calls (e.g. "20-out-of-30 days above 130%")
  add path dependence and modelling risk.
- **Mode-transition instability:** delta/gamma can be unstable around the bond-to-equity region.
