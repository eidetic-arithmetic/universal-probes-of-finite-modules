# A shared nonlinear sensor and the exact field it recovers

Research draft, 13 December 2026. No conjectural input. This text treats exact algebraic identifiability at a generic state. All coefficient spaces include lower-order terms.

## 1. One calibration across all experiments

Let $X$ be an irreducible variety over an algebraically closed field $k$ of characteristic zero, with function field $L$ and dimension $t\ge 1$. There are $N$ available experiments. Experiment $i$ exposes a block $v_i\in L^m$, but the recorded number is only

$$
y_i=P(v_i)
$$

for **the same** polynomial $P$ at every experiment. The $v_i$ are distinct as rational maps. Repeated maps can be collapsed before applying the results. The maps can arise from a finite selection of times along a trajectory, different environmental interventions, or a system in which physical parameters are among the hidden coordinates. We assume the map descriptions and calibration $P$ are known. A target is recovered if it lies in $k(y_1,\ldots,y_N)$. This is exact rational reconstruction on some dense open, allowing arbitrary rational computations with constants in $k$.

For $I=\{1,\ldots,N\}$ and $S\subset I$, write

$$
F_S=k(v_i:i\in S),\quad r(S)=\operatorname{trdeg}_k F_S,\quad
g(S)=|S|-r(S).
$$

Let $C$ be the **least** maximizer of $g$ under inclusion and let $W=I\setminus C$. The least maximizer exists by supermodularity, since both intersection and union of maximizers are again maximizers. Indeed $r$ is the dimension of the sum of the subspaces of $\Omega_{L/k}$ spanned by the coordinate differentials of each block, by separability. The same definition is used for any available subfamily of $I$.

**Theorem 1.** For every fixed degree bound $d\ge 2t$, on a nonempty Zariski open set of calibrations,

$$
k(y_i:i\in C)=F_C,\qquad
k(y_i:i\in I)=F_C(y_j:j\in W)
$$

with the last $|W|$ readings algebraically independent over $F_C$. Moreover, for any prescribed finite list of targets in $L$, on a possibly smaller nonempty open, each target $f$ satisfies

$$
f\in k(y_i:i\in I)\quad\Longleftrightarrow\quad f\in F_C.
$$

All assertions can hold simultaneously for every retained subfamily. In particular rational calibrations exist. The finite list must be fixed before choosing a common open. The statement would be false with arbitrary targets depending on the calibration, since the extra readings themselves are recoverable.

**Corollary 2.** The generic recording recovers the entire state rationally if and only if $F_I=L$ and

$$
|I\setminus S|>t-r(S)\qquad(S\subsetneq I). \tag{1}
$$

Indeed these strict inequalities say that $I$ is its own least maximizer when $r(I)=t$. If $C\ne I$, then $r(I)-r(C)\ge|W|>0$, so some fixed state generator lies outside $F_C$. Apply the target criterion. In particular it is insufficient that the uncompressed record be invertible and that the scalar record have full differential rank. The latter permits finite ambiguities.

## 2. Compressing a family with strict inequalities

First assume $L=F_I$ and (1). The claim that the record recovers $L$ is immediate for dimension zero, including an empty index set. Work on a common open of $X$ where all maps are regular, their values pairwise distinct, and the morphisms given by each subtuple have fibers of dimension at most $t-r(S)$. Also the joint map is injective there by birationality. These are finitely many generic restrictions.

Fix a generic state $p$ and count partners $q$ over an algebraic closure of $k(p)$. The scalar readings of $p$ are pairwise distinct for generic $P$, so any partner with equal recordings can only have coincidences $v_i(q)=v_j(p)$ for $i=j$. Fix the set $S$ of these equalities and assume $S\ne I$. Write $h=t-r(S)$. The possible partners form a constructible family of dimension at most $h$. Choose $h+1$ indices outside $S$, possible by (1). We impose the $h+1$ linear tests on the calibration

$$
P(v_i(p))-P(v_i(q))=0 . \tag{2}
$$

For $h<t$ they are independent because the $2h+2$ points are distinct and univariate interpolation after a separating linear projection takes degree at most $2h+1$. For $h=t$ the same interpolation on any $t$ pairs gives rank at least $t$. We need one more independent test at a general partner.

**Lemma 3.** For $t+1$ distinct nonconstant block maps and two independent generic states, the $t+1$ differences are independent on polynomials of degree at most $2t$.

