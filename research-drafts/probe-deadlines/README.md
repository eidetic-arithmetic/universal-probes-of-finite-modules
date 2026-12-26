# How soon can universal probes see?

**Research draft released 26 December 2026 (UTC).** Original proof checkpoint 26 December 2026, 00:06:06 UTC, `1aea3d1c85df14b7072ff3afcae0fc4f5c772f59` (sharp deadlines and finite-field profiles); continuation 00:14:05 UTC, `c0c5373aee096ff1101d08183bcf4fd07c1ecbe8` (one tuple for every deadline and exact-date counterexample). Source snapshot `5d4b23dea4b188169d942820a78c306b69c1e422`. This is a written mathematical draft, not a new Lean theorem or a revision of the published universal-probes paper.

[PDF](probe-deadlines.pdf) · [Exact TeX](probe-deadlines.tex) · [Verification](VERIFICATION.md) · [Source identities](SOURCE-BLOBS.tsv) · [Checksums](SHA256SUMS).

The model observes every word of length less than a window ℓ after each of b fixed probes on a finite-dimensional vector space, including the initial observation. Arbitrary branching and linear combinations of permitted observations are allowed; this is not a single physical trajectory.

- **Sharp deadlines:** if a tuple eventually sees h dimensions, it can be replaced by one with the very same eventual span and rank at least min(h,bℓ) **simultaneously at every equal deadline**, over every field, even for noncommuting operations. The replacement given an initial tuple uses polynomially many field operations and zero tests. This does not optimize the eventual span over all tuples.
- The manuscript gives the sharp universal bound for unequal windows, exact formula for a single operator through its invariant factors, and finite-field incidence/tail inequalities for delay loss. Combined with the [original universal-probes theorem](../../papers/universal-probes-of-finite-modules/Universal-Probes-of-Finite-Modules.pdf), it gives generic and finite-field degree-cutoff guarantees.
- Over a finite field, even a commutative local algebra can encode arbitrary finite deadline-loss matrices on the stated number of projective choices. Individual optimal profiles need not be simultaneously attainable. This is compatible with attaining the universal lower bound simultaneously.
- The same ranks determine adaptive linear recovery on the full space in the specified model. Restricting to one word per probe per date changes the problem: the independent-representative criterion and constructive cases do not eliminate the general obstruction. Exact lengths 0,1,2,3 for four probes can fail over F2 in dimension 16 even when the full branched window succeeds. Arbitrary later components with flexible slots are explicitly left as a different question.
- The cited older stability comparison [shared polynomial sensor](dependencies/stability.md) and its [generic-state precursor](dependencies/blocks.md) are preserved as exact written sources from the same snapshot; these are separate semialgebraic/algebraic models, not claims of universal nonlinear reconstruction.

Four supplied checkers freshly passed using the original source with only in-memory loading for imports. The result remains a research draft; no specialist independent proof audit, priority search, new Lean proof or fresh typeset rebuild is claimed.

## New continuation — 26 December 2026 UTC

[Flexible word slots](flexible-slots-2026-12-26/README.md): one actual word per slot, short-lift extensions keeping earlier probes fixed while their words can change, now with balanced budgets through h≤(q+2)b+2 and two arbitrary-length sufficient tests.

[Gaussian noise with reused probes](noise-on-a-chain-2026-12-26/README.md): sharp small-singular-value tail of fixed-operator full-window observation, separate from the exact observation deadline itself.
