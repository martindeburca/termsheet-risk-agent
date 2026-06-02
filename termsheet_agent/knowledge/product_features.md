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

## Cliquet / ratchet notes
Pay the sum of a series of forward-starting periodic returns on an index, each typically capped
and/or floored (a "ratchet"). Because each period's option starts in the future, the payoff is
driven by the FORWARD smile, not just today's terminal smile — local volatility flattens the
forward smile and misprices them, so stochastic or local-stochastic volatility is required. Risks:
forward-skew risk, vol-of-vol / spot–vol correlation, gap risk on the local caps/floors, and
dividend risk over the life.

## Variance and volatility swaps
Pay the difference between realised variance (or volatility) and a strike. A variance swap is
replicable from a static strip of options across strikes, so it is extremely sensitive to the full
smile and to the wings; a volatility swap additionally carries a convexity (vol-of-vol) adjustment.
Jumps bias realised variance upward. Risks: smile/wing risk and the cost of the replication strip,
vol-of-vol (volatility swaps), jump/gap risk, and discrete-sampling vs continuous-monitoring bias.

## FX one-touch / double-no-touch (FX exotics)
Pay a fixed amount if (one-touch) or only if not (double-no-touch) the FX rate touches a barrier
over the life. Highly sensitive to the FX volatility smile at and beyond the barrier and to gap
risk through it; the FX smile is usually captured with SABR or a local-stochastic-vol model.
Risks: smile/skew risk near the barrier, gap/jump risk, spot–vol correlation, and for cross/quanto
variants FX–FX and FX–rates correlation.

## Callable range accrual / snowball notes (rates)
Accrue a coupon for each day a reference rate stays inside a range (range accrual), with the issuer
holding a Bermudan call (and "snowballs" adding a path-dependent coupon that builds on the previous
coupon). These are path-dependent AND multi-callable on the curve, so a LIBOR market model
(LMM/BGM) is typically required rather than a one-factor short-rate model. Risks: forward-rate
correlation risk, rates-smile/skew risk (digitals in the accrual), mean-reversion / exercise-boundary
risk, and calibration-basket dependence.

## Credit-linked notes & first-to-default baskets
A credit-linked note (CLN) embeds a sold credit-default position: the investor receives an enhanced
coupon and loses principal (less recovery) if a reference name defaults. A first-to-default basket
pays out on the first of several names to default. Single-name versions need a reduced-form hazard
-rate model calibrated to CDS; baskets need a default copula. Risks: default-correlation risk
(baskets are highly correlation-sensitive), recovery-rate risk, CDS-curve / spread risk, and
wrong-way risk if the note issuer and reference are related.

## Convertible bonds
A corporate bond with an embedded equity conversion option, often with issuer call / investor put.
Priced on a coupled equity-credit framework (PDE/lattice on the share price with a credit
component). Risks: equity–credit correlation (spread widens as the share falls), issuer credit /
default risk, equity-volatility smile and forward vol for the conversion option, rates and dividend
risk over a long life, and soft-call path dependence.