*Proof.* Choose a linear form $s$ such that $a_i=s(v_i)$ are pairwise distinct nonconstant functions. At the two points use $a_i(p),a_i(q)$, all distinct. Evaluations of polynomials of degree at most $2t$ on these $2t+2$ scalars have exactly one dependence up to proportionality. By Lagrange interpolation its coefficients are the reciprocals of the products of differences from the other points (take the leading coefficient in the degree-$2t+1$ interpolation formula). A dependence among the paired differences would require opposite coefficients in each pair. Cancelling the within-pair factor yields, with $A_i=a_i(p)$ and $B_i=a_i(q)$,

$$
\prod_{j\ne i}(A_i-A_j)(A_i-B_j)
=\prod_{j\ne i}(B_i-A_j)(B_i-B_j)
\qquad\text{for every }i.
$$

Identities on independent generic points hold on the product wherever regular. Differentiate in the second point and set $q=p$ on the smooth locus. Cancelling the common nonzero product, the variations of the $B_j$ for $j\ne i$ cancel. What remains is

$$
2\,da_i\sum_{j\ne i}(a_i-a_j)^{-1}=0 .
$$

Each differential is nonzero. Multiplying the resulting scalar equations by $a_i$ and adding gives $\binom{t+1}2=0$, impossible. The univariate polynomials used here are available as polynomials in $s$. $\square$

When $h=t$ all selected blocks are nonconstant since constants already match. The exceptional partners in Lemma 3 have dimension at most $t-1$. Thus in every case the dimension of partners in each rank stratum is strictly less than the number of independent linear tests there. Incidence with the calibration space therefore projects into a proper closed subset after taking closure, over the generic $p$. Equivalently the bad pairs $(p,P)$ are not dense. Hence for generic $P$ the recording is generically injective. In characteristic zero this gives birationality onto its image, by the generic fiber dimension theorem and separability.

For the original family now take the affine locus of the blocks in $C$. Its function field is $F_C$. For every proper $S\subset C$ we have $g(S)<g(C)$ by the choice of the least maximizer, exactly the strict inequalities with $t$ replaced by $r(C)$. This proves the first assertion of Theorem 1.

## 3. The remaining readings and the obstruction to recovery

By maximality of $g(C)$,

$$
r(C\cup T)-r(C)\ \ge\ |T|\qquad(T\subset W). \tag{3}
$$

These are the independent representative conditions for the block differential subspaces modulo the differentials of $F_C$. We recall the linear version of Rado's theorem. Generic choices of one vector from each of finitely many subspaces are independent if and only if every subfamily spans at least its cardinality. For sufficiency, if a nonempty proper subfamily has equality, first choose representatives inside that span and then in its quotient using induction and the same inequalities. Otherwise choose any nonzero vector from one subspace and quotient by its line. The strict inequalities on proper subfamilies give the induction hypothesis for the remaining spaces. The single-subspace case is immediate and independence is open.

Work over the geometric generic fiber of the map given by the $C$ blocks. On every component, (3) gives independent generic linear combinations of the differentials of the $W$ blocks at a general smooth point. Indeed after adjoining an algebraic closure of $F_C$ the ranks are unchanged on every geometric component. At its generic point we have an embedding of $L$ into the compositum with this algebraic extension, and all transcendence degrees over the base are preserved. This also follows by spreading separable differential rank tests from the generic fiber. Each $W$ block is nonconstant on each such component by (3).

Here is an interpolation device used twice below. Given finitely many distinct points in the block space, use a product of affine linear factors, one vanishing at each point. Choose its linear parts generically, so each factor misses all other points. The gradient of the product at any one of the points is the chosen linear part there times a nonzero scalar. Thus arbitrary generic gradient **directions** can be obtained simultaneously while all values are zero. This uses one degree per point.

Apply the device at the $|W|$ distinct block values of a general point in a fiber component. By (3) the restrictions of the resulting $dy_j$ are independent. Thus generic $P$ gives transcendence degree $|W|$ over $F_C$, proving the field statement. Equivalently the rank of any scalarized family is $|I|-\max_S g(S)$. The indices in $W$ are precisely its coloops, meaning removal decreases rank: after removing $i$ the maximum is unchanged exactly when there is a maximizing set avoiding $i$, equivalently $i\notin C$. Here one uses the rank just proved on every subfamily, intersecting finitely many nonempty opens.

We strengthen the remaining target assertion.

**Proposition 4.** Fix $f\in L$ and write $K_P=k(y_i:i\in I)$.

