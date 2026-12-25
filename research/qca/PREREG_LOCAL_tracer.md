# Prereg: how d moves at long times (installed law). PC session, 2026-12-25, before any run

**Object.** b (pair occupied) is free flight; d moves by a permutation set by b alone (both proved). So in a product
equilibrium the d-d correlation is exactly the position law of ONE tagged d in a moving gas of b carriers.
`experiments/tracer.py` follows that tag on the **infinite lattice**: b at time 0 is a hash of (carrier, site), pair
density q. No box size, no recurrence by wrap.
**Question (rows: Maxwell / Lorentz, emergent dispersion).** For q = 0.1, 0.36, 0.75, 0.96, 0.99 (bit density
p = 0.05, 0.2, 0.5, 0.8, 0.9): does the tag diffuse (MSD ~ t), stay bounded (localized), or fly (ballistic); and is
the limit isotropic? G1b left p = 0.8 open (box-size dependence).
**Measures** at log-spaced times: MSD, its local exponent a over the last decade, D = MSD/6t, isotropy
I = <x^4+y^4+z^4>/<r^4> (0.2 for an isotropic Gaussian), share of tags still within 3 sites.
**Bar.** DIFFUSIVE: a in [0.95, 1.05]. LOCALIZED/SUB: a < 0.9. SUPER: a > 1.1. Else undecided. ISOTROPIC: |I-0.2| < 0.005.
**Controls.** (1) The tag rule equals `model.sector_map` on a small torus (0 mismatch). (2) q = 0: ballistic (a = 2).
(3) q = 1: bounded.
**Stop rule.** One timed job, then one full run, wall cap 2x its estimate (at most 3 h). No extension except one declared
amendment if a density is "undecided". Reviewer before any claim.
**Predictions.** Diffusive at all five q: 0.7. Isotropic where diffusive: 0.95. Some q localized or sub: 0.2.
**Scope.** Equilibrium linear response only. A diffusive limit means "no d wave here", not "no wave in any state".

## Closed without the full run (2026-12-25)
The cloud solved it exactly, with a reviewer (research/audit, qca/NOTE_rows.md): D = (1-q)/(12q), isotropic second moment.
**Two errors in this registration.** (1) "The d-d correlation is exactly one tag's law" is wrong: it holds for
d - (p^2/q) b; the raw correlation also has a free-flying b term. (2) The isotropy bar 0.2 is wrong: an isotropic Gaussian
gives <x^4+y^4+z^4>/<r^4> = 9/15 = 0.6.
**Validation of the simulator only, not new evidence** (3,000 tags, t = 1,000 to 3,000): D measured / exact:
q = .36: .1512 / .1481; q = .75: .02743 / .02778; q = .96: .00346 / .00347; isotropy .603, .603, .589.
Controls before that: tag rule = sector_map (0/144), q = 0 ballistic, q = 1 bounded.
