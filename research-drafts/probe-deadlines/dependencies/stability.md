# When a shared polynomial sensor embeds every state

A finite criterion for stable nonlinear observation, 13 December 2026. No conjectural inputs.

## 1. Experiment and objective

Fix a nonempty compact smooth semialgebraic manifold $X\subset\mathbb R^n$ of dimension $t\ge1$ without boundary. Take smooth semialgebraic block maps $v_i:X\to\mathbb R^m$ for $1\le i\le N$. For example, $v_i$ could be partial observations after an irregular list of times under known dynamics. Maps may coincide at some or all states. Use the same real polynomial $P$ of total degree at most $d$ in every block. Write $V_d$ for this coefficient space, $D$ for its dimension and

$$
Y_P(x)=(P(v_1(x)),\ldots,P(v_N(x))),\qquad
\mu(P)=\inf_{p\ne q}\frac{\|Y_P(p)-Y_P(q)\|_2}{\|p-q\|_2}.
$$

We ask whether $\mu(P)>0$ for almost every calibration, and how many independent constraints on calibration coefficients failure imposes. The upper Lipschitz bound is automatic by compactness and smoothness. This is an **all-state** question. The algebraic generic-state criterion in [blocks.md](blocks.md) allows exceptional states and does not suffice.

The two tests below are finite for fixed data. All derivatives are of the original block maps, taken along explicitly indicated strata. In particular there is no periodic point hypothesis and no choice of an unobservable latent state outside $X$. For rational semialgebraic descriptions one can compute the tests in principle by semialgebraic stratification and real quantifier elimination. We make no efficient runtime claim.

## 2. The two tests

**Secants.** Stratify the ordered pairs $p\ne q$ by the equality pattern of the $2N$ block values at them, splitting each pattern into finitely many smooth semialgebraic strata $S$. At such a stratum form a graph whose vertices are the distinct block values $z_j$, and whose edge $i$ joins $v_i(p)$ to $v_i(q)$. Discard loops and vertices incident only to loops. Let $B$ be the incidence matrix with rows indexed by edges and columns by vertices, one $+1$ and one $-1$ per row. Put

$$
r=\operatorname{rank} B=\#\text{vertices}-\#\text{components}.
$$

At $s=(p,q)\in S$, each vertex label is the smooth function $z_j:S\to\mathbb R^m$ evaluated there. Let $U_j\subset T_s^*S$ be the span of its component differentials. Compute the largest size of a subset $J$ of vertices such that

* $J$ omits at least one vertex per connected component,
* $\dim\sum_{j\in A} U_j\ge |A|$ for every $A\subset J$.

Let $h$ be the maximum of this size over the stratum. These are respectively independence of columns of $B$ and existence of independent representatives from $U_j$ by linear Rado (a proof is in §3 of [blocks.md](blocks.md)). They are also two linear matroid tests after a generic choice of representatives. The number assigned to $S$ is $r-h$.

**Tangents.** Use the unit tangent bundle $\{(p,u):p\in X,\ u\in T_pX,\ \|u\|_2=1\}$. Group the indices by equal block value $z_j=v_i(p)$. In group $j$ form the span $W_j$ of all velocity vectors $dv_i(p)u$. Stratify smoothly by the equality pattern and the choice of a basis $w_{j1},\ldots,w_{jr_j}$ from these columns, using a fixed first independent choice. Discard groups of rank zero. On each stratum $S$ put $r=\sum_j r_j$. At $s\in S$, choose independently for every group a covector $\gamma_j$ annihilating $W_j$ and a symmetric bilinear form $H_j$ on $\mathbb R^m$. Compute the rank of this list of covectors on $T_sS$:

$$
\gamma_j\,dw_{jk} + H_j(w_{jk},dz_j),\qquad
1\le k\le r_j.
$$

Let $h$ be the maximum rank over these choices and $s\in S$. Again assign $r-h$ to $S$. Empty ranks are zero, so a stratum on which every test is vacuous forces failure. Smooth semialgebraic strata suffice throughout, with no requirement of connectedness.

