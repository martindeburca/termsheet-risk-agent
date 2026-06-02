# Jump-diffusion and Lévy models (Merton, variance gamma)

## Assumptions
The spot diffuses but can also jump: Merton adds Poisson-arrival jumps with a (log-normal) size
distribution on top of geometric Brownian motion; pure-jump Lévy models (variance gamma, CGMY)
replace the diffusion with infinitely many small jumps. These capture heavy tails and the steep
short-dated smile that pure diffusion cannot reproduce. Often combined with stochastic volatility
(e.g. Bates = Heston + jumps) for products sensitive to both.

## Calibration instruments
The vanilla smile, with particular weight on short maturities and the out-of-the-money wings
(short-dated OTM puts pin the jump intensity and mean/variance of jump size).

## Risks not in model
- **Jump-parameter risk:** jump intensity and the jump-size mean/variance are weakly identified
  and unstable, yet dominate short-dated barrier, digital and gap-sensitive payoffs.
- **Market incompleteness / hedging risk:** jumps make the market incomplete, so there is genuine
  unhedgeable risk and model-dependent hedge error, not just a pricing parameter.
- **Cross-asset jump correlation:** simultaneous jumps (contagion) across underlyings are absent
  in single-asset specifications.
- **Specification / model risk:** Merton vs variance-gamma vs CGMY can agree on vanillas yet
  disagree on exotics.
- **Term structure of vol-of-vol:** when bolted onto stochastic vol, the split between jumps and
  diffusive vol-of-vol is not uniquely identified.
