# Verification receipt — 26 December 2026 UTC

**Scope of this prior replay:** the tests below were executed for the earlier edition, before the 03:08:36 UTC extended lifting arguments. Both checkers are unchanged. The new universal bounds in `Additional-lifts.txt` were not independently audited or freshly replayed.

Fresh checks ran from exact supplied source, loaded in memory because the execution environment is read-only. No files in the source were edited. Results below distinguish exact arithmetic assertions from numerical diagnostics in the original scripts. Additional scripts not listed here were preserved but not freshly run. No full specialist proof audit, new Lean replay, or new PDF build.

## flexible_words.py — exit 0

```text
Checked all 1093 sequences over F2 through T=6.
Checked all 7381 two-form binary sequences through T=4.
Checked all 585 sequences over F3 through T=3 and a case over F5.
Repeated zero dates at T=256: rank 1028, one later probe grade.
Uneven zero dates at T=240: rank 964, eight later probe grades.
Three-form example: flexible rank 16, zero successes among 840 bases in either control.
```

## lifting_words.py — exit 0

```text
Exhaustive: 90,200 direct comparisons, 14,904 lifts, 90,200 candidate probes, 32,656 candidates failing Rado, 37,608 actual word rows, 81 closures
Seeded F_2, old budgets (3,), L=3, m=0: 3 lifts
Seeded F_2, old budgets (3,), L=3, m=1: 3 lifts
Seeded F_2, old budgets (3, 3), L=3, m=0: 3 lifts
Seeded F_2, old budgets (4, 3), L=3, m=2: 3 lifts
Seeded F_2, old budgets (4,), L=4, m=2: 3 lifts
Seeded F_2, old budgets (5,), L=5, m=3: 3 lifts
Seeded F_2, old budgets (3,), L=3, m=3: 3 lifts
Seeded F_3, old budgets (2,), L=2, m=1: 3 lifts
Seeded: 24 lifts, 3,369 candidate probes, 35 candidates failing Rado, 177 actual word rows, 40 closures
Boundary cases: 4 binary cosets contain a probe stopping at L-1 and a full lift
Long binary window: 256 direct comparisons with zero excess
Fixed-center control: 1 of 3 new slots at the center, 3 after lifting
Short-window control: all 4 lifts stop after 2 of 3 new slots
Representative control: changing the old slot's word gives 4 independent readings
```
