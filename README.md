# How Much of a Finite Module Do Generic Probes Recover?

A self-contained commutative-algebra paper determining the sharp universal dimension recovered by $b$ generic linear functionals (and all their polynomial translates) on a finite-length quotient of $k[x_1,\dots,x_r]^a$ supported at the origin, together with a sharp universal Gorenstein quotient bound and quantitative rank descent over finite fields $\mathbb{F}_q$ (including $\mathbb{F}_2$).

Jason Gray. Assisted by OpenAI Astra and Anthropic Claude.

[Read the paper (PDF)](papers/universal-probes-of-finite-modules/Universal-Probes-of-Finite-Modules.pdf) · [LaTeX source](papers/universal-probes-of-finite-modules/Universal-Probes-of-Finite-Modules.tex) · [Proof audit](papers/universal-probes-of-finite-modules/PROOF-AUDIT.md)

## The results

Let $k$ be a field, $R = k[x_1, \dots, x_r]$ with $r \ge 2$, and $\mathfrak{m} = (x_1, \dots, x_r)$. Let $A$ be a finite-length quotient of $R^a$ ($a \ge 1$) supported at $\mathfrak{m}$ of length $n = \dim_k A \ge 1$. For a $b$-tuple of linear functionals $\lambda = (\lambda_1, \dots, \lambda_b) \in (A^*)^b$ ($b \ge 1$), set $h_A(\lambda) = \dim_k \sum_{j=1}^b R\lambda_j$ and write $h_A^{\mathrm{gen}}(b)$ for its generic value over $\bar{k}$. Put $L_a = a^{1/r} n^{1-1/r}$, $c_{a,b} = (1 + (a/b)^{1/(r-1)})^{1-r}$, and $C_r = 4 \cdot 2^{(r-1)/2}$.

- **Theorem 1.1 (Sharp universal recovery and finite-field descent).** Unconditionally, over every field $k$:
  1. *(Generic lower bound)* $h_A^{\mathrm{gen}}(b) \ge c_{a,b}\, n$.
  2. *(Finite-field expectation and tail)* Over $k = \mathbb{F}_q$ with $\lambda \in (A^*)^b$ uniform,
     $$0 \le h_A^{\mathrm{gen}}(b) - \mathbb{E} h_A(\lambda) \le \frac{C_r L_a}{q - 1}, \qquad \Pr\bigl(h_A^{\mathrm{gen}}(b) - h_A(\lambda) \ge t\, C_r L_a\bigr) \le (1 + q^{-1/2}) q^{-t/2} \quad (t \ge 0).$$
  3. *(Sharpness)* For every $n, a, b \ge 1$, there exists a monomial quotient $A$ of $R^a$ of length $n$ with $h_A^{\mathrm{gen}}(b) \le c_{a,b}\, n + O_r(L_a)$.
- **Corollary 1.2 (Large Gorenstein quotients).** Every finite local $k$-algebra $A$ with residue field $k$ of length $n \ge 1$ and embedding dimension at most $r \ge 2$ admits a Gorenstein quotient of length at least $2^{1-r} n$ over $\bar{k}$ (and over $k$ if $k$ is infinite), sharply. Over $\mathbb{F}_q$, a uniform random nonzero functional produces a Gorenstein quotient of expected length at least $2^{1-r} n - C_r n^{1-1/r} / (q - 1)$.
- **Theorem 5.1 (Quantitative rank descent for balanced pairings).** For any $y$-stable affine family of balanced pairings on finite-dimensional $\mathbb{F}_q$-spaces equipped with a single nilpotent operator $y$ of minimal colength $p > 0$, the rank deficit $X = h - \operatorname{rank} B$ obeys $\mathbb{E} X \le p/(q - 1)$ and $\Pr(X \ge pt) \le \frac{1 - q^{-1}}{1 - q^{s-1}} q^{-st}$ ($0 < s < 1$, $t \ge 0$).

The generic bound is proved by flat Gröbner specialization to a monomial module, flat dilation of every lattice cell into an $M^r$-cube grid, and cone-wise rescaling of the Macaulay Hankel pairing to separate angular sectors. Finite-field descent is proved by lifting balanced pairings to matrices over $k((z))$ and exposing power-series digits one degree at a time, combined with a log-convexity bound (and a Frobenius norm over $\mathbb{F}_4/\mathbb{F}_2$) to produce a small-colength nilpotent operator.

## Formalization status

The [Lean 4.36.0 package](Lean/README.md) checks the analytic core of Proposition 3.2: the pointwise Hölder–Minkowski inequality, the unique crossing point, its integral formula and minimizing property, and the finite cone-sum lower bound. It does not formalize Hankel rescaling, the passage to the full simplex, or the generic rank theorem. See [PROOF-AUDIT.md](papers/universal-probes-of-finite-modules/PROOF-AUDIT.md) for the claim-by-claim status.

| Paper result | Status |
| --- | --- |
| Lemma 2.1 — flat dilation reduction | Paper (`[W]`) |
| Lemma 3.1 and Corollary 3.3 — cone-wise Hankel rescaling and asymptotic agreement | Paper (`[W]`) |
| Proposition 3.2 — directional lower bound | Lean checks the analytic ingredients; full statement is paper only |
| Theorem 1.1(i) — generic lower bound $h_A^{\mathrm{gen}}(b) \ge c_{a,b} n$ | Paper (`[W]`) |
| Theorem 1.1(iii) — explicit monomial sharpness up to $O_r(L_a)$ | Paper (`[W]`) |
| Theorem 5.1 — quantitative rank descent for $y$-stable balanced pairings over $\mathbb{F}_q$ | Paper (`[W]`) |
| Lemma 6.1 — existence of a small-colength nilpotent operator (including $\mathbb{F}_2$) | Paper (`[W]`) |
| Theorem 1.1(ii) and Corollary 1.2 — finite-field expectation, tail, and large Gorenstein quotients | Paper (`[W]`) |

## Build the manuscript

```sh
cd papers/universal-probes-of-finite-modules
pdflatex -interaction=nonstopmode -halt-on-error Universal-Probes-of-Finite-Modules.tex
pdflatex -interaction=nonstopmode -halt-on-error Universal-Probes-of-Finite-Modules.tex
pdflatex -interaction=nonstopmode -halt-on-error Universal-Probes-of-Finite-Modules.tex
```

## Research drafts

- [How soon can universal probes see?](research-drafts/probe-deadlines/README.md): sharp observation deadlines over arbitrary fields and operations, one tuple achieving every universal deadline simultaneously, exact unequal-window formula for a single operator, and finite-field incompatible maxima and exact-date obstructions. Written draft dated December 26 with fresh exact finite-field checks and bounded scope; no new Lean theorem.

## License

Code and Lean formalization are distributed under the [MIT License](LICENSE). The manuscript (PDF and LaTeX source) is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Part of the Eidetic Arithmetic release program.

## Additional dated research continuation(s) — 26 December 2026 UTC

- [Flexible word slots](research-drafts/probe-deadlines/flexible-slots-2026-12-26/README.md): sharpened word-budget extension, balanced field-dependent range h≤(q+2)b+2, and two arbitrary-length sufficient tests. Two exact finite scripts passed for the earlier edition; the new written proofs are not independently audited.

- [Gaussian noise when a probe is reused](research-drafts/probe-deadlines/noise-on-a-chain-2026-12-26/README.md): sharp small-ball powers for all fixed linear operations using all necessary powers, including a logarithmic exception with one short chain. Research draft with all 110 exact rotation/covariance cases and 8,192 exponent checks.