**Theorem.** For $d\ge8t-1$, almost every calibration has $\mu(P)>0$ if and only if every stratum in both tests has $r-h>0$. For this decision one may ignore secant ranks above $2t$ and tangent ranks above $2t-1$. If $d\ge4N-1$, the real codimension in $V_d$ of the closed bad set $\mathcal B=\{P:\mu(P)=0\}$ is exactly

$$
c=\min_{S}(r(S)-h(S))
$$

over **all** the strata, with no rank cutoffs. In this second range the almost-everywhere criterion holds even if $d<8t-1$. A codimension of zero means an open set of bad calibrations. Other open sets can still be good.

The degree for deciding almost-everywhere stability is thus bounded independently of the number of samples, ambient variables, algebraic degrees of the dynamics, and exponents of the time samples. The matrices in the tests, of course, depend on the actual dynamics.

## 3. Proof

Failure is exactly a secant collision or a nonzero tangent annihilated by the observation derivative. For a sequence of secants with ratios tending to zero, extract convergent endpoints. Distinct limits give a collision. At a common limit extract a convergent normalized chord as well. Smooth local coordinates give a unit tangent limit with zero image. Conversely every nonzero tangent direction is realized to first order by a curve. The bad set is closed since $\mu$ is Lipschitz in the coefficients: apply the uniform upper Lipschitz bound separately to the finitely many monomial readings. It is semialgebraic by the two failure conditions.

We will prescribe jets independently at $b$ distinct points in $\mathbb R^m$. All jets through order $k$ can be prescribed at degree $(k+1)b-1$. For a chosen point multiply affine factors vanishing at each of the other points but nonzero there, raising each to power $k+1$. Multiply the product by the Taylor polynomial through order $k$ of the desired jet divided by that product at the chosen point. Sum over the points.

At a secant stratum the equations in $P$ are

$$
B(P(z_j))_j=0.
$$

Keep $r$ independent rows. When value interpolation is available the incidence over $S$ is a smooth vector subbundle of $S\times V_d$ with fibers of dimension $D-r$. At an incident calibration let $A$ be the derivative of the retained equations in $s$ holding $P$ fixed. Then the rank of the projection of the incidence to $V_d$ is $D-r+\operatorname{rank}A$: a coefficient increment is possible exactly when its constraint increment belongs to the image of $A$. The dimension of the projected semialgebraic set is the maximum of these ranks. Indeed a nonzero derivative minor gives the lower bound by local projection, and a larger smooth image dimension would contradict Sard's theorem after projecting onto a coordinate subspace of that larger dimension. This argument uses smoothness of the strata and the vector bundle.

With first jets available, prescribe zero values and arbitrary gradients at the vertices. Thus $A$ is the retained incidence matrix times a matrix with independent row choices in $U_j$. Its maximum rank is the secant $h$ after maximizing over $S$. For necessity expand a nonzero minor by Cauchy–Binet. Some term uses independent incidence columns and independent covectors at the same index set. For sufficiency take such representatives and set all unused rows to zero. The only column dependencies of the full incidence matrix are the constant vectors on components, and keeping a row basis preserves that kernel. This proves the asserted secant contribution to codimension.

At a tangent stratum the equations are

$$
dP(z_j)w_{jk}=0 .
$$

First jets give $r$ independent constraints and the same vector bundle computation. Differentiation along the stratum gives exactly the covectors in the tangent test with $\gamma_j=dP(z_j)$ and $H_j=d^2P(z_j)$. Every indicated choice occurs if second jets can be prescribed. This proves the tangent contribution. The dimension of the finite union is the largest dimension of its members.

For $d\ge4N-1$ both interpolations are available since there are at most $2N$ secant vertices and $N$ tangent groups. For the dimension-only bound a secant graph of rank $r$ has at most $2r$ nontrivial vertices. At $r\le 2t$ first jets therefore require at most $8t-1$. At larger rank keep just $2t+1$ independent edges. At most $4t+2$ vertices are needed and value interpolation costs at most $4t+1\le8t-1$. These independent constraints already exceed the dimension of $S$, so the incidence image is null. For tangent rank $r\le2t-1$ there are at most $r$ active groups, and second jets require at most $3r-1$. For higher rank retain $2t$ independent constraints and use first jets at at most $2t$ points. Again their number exceeds the dimension of $S$. This proves the theorem.