1. If $f$ is algebraic over $F_C$, its degree over $K_P$ is exactly $[F_C(f):F_C]$ for generic $P$.
2. If $f$ is transcendental over $F_C$, $W\ne\varnothing$ and $d\ge2t$, its degree over $K_P$ is at least $\lfloor d/|W|\rfloor$ for generic $P$, allowing infinity.

*Proof.* The first assertion follows by pure transcendence. For the second let $s=\lfloor d/|W|\rfloor\ge2$. Use independent general points $p_1,\ldots,p_s$ on the same component of the geometric generic fiber. All $s|W|$ block values from $W$ are distinct and the $s$ target values are distinct. This follows from nonconstancy on that component and distinctness at a generic point. By the interpolation device there is a polynomial of degree at most $d$ making every $W$ reading zero and giving full differential rank $|W|$ at each point along the fiber. Indeed the open conditions on directions can be met simultaneously by Rado's theorem.

Consider the incidence variety of $(P,p_1,\ldots,p_s)$ on the product of the fiber component with itself $s$ times, with equations

$$
P(v_i(p_j))=P(v_i(p_1))\qquad(i\in W,\ 2\le j\le s).
$$

Its Jacobian in the variables of $p_2,\ldots,p_s$ has full row rank at the constructed point by block diagonality. The same holds when projecting away all points except any one specified point, by re-basing the differences there. Consequently the incidence is smooth there, and the component through the point projects dominantly to each $(P,p_j)$ by the Jacobian criterion for smoothness. It meets the open requiring pairwise distinct target values.

For clarity, this dominance applies to **fixed generic calibrations**. Take the closure of the image of this component in the incidence over $k$, restoring the common $C$ coordinates as part of the states. It is irreducible, projects dominantly to each calibration-state product (the component in the generic fiber dominates the original $X$ over $k$), and retains distinct targets on a dense open. A general calibration fiber of this incidence can be reducible. To avoid choosing components after specialization, restrict first to the open smooth locus where all these projections are submersions. This open is nonempty by generic smoothness in characteristic zero and dominates the calibration space. Over every calibration in an open of its image there are thus tuples at which all projections to the individual states remain smooth after base change. The component through such a tuple dominates every state factor. Hence no dense open restriction on the individual states discards all such tuples.

If there were an algebraic identity for $f$ of degree less than $s$ over the recording field, restrict to a dense open with coefficients defined and nonzero leading coefficient. A tuple there as above would give $s$ distinct roots of the same nonzero polynomial, a contradiction. $\square$

When $W=\varnothing$ the field statement itself decides membership. Otherwise Proposition 4 gives the target claim of Theorem 1. In the scalar example $X=\mathbb A^1$, $v_1(x)=x$, $f=x$, the degree in part 2 is exactly $d$. The result quantifies an adverse effect of added sensor complexity. On a collection with insufficient redundancy, increasing the degree of a generic polynomial can increase the finite ambiguity even when every differential direction is observed.

## 4. Generic-state error correction

For an available index set $I$, now allowing repetitions, and a fixed nonconstant target tuple $f$, define $\Delta_f$ as follows. For each retained subset $A$ collapse repetitions, compute its least maximizer $C(A)$ and mark $A$ if $f$ is **not** contained in $F_{C(A)}$. Let

$$
\Delta_f=\min_{A\text{ marked}} |I\setminus A|.
$$

A nonconstant target ensures the empty subset is marked. Repetitions cost separately when deleted. For the full state use any finite tuple of field generators. This budget depends only on uncompressed data.

For generic $P$ there is a dense open on which the minimum Hamming distance between records of states with different targets is $\Delta_f$. No smaller nonempty open has a larger distance. Indeed any unmarked subset admits rational formulas for the target, and we can impose their domains simultaneously for the finitely many subsets. Conversely on any nonempty open, every marked subset admits two states with equal retained recordings and different targets. This follows from the field criterion and the joint-image argument of [the partial observation theorem](../exponential-support/partial.md), §1: if the target were constant on fibers on that open it would descend rationally, by separability.

Therefore with $e$ known erasures and $b$ arbitrary, unknown corruptions, exact recovery on a common generic open is possible precisely when

$$
e+2b<\Delta_f.
$$

For sufficiency two candidate states consistent with the remaining data up to $b$ errors differ on at most $e+2b$ coordinates. For necessity erase up to $e$ disagreements of a witnessing pair and split the remaining disagreements between them. For an algebraic decoder apply the reconstructed target formulas on every subrecord obtained by ignoring $b$ additional positions, retaining candidates certified by an admissible state matching all but $b$ available readings. The truth supplies one, and all give the same answer. This result allows errors depending on the calibration and the state; the generic open is fixed before the errors. The converse uses algebraically closed points. A real field can select branches unavailable to rational reconstruction.

