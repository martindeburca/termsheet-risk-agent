# Product features and the risks they introduce

## Autocallable notes
Pay periodic coupons and redeem early if the underlying is above an autocall trigger on an
observation date; often include a downside knock-in barrier at maturity. They are short
forward-skew and short vol-of-vol: their value depends on the joint distribution of the
underlying across multiple future observation dates, not just the terminal smile. Local
volatility typically misprices them because it flattens the forward smile; stochastic or
local-stochastic volatility is usually required. Key risks: forward-skew risk, vol-of-vol /
spot–vol correlation, dividend risk over the (uncertain) life, gap risk at the knock-in,
and — for multi-underlying (worst-of) versions — correlation risk.

## Barrier options (knock-in / knock-out)
Payoff turns on or off when a continuously- or discretely-monitored barrier is touched. Highly
sensitive to the smile at and beyond the barrier and to the path near it. Risks: gap/jump risk
through the barrier (continuous diffusion understates it), discrete-vs-continuous monitoring
bias, smile dynamics, and Greeks that blow up near the barrier (pin risk).

## Range accrual notes
Accrue a coupon for each day a reference (an equity level or a rate) stays inside a range.
Equivalent to a strip of digital options, so they are very sensitive to the smile (digital =
derivative of a call spread) and, for rates versions, to the rates smile and to forward
dynamics. Risks: digital/smile risk, fixing risk, and (rates) decorrelation if two references.

## TARN (target redemption note)
Redeems once accumulated coupons reach a target; strongly path-dependent with a contingent
maturity. Risks: path dependence and forward-volatility risk, correlation if multi-asset or
cross-currency (FX-TARN), and model risk in the early-redemption distribution.

## CMS and CMS-spread notes
Pay a constant-maturity-swap rate or the spread between two CMS rates. CMS carries a convexity
adjustment sensitive to the swaption smile; CMS-spread value is dominated by the correlation
between the two CMS rates and needs a multi-factor rates model. Risks: CMS convexity / rates
smile risk, rate–rate correlation risk, and basis risk.