## 4. Exact delay criterion for a fixed transformation

Let $T:X\to X$ be a smooth semialgebraic diffeomorphism, let $n_1,\ldots,n_N$ be any fixed integers, and use blocks $v_i(p)=T^{n_i}p$ in the ambient coordinates of $X$. The scalar sensor is a polynomial on the ambient space. At $p$ group the visits by equality of the visited sites. Write $a(p)$ for the number of distinct sites and $j(i)$ for the site of visit $i$. At these sites use one arbitrary ambient covector $g_j$ per **distinct** site, and form the matrix on $T_pX$ with rows

$$
g_{j(i)}\,dT^{n_i}(p).
$$

Let $\beta(p)$ be the real codimension of the set of covector tuples where this matrix has rank less than $t$. It is zero if every tuple fails. This is a finite algebraic calculation on the derivative data, using real dimension. The bad fiber contains the zero tuple. Site patterns and all dimension level sets below are semialgebraic. Give the empty set dimension $-\infty$.

**Theorem (arbitrary delays).** For $d\ge8t-1$ a polynomial calibration gives a bi-Lipschitz embedding for almost every coefficient vector if and only if both conditions hold:

$$
\begin{aligned}
 2\dim\{p:a(p)=a\} &< a &&\text{for every }a,\\
 \dim\{p:\beta(p)=j\}&<j &&\text{for every }j .
\end{aligned}
$$

The first condition alone characterizes almost-sure injectivity. The second alone characterizes almost-sure immersion. Neither condition asks the distinct eigenvalue question for a presumed generic transformation. Both tests apply to the specified transformation, including resonances and continuous sets of periodic points.

**Proof of the first criterion.** Stratify $X$ by the visit partition. For a pair of strata of dimensions $s_1,s_2$ with $a_1,a_2$ sites, disjoint visit sets give a bipartite graph in which every vertex is incident to an edge. Its incidence rank is at least $\max(a_1,a_2)$, since either side alone indexes independent columns. Under the first inequalities this exceeds $s_1+s_2$. A shared site forces $q=T^{n_i-n_j}p$ for some pair of indices, so intersecting visit sets occur on strata of dimension at most $\min(s_1,s_2)$. No edge is a loop for $p\ne q$ by invertibility. Every component has at least two vertices, so the rank is at least $\max(a_1,a_2)/2$, again strictly more than the dimension. The secant test proves sufficiency.

For necessity suppose $a\le2s$ on a stratum of dimension $s$. Here $s>0$. Take disjoint visit sets from two points in this same stratum. These pairs contain a nonempty open subset of the product because the forbidden partners of any point are finite. Their graph is a matching of size $a$ after removing duplicate edges. Each vertex map on its own factor is an immersion. Choose one end per matched edge with at most $s$ ends on each side. Independent covectors on the two factors can be chosen at those ends, so $h=a=r$. This gives an open set of bad calibrations.

**Proof of the second criterion.** First consider strata on which $a\le 2t-1$. On a fixed pattern, form the semialgebraic set of pairs $(p,g)$ of states and bad covector tuples. Stratify it smoothly with constant rank projection to the base. On a stratum let $s$ be that projection rank and $c$ the codimension of its vertical tangent space in the full covector fiber. Write $V$ for this vertical tangent space. Its base tangent image is a space $U\subset T_pX$ of dimension $s$. The stratum dimension is $s+am-c$.

The maximum of $s-c$ over these strata equals the maximum of $\dim\{p:\beta(p)=j\}-j$ on this pattern. Indeed the locus of $p$ whose fiber codimension is at most $j$ is the union of images of strata with $c\le j$, by the constant rank theorem and finite stratification. Taking dimensions gives the asserted equality.

Replace $g$ by the gradient tuple $(dP(z_j))_j$ at the sites. This evaluation is a submersion in coefficients by first-jet interpolation. Pulling back the bad stratum to $(p,P)$ gives dimension $D+s-c$, proving nullity if $s<c$. Conversely let $s\ge c$. We show that at some incident point the pulled-back stratum projects submersively onto coefficient space. Fix a point $(p,g)$ of the stratum. Its tangent modulo $V$ is the graph of a linear map $A:U\to ((\mathbb R^m)^*)^a/V$. With gradients prescribed, the map in base directions of evaluation minus this tangent, reduced modulo $V$, is