On a compact real subset of the chosen open, a deterministic robustness statement follows as well. For each retained set missing at most $e+2b$ positions the target is a rational function of the subrecord with no pole on its compact image. Such a function is Lipschitz there, by bounded derivatives in a neighborhood for close pairs and the diameter bound for pairs bounded apart. Take the maximum constant over retained sets. If the uncorrupted values have additional absolute error at most $\epsilon$, any two feasible states in the compact set give targets within $2L_*\epsilon$, where $L_*$ is this maximum Lipschitz constant for maximum norms. This estimate requires a chosen compact set and has no uniform control as it approaches the excluded locus.

## 5. Consecutive delays and the sharp factor two

Let $T:X\dashrightarrow X$ be a dominant rational self-map. Write $\sigma$ for its injective pullback, and take $v_i=\sigma^i v$ for $0\le i<N$. Suppose the infinite block history generates a field of transcendence degree $t=\dim X$. For now suppose the $v_i$ are pairwise distinct as rational maps for $0\le i<2t$; then they are distinct on any interval of length $2t$. No assumption about each individual state having a long orbit is involved.

**Theorem 5.** For $N\ge 2t$ a generic shared calibration of degree bound $d\ge2t$ gives

$$
k(P(v),\ldots,P(\sigma^{N-1}v))=k(v,\ldots,\sigma^{N-1}v).
$$

For birational $T$ suppose additionally that all first $N$ block maps are distinct and that the first $a$ blocks generate the entire state field. For $N\ge\max\{(e+2b+2)t,(e+2b+1)a\}$ generic-state recovery tolerates $e$ known erasures and $b$ arbitrary corruptions. When $a=t$ the first bound alone suffices and is sharp uniformly, even for affine polynomial automorphisms and one observed coordinate.

*Proof.* To produce a basis of scalar differentials, work with the first $t$ blocks. The cumulative ranks $r_j$ of the first $j$ blocks have nonincreasing increments by stationarity and submodularity. Stationarity holds since $\sigma$ is injective. If an increment vanishes, no further rank can be gained. Thus $r_t=t$. We need more than that total rank to select one independent vector from each block.

When all blocks globally are distinct as maps, an infinite sequence of shifted block differential spaces has total rank $t$ on every tail by stationarity. Select $t$ distinct indices with independent representatives successively, using a fresh tail after each choice. One generic polynomial realizes independent differentials at those indices by the product interpolation device.

If any two maps coincide, injectivity of $\sigma$ gives periodicity from the start. On the first period of length $H\ge2t$ the rank function is invariant under cyclic translation. Hence the least maximizer of $g$ is translation-invariant, so empty or everything. Since $H-t>0$ it is everything. Theorem 1 gives scalar rank $t$ over the period for a generic polynomial.

In both cases the scalar history of a generic polynomial has nonincreasing rank increments, each at most one, so its first $t$ readings already have rank $t$. Every consecutive $t$ readings then have rank $t$ by stationarity. With two disjoint intact windows of length $t$ in a record, there is no coloop: removing one reading leaves a basis. If repetitions occur, choose the two windows from the first $2t$ distinct positions. Theorem 1 gives the first conclusion after collapsing any repeats.

For erasures and errors, delete at most $e+2b$ indices. Packing disjoint windows leaves two intact length-$t$ windows. If the block sequence has a finite period, these two windows may contain the same map positions after collapsing. The distinctness hypothesis in this part excludes this issue. Packing length-$a$ windows also leaves one intact. Its blocks generate $L$ because $T$ is birational. The no-coloop argument and §4 now apply.

For sharpness take $X=\mathbb A^t$, $T(x_1,\ldots,x_t)=(x_2,\ldots,x_t,x_1+1)$ and $v=x_1$. At length $(e+2b+2)t-1$ one coordinate is observed only $e+2b+1$ times. Deleting $e+2b$ of its readings leaves only a single polynomial of generic degree $d$ in that shifted coordinate. It cannot recover the coordinate rationally, since the others are independent variables. Section 4 proves the obstruction. $\square$

The bound concerns rational reconstruction, not uniform recovery on real points. For example a nonconstant real polynomial can be strictly increasing and still define a nontrivial algebraic field extension. The history's transcendence degree assumption alone cannot rule out hidden finite symmetries, hence the explicit field equality in the first part of the theorem.
