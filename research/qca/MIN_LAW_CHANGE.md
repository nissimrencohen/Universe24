# Smallest law change each open row needs, as far as the proofs say. 2026-12-25. Analytic; no new runs
**Read "necessary" narrowly:** a theorem shows the row stays narrowed unless that theorem is broken. Breaking it is not
shown to close any row. Every changed law is a different law from Universe24. Degrees: experiments/law_degrees.py.

## The theorems and what each rests on
| | theorem (installed law, Boolean states) | rests on | smallest way to break it | inside the contract? |
| --- | --- | --- | --- | --- |
| T1 | pair occupancy flies freely (so: no delay, expansion parabola, load within 1/2..2) | the gate never holds or creates an occupied pair pattern | hold the opposite pair (2 of 16 words): 16 quartet gates, degree 3 | **yes** |
| T2/T3 | no two-way mutual action (no set bound by interaction) | 4-slot gate + number conservation + covariance (any onsite turn) | a block of 8 or more slots; or drop number or covariance | **not shown**: the 96 8-slot swaps that remove all autonomy have **degree 7** |
| T5 | lone pairs move only on the 8 body diagonals, 1/sqrt3 | the lone-carrier law | change free motion or add velocities | no (changes the basic transport) |
| T6 | CHSH <= 2 | determinism, locality, independent settings | give up one of these | no gate change does it |

Under the 16 gates that break T1 some variable is still autonomous (full pairs never move, or half pairs fly freely), so
the same kind of theorem returns for that variable. Searches of these 16 (G1-G3) found resting bound sets and no moving one.

## Ranked by closeness to Universe24
| rank | change | rows it could reopen | what is already known | what is still missing |
| --- | --- | --- | --- | --- |
| 1 | quartet gate holding the opposite pair (degree 3, same support, number, covariance, reversibility, lone motion) | expansion, pair-signal delay (metric), load balancing | breaks T1; G1: a resting pair; G2: no moving set found | any dynamics of scale or delay; probes that agree |
| 2 | wider block, degree <= 3 both ways, number + covariance kept | bodies, clocks, species | **Closed for one edge partition:** no two-way positional binding, 8 or 16 slots (PREREG_deg3 Deg-4, reviewed) | two stages on the two edge partitions: null for three carriers in registered starts (PREREG_deg5, reviewed); open: 4+ carriers, 3+ stages, other block sizes, non-block laws, degree > 3 |
| 3 | degree 5, one-end rule (PC, PREREG_LOCAL_mindegree) | momentum, hence a sound-like mode | momentum exchanged; transport viscous; degree 3 not found up to 16 bits (14 done) | a propagating wave; breaks the degree cap |
| 4 | more velocities than 8 diagonals (new lone-carrier law) | Lorentz-like isotropy beyond second order | with only body diagonals <v_x^4> = <v_x^2 v_y^2>, not the 3:1 isotropy needs | a different channel set |
| 5 | non-locality, randomness, or setting dependence | Bell, Born rule | no local deterministic rule helps under independent settings | outside the contract |
| - | Einstein constraints | GR row | needs T1 broken and a momentum (ranks 1 and 3) plus a metric and source account | not reduced to a gate change |

**The one analytic question that decides the nearest route for bodies and clocks:** is there a number-conserving,
covariant, reversible gate of degree <= 3 on a block of 8 or 16 slots with no autonomous pair variable? A "no" proof would
say the contract itself rules out bound bodies.
