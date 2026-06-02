# LIBOR / forward market model (LMM / BGM)

## Assumptions
Each forward rate is modelled directly as a (shifted-)lognormal — or SABR-stochastic-vol —
diffusion under a common measure, coupled through a full inter-forward correlation matrix and
per-rate volatilities. It is high-dimensional and is the natural model for path-dependent and
multi-callable rates exotics: callable range accruals, snowballs, rates TARNs, flexi-caps and
Bermudan structures whose value depends on the joint evolution of many forwards.

## Calibration instruments
The cap/floor and swaption volatility surface (often via shifted-LMM or SABR-LMM for the smile),
plus an inter-forward correlation matrix estimated from historical data or implied from
co-terminal swaptions. The discount/forward curves are fitted exactly.

## Risks not in model
- **Correlation-matrix risk:** the parameterisation and rank-reduction of the forward-rate
  correlations dominates path-dependent and spread-sensitive payoffs and is hard to observe.
- **Volatility-skew specification risk:** lognormal vs shifted-lognormal vs stochastic-vol choices
  change exotic prices materially while matching ATM vols.
- **Calibration-instrument dependence:** the chosen swaption basket biases the callable value.
- **Numerical / exercise-boundary risk:** Monte-Carlo with regression-based Bermudan exercise
  (Longstaff–Schwartz) carries estimator bias and variance.
- **Long-dated drift-approximation error** in the simulation of many forwards.
