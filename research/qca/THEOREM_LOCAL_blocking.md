# Blocking theorem for the current step rule (capacity-scatter48)

Scope: `sector_map` on prepared Boolean states. Not arbitrary Engine (a,b,r) states, not other rules.

## Statement
For a central pair {g, zg} and site s let n = b + d, where b = OR and d = AND of the two bits. F = free transport.

**Theorem.** For every state and every time, b_t = F^t b_0.
Proof: a quartet is two central pairs (one at s, one at a neighbour). If it has weight 0, 1 or 4, or weight 2,
the gated shift moves the pair-occupancies exactly as the free shift does. If it has weight 3 the bits are held,
but then both pairs are occupied, so both b stay 1, which the free shift also gives. F permutes pairs, so
induction over stages and updates finishes. (Reviewed earlier; rechecked below.)

## Consequences (proved)
1. **M is conserved**, and so is every quantity built from b alone, per diagonal. No momentum passes between pair
   carriers.
2. **Total bit momentum P is not conserved**, and all of its change is in d: Delta P = Delta(sum v d).
   So "there is no momentum exchange at all" would be false. The true statement is (1) plus this.
3. **No universal background-dependent delay.** A difference visible in b moves by F on every background, so its
   delay is zero. A geometry common to all probes must therefore give zero delay to every probe. D4 measured a
   nonzero delay for a probe that differs in d. So the delays are not a common metric.

## What this explains
| Finding | Explained? |
|---|---|
| F4 support equals free support | **Yes, and stronger**: every state, every L, every t (a site is occupied iff some b = 1) |
| F5 reconcentration from the 7-box | Yes, through F4: free transport wraps after 3L |
| F10 momentum proxy fails | **Yes**: the violation is Delta(sum v d) |
| F9 causal contrast is real | Partly: the b part of the contrast is zero, so all of it is in d. Its size (2) is not derived |
| F12 period 7560 vs 42 | Partly: the full period must be a multiple of the period of b_0. 7560 is not derived |
| F8 no population effect on concentration | Partly: only d can carry an effect. That it averages out is empirical |
| F13 no relaxation above baseline | Partly: the b part never relaxes. The d part is not covered |
| F6 symmetric burst never blocks | No |
| F7 comparison rows reproduce | No (reproduction fact) |
| F11 arithmetic inert | No |

## Tie to the failed items
- D4: consequence 3.
- D3: in a full background b = 1 everywhere, so the hole is invisible in b; it lives in d. Why it rests and cannot
  be pushed is a property of the gate, not of this theorem.
- G1b: b is exactly ballistic; the measured diffusion (p = 0.2, 0.5) is in d. Diffusion is not proved here.

## Check
`experiments/thm_blocking_check.py`: 1140 random updates, L = 3,4,5,7: b not free 0, support differs from free 0,
Delta P not carried by d 0 (P changed in 1076 updates).

## Not covered
This does not forbid waves, masses or a metric built from d, or under another rule. It only says they cannot be
seen in b, and that no all-probe geometry can depend on the background.
