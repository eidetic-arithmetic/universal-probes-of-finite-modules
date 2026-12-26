# Flexible word slots and extending a probe

**Research draft, Jason Gray and collaborators (assisted by OpenAI Astra, Sol and Luna where attributed in the original manuscripts).** First public archival release: 26 December 2026 UTC. Updated draft: 26 December 2026 UTC. Source snapshot `1c17c31dc86d8bd8aa60877ddbe7d28ecd139631`. The original source dates and attribution remain unchanged.

- [Flexible slots](Flexible-slots.md) and earlier lifting proof: 26 December 02:20:52 UTC, [`bf4042cb90`](https://github.com/Jason1649/Math/commit/bf4042cb90052c321b69251cf1b2de468dca2d96).
- [Extended lifting proofs](Additional-lifts.txt) and [updated guide](Lifting-slots.md): 26 December 03:08:36 UTC, [`f08225251153890acf293d071c4b6f846a588b44`](https://github.com/Jason1649/Math/commit/f08225251153890acf293d071c4b6f846a588b44).
- [Previous exact edition](https://github.com/eidetic-arithmetic/universal-probes-of-finite-modules/tree/14e1e3b25108d66a504ff1a611408dc6a7ceebe1/research-drafts/probe-deadlines/flexible-slots-2026-12-26/) and [probe-deadline manuscript](../probe-deadlines.pdf).

## Results and boundaries

Require one actual word per deadline slot, not every word of bounded length. Over infinite fields or sufficiently large finite fields the determinant argument yields a balanced independent-reading basis. The extended small-field proof keeps old probes fixed, but allows the choices of their words to change. Over F_q, let each old feasible budget be at least L, the new budget; let m be the new eventual quotient dimension, and suppose the eventual dimension after adjoining the new probe is at least the sum of all budgets. The new probe may move by an element of the old eventual span. Then the sufficient bound improves to **L ≤ q + max(2,m)**, including **h ≤ (q+2)b+2** for balanced replacement budgets. With two probes there is no size restriction. Arbitrary operators need not commute.

Two additional sufficient tests remove a length cutoff under different assumptions: excess in the old deadline windows at most q−1; or an invariant filtration with independently feasible quotient groups and m + Σ min(d_i,q−1) ≥ L (d_i is quotient dimension minus group budget), with q instead of q−1 if the whole invariant splitting, including the new quotient, is supplied. Exact-date and frozen-word problems are not the same model. The general small-field case outside the sufficient tests remains open.

## Verification

Earlier two Python finite-field checkers passed from exact source, with the lifting replay covering 90,200 comparisons in 14,904 lifting problems; the unchanged checkers and original [receipt](VERIFICATION.md) are preserved. These tests predate the extended proofs and do not establish the new universal bounds. No fresh replay, new Lean, specialist proof audit, or PDF build for this note-only update is claimed. [Source identities](SOURCE-BLOBS.tsv) and [checksums](SHA256SUMS) record the source copies.
