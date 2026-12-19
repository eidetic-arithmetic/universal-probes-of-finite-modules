# Lean formalization: directional inequalities

This standalone package checks four analytic ingredients of Proposition 3.2:

- `directional_holder_lower_bound`: the pointwise Hölder–Minkowski estimate;
- `cone_crossing_integral_eq_min`: existence of a crossing point, its minimizing
  property, and the exact integral formula up to a cutoff beyond the support;
- `crossing_point_unique`: uniqueness on the nonnegative half-line;
- `universal_probe_cone_bound`: the finite cone-sum estimate with nonnegative
  weights.

The pointwise and cone-sum estimates are inequalities for real data. They do
not relate those data to matrix rank. This package does not
check any of the full numbered claims in the manuscript.

To verify with Lean 4.36.0, Mathlib v4.36.0, and Python 3:

```sh
# From this folder with the pinned Mathlib cache available:
bash verify.sh
```

In the Math workspace, use the shared Mathlib cache described in
`../../AGENTS.md`. The original implementation is credited in
`../SOURCES.md`.
