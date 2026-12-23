# Blocking theorem for the current step rule (capacity-scatter48)

Scope: `sector_map` on prepared Boolean states. Not arbitrary Engine (a,b,r) states, not other rules.

## Statement
For a central pair {g, zg} and site s let n = b + d, where b = OR and d = AND of the two bits. F = free transport.

**Theorem.** For every state and every time, b_t = F^t b_0.
Proof: a quartet is two central pairs (one at s, one at a neighbour). If it has weight 0, 1 or 4, or weight 2,
the gated shift moves the pair-occupancies exactly as the free shift does. If it has weight 3 the bits are held,
but then both pairs are occupied, so both b stay 1, which the free shift also gives. F permutes pairs, and the relabel
g -> g*ONSITE commutes with z, so it maps pairs to pairs too. So
induction over stages and updates finishes. (Reviewed earlier; rechecked below.)

## Consequences (proved)
1. **M = sum over sites and pairs of v_g b is conserved** (v_g = R_g(1,1,1)), and so is the whole-lattice number of
   occupied pairs on each body diagonal. No momentum passes between pair carriers. (Local b counts are not
   conserved: they just move freely.)
2. **Total bit momentum P is not conserved**, and all of its change is in d: Delta P = Delta(sum v d).
   So "there is no momentum exchange at all" would be false. The true statement is (1) plus this.
3. **A difference visible in b is never delayed** (proved). A difference in b moves by F on every background.
4. **No common delay** (theorem plus one measurement, not a pure proof). D4 found a probe with identical b and a
   nonzero delay in d. If a b reading and that d centroid are both accepted as probes, the delays disagree, so
   they are not one metric. This assumes the centroid of a scattered d cloud counts as a delay. Note that the raw-bit
   reading of probe A is not zero (it also changes d); only its b reading is.

## What this explains
| Finding | Explained? |
|---|---|
| F4 support equals free support | **Yes, and stronger**: every state, every L, every t (a site is occupied iff some b = 1) |
| F5 reconcentration from the 7-box | Partly: wrap explains the return at 21 (b period 3L), not the values 32/49/85 |
| F10 momentum proxy fails | Partly: it says where P changes (d); the change itself comes from the explicit collision |
| F9 causal contrast is real | Partly: the E03 sources are in different pairs, so the b contrast is zero and all of it is in d. Its size (2) is not derived |
| F12 period 7560 vs 42 | Partly: the full period must be a multiple of the period of b_0. 7560 is not derived |
| F8 no population effect on concentration | Partly: only d can carry an effect. That it averages out is empirical |
| F13 no relaxation above baseline | Partly: the b part never relaxes. The d part is not covered |
| F6 paired burst never blocks | **Yes**: if both members of every pair are equal, quartets have weight 0, 2 or 4, never 3, and the state stays paired |
| F7 comparison rows reproduce | No (reproduction fact) |
| F11 arithmetic inert | No |

## Tie to the failed items
- D4: consequences 3 and 4.
- D3: in a full background b = 1 everywhere, so the hole is invisible in b; it lives in d. Why it rests and cannot
  be pushed is a property of the gate, not of this theorem.
- G1b: b is exactly ballistic; the measured diffusion (p = 0.2, 0.5) is in d. Diffusion is not proved here.

## Check
`experiments/thm_blocking_check.py`: 1140 random updates, L = 3,4,5,7: b not free 0, support differs from free 0,
Delta P not carried by d 0 (P changed in 1076 updates).

## Not covered
This does not forbid waves, masses or a metric built from d, or under another rule. It only says they cannot be
seen in b, and that no all-probe geometry can depend on the background.

## Review (one reviewer)
Theorem holds (weight 2 and 3, relabel, L >= 3). The first version overclaimed consequence 1 and the F5, F6, F10
rows and called the metric point proved; fixed above. Not checked: D4 at p=0.7, the 7560 period, F8/F13 reruns.