$$
u\longmapsto (H_j(dz_j(u),\cdot))_j \bmod V - A(u),
$$

where the $H_j$ are the independently prescribable symmetric Hessians. This map can be made onto. For each nonzero element $w=(w_j)\in V^\perp$ of the dual quotient, its pairing with this map runs over all $U^*$ as the Hessians vary. Indeed some $w_j\ne0$, and symmetric bilinear forms contracted with a fixed nonzero vector give all covectors, while $dz_j|_U$ is injective. Failure for a fixed projective $w$ therefore imposes $s$ independent affine conditions on Hessians, and $[w]$ ranges in dimension $c-1<s$ when $c>0$. For $c=0$ surjectivity is automatic. With this choice any infinitesimal change of calibration can be compensated by a base displacement modulo $V$, proving submersivity. The required second jets cost at most $3a-1\le8t-1$.

It remains to consider $a\ge2t$. For each fixed unit tangent the derivative equations have at least $a$ independent constraints on the formal covectors since every site contributes a nonzero velocity. Union over a sphere of dimension $t-1$ gives $\beta(p)\ge a-t+1>t$. Thus the numerical test is automatic, as is nullity by the high-rank tangent argument in §3. This completes the proof.

### Examples

* If all visits are distinct at every point, the threshold for almost-sure stable embedding is exactly $N\ge2t+1$, by the two tests. Deleting arbitrary positions costs precisely one extra reading per erasure. Use an irrational rotation of the circle, or its product with identity coordinates on a torus, for examples with no periodic points. The rotation has a semialgebraic graph for fixed real rotation matrix.
* At a fixed point for consecutive delays, the derivative rows are $g,gA,\ldots,gA^{N-1}$ in tangent coordinates, where $A=dT(p)$. With $N\ge t$ the bad set has positive codimension exactly when the matrix has a cyclic covector, equivalently its minimal polynomial has degree $t$. A single Jordan block passes, but a scalar matrix in dimension greater than one does not. Irregular delays may require more: even for a diagonal matrix with distinct eigenvalues $a,-a$, sampling only at even times destroys cyclic observability.
* For a return with no linear twisting on the tangent space, all visits in a group give the same row after identifying tangent spaces. The bad fiber is the rank-deficient locus of $a$ arbitrary rows in dimension $t$. Its codimension is $\max(0,a-t+1)$, by the dimensions of matrix rank strata. Thus a positive-dimensional family of such returns has a condition determined jointly by its dimension and the ambient dimension.

## 5. Noise, erasures and corruptions at the embedding threshold

Assume now $T$ has no periodic point, take any $N$ distinct integer sampling times, and let $d\ge4N-1$. Choose the monomial coefficients of the one sensor independently from the standard Gaussian law. The constants below depend on the manifold, map, sampling times and calibration space. They are not uniform over arbitrarily close returns.

Delete $e$ known readings and allow $b$ unknown adversarial corruptions in those remaining. The uncorrupted readings suffer additional errors of absolute value at most $\epsilon$ each. Put $M=N-e-2b$ and suppose $M>2t$. Define the worst inverse modulus

$$
K(P)=\sup_{p\ne q}
 \frac{\|p-q\|_2}{\displaystyle\min_{|A|=M}\max_{i\in A}|Y_{P,i}(p)-Y_{P,i}(q)|}.
$$

Zero denominators give infinity. Let $E_P(\epsilon)$ be the infimum over deterministic estimators of the worst Euclidean state error, with the calibration, times, error budget and erased positions known, and the other errors unconstrained as above.

**Theorem (noise exponent).** Uniformly over calibrations one has

$$
 K(P)\le\sup_{\epsilon>0}\frac{E_P(\epsilon)}{\epsilon}\le 2K(P).
$$

For every sufficiently large $L$,

$$
\Pr\{ K(P)>L\}\asymp L^{-(M-2t)}.
$$

