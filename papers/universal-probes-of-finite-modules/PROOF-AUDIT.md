# Proof audit: How Much of a Finite Module Do Generic Probes Recover?

Numbers refer to the compiled paper `Universal-Probes-of-Finite-Modules.pdf`.

- **[L]** Checked in Lean 4.36.0. Applied only to the analytic statements listed explicitly below.
- **[C]** Cited classical theorem from external literature.
- **[W]** Written in the paper only.

## Claims

| Claim | Status | Notes on fidelity |
| --- | --- | --- |
| Lemma 2.1 (Flat dilation reduction) | [W] | Written proof using standard Gröbner deformation ([Eisenbud1995]) and $M^r$-cube grid dilation over $\bar{k}[t]$. |
| Lemma 3.1 (Cone-wise Hankel rescaling) | [W] | Written proof via characteristic-free incidence-variety rank count and block-diagonal specialization. |
| Proposition 3.2 (Directional lower bound) | [W] full statement; [L] analytic ingredients | Lean checks the pointwise Hölder–Minkowski inequality, the unique crossing point, its integral formula and minimizing property, and the finite weighted cone sum. The Hankel-rank comparison and limit are written proofs only. |
| Corollary 3.3 (Asymptotic component agreement) | [W] | Written proof from the equality conditions of Proposition 3.2. |
| Theorem 1.1(i) (Generic lower bound $h_A^{\mathrm{gen}}(b) \ge c_{a,b} n$) | [W] | Written proof combining Lemma 2.1 and Proposition 3.2. |
| Theorem 1.1(iii) (Sharpness up to $O_r(L_a)$) | [W] | Written proof via explicit truncated polynomial quotient with pure $x_1$-power tail (§4). |
| Theorem 5.1 (Quantitative rank descent for balanced pairings) | [W] | Written proof via $k[[z]]/k((z))$ Smith normal form valuation lift, digit-by-digit exposure, and exponential-moment induction. |
| Lemma 6.1 (Existence of a small-colength nilpotent operator) | [W] | Written proof via log-convexity $p_i^2 \le 2 p_{i-1} p_{i+1}$, Theorem 5.1 for $q \ge 3$, and Frobenius norm over $\mathbb{F}_4/\mathbb{F}_2$. |
| Theorem 1.1(ii) (Finite-field expectation and tail bound) | [W] | Written proof applying Theorem 5.1 to the operator from Lemma 6.1. |
| Corollary 1.2 (Large Gorenstein quotients) | [W] | Written proof specializing Theorem 1.1 to $a = b = 1$ via Macaulay duality ([Macaulay1916], [IarrobinoKanev1999], [BrunsHerzog1993]). |