In particular positive moments of order $s$ of the amplification factor exist exactly for $s<M-2t$. At $M=2t+1$, one has almost sure stable recovery but **infinite mean amplification**. One more reading gives a finite mean. At $0<M\le2t$ the first condition of §4 fails on the full manifold for any retained subset of size $M$, so there is positive probability of infinite amplification.

**Proof.** Two states consistent with one received message have at least $M$ coordinates jointly good. Their difference is at most $2K(P)\epsilon$, and any feasible state can be returned. Conversely, given a pair and a minimizing $A$, erase any $e$ of the other indices and divide what remains of the complement into two sets of size $b$. On those two sets send respectively the first and the second state's exact readings. On $A$ send the midpoint. At error half the maximum discrepancy on $A$ either state is possible. If this error is zero the same holds at arbitrarily small positive errors. The triangle inequality and the supremum over pairs prove the comparison.

It suffices to prove the tail estimate for one fixed $A$ of cardinality $M$ and Euclidean norms on retained readings. Indeed maximum and Euclidean norms differ by at most $\sqrt M$, and there are finitely many choices, so a union bound and any one lower bound suffice. Write $\mu_A$ for the lower modulus of §1 on this subset.

Consider the matrices $R(p,q)$ taking the calibration coefficient vector to the retained differences divided by $\|p-q\|_2$. Their closure contains only such matrices and their unit tangent limits. Every one has row rank $M$. At distinct states with disjoint visits the graph is a matching. With shared visits one has $q=T^k p$ for nonzero $k$. Label the orbit by the integers using aperiodicity. The graph then consists of edges $n_i\to n_i+k$, a forest, so the value constraints are independent. At tangent limits all visited sites are distinct and each velocity is nonzero. Interpolation as in §3 gives the claimed rank. By compactness the smallest row singular value is uniformly positive.

The matrix family admits an $\epsilon$-net in operator norm of size $O(\epsilon^{-2t})$. Here is the local argument for the diagonal. Work in finitely many smooth charts $\varphi$ with compact smaller parameter boxes covering $X$. For close states write the pair as $\varphi(z)$ and $\varphi(z+ru)$ with $u$ a unit vector in $\mathbb R^t$ and $r\ge0$ small, using slightly enlarged charts. Divide numerator and denominator by $r$ first. The integral of the directional derivative along the segment gives smooth extensions of the divided differences to $r=0$, and the norm of the divided state difference is bounded below by immersion and compactness for small $r$. Thus the matrices are Lipschitz images of bounded parameter charts of dimension $t+(t-1)+1$. The region of separated pairs is even simpler by smoothness. This proves the net estimate.

For a random coefficient vector on the unit sphere the probability that any one of these matrices sends it into a ball of radius $2\epsilon$ is $O(\epsilon^M)$, by the uniform singular value and the bounded density near zero of projection onto an $M$-plane in $\mathbb R^D$ for $D>M$. If $\mu_A\le\epsilon$, some net matrix satisfies this bound on the image norm. A union bound gives $O(\epsilon^{M-2t})$. For a standard Gaussian use its independent radius and direction. The negative moment of the radius of order $M-2t$ is finite by $D>M-2t$, giving the same bound.

For the lower bound there are pairs with disjoint visits on an open subset of dimension $2t$. In the matching test take $t$ vertices from one side and $t$ from the other, from distinct edges. All site maps are immersions, giving $h=2t$. The bad set therefore contains a smooth patch of codimension $M-2t$: the coefficient projection of the corresponding incidence has rank $D-M+2t$ there, the dimension of that incidence. The constant rank theorem gives the patch. In a bounded coordinate neighborhood a tube of radius $c\epsilon$ around a smaller patch has Gaussian measure at least a positive multiple of $\epsilon^{M-2t}$, by local smooth coordinates and positivity of the density. By Lipschitz continuity in the coefficients and vanishing on the patch, $\mu_A<\epsilon$ throughout that tube for small enough $c>0$. This proves both bounds and the moment assertion by the tail integral. $\square$

The upper estimate uses no independence between delay readings. The randomness is in the common calibration, and all positions, corruptions and noise can be chosen after it is revealed. The moment conclusion concerns the largest amplification over all noise scales. At any single fixed positive noise level the diameter of a compact manifold bounds the state error.
