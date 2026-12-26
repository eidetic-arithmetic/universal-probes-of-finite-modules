# What is the price of using the same probe again?

[The histories](studies/README.md) · [Where the question came from](README.md#when-an-isolated-program-acquires-a-neighbour) · [Observation deadlines](https://github.com/Jason1649/Math/blob/7a4ff96b9e8f3f4133b919730eea15cc6228f014/research/local-algebras/probe-deadlines.tex#L58-L108)

Take a chain of two cells. Read $a x+b y$. Move the second cell to the first and clear the second. Read again. Except when $a=0$ these two numbers determine the two entries. If each number is wrong by at most one, how large an error in the answer must we be prepared to accept?

The inverse contains $-b/a^2$. For independent standard real Gaussian coefficients the probability of amplifying the error by more than $R$ has order $R^{-1/2}$. One small coefficient has been charged twice. With a second independent probe, still reused, the exponent becomes $3/2$. But change the input by adding a third cell, one that clears on the first move. Two probes still identify almost surely. The exponent falls to one and a logarithm appears.

This question came out of the meeting of two proofs. In [the sensor argument](https://github.com/Jason1649/Math/blob/7a4ff96b9e8f3f4133b919730eea15cc6228f014/research/dynamical-recovery/stability.md#L123-L162) there are many possible pairs of states. At each normalized difference, including the limiting tangents, every retained position imposes an independent equation on the calibration. In [the transfer to words of operators](https://github.com/Jason1649/Math/blob/7a4ff96b9e8f3f4133b919730eea15cc6228f014/research/local-algebras/probe-deadlines.tex#L566-L620), what counts is how far the direction can move. In a chain the first cell can go nowhere. Use that worst direction in the uniform bound and the estimate loses sight of the length of the chain. Yet on almost every direction all the equations are independent in the single-chain example.

Here we compute the missing probability. The answer concerns all directions at once and all readings up to the end of the chains. It involves the **shortest** chain, with an exception in the shape of the tail when just one chain has length one.

## The law

Let $F$ be the reals or the complex numbers, and $\beta$ its real dimension. Use independent standard Gaussian coordinates, circular in the complex case. Fix $r$ chains of lengths $n_1\ge\cdots\ge n_r=s\ge1$, $N=n_1$ and $h=\sum_j n_j$. On each chain let $J$ move cell $i$ to $i-1$, killing cell zero. Draw $b$ linear forms as the rows of $A\in F^{b\times h}$. Use this one draw for all $N$ readings, including the first. Put

$$
 T_A x=(A J^t x)_{0\le t<N},\qquad
 \mu(A)=\min_{\|x\|=1}\|T_A x\| .
$$

All norms are Euclidean, with the operator norm on maps unless specified. For $b<r$ some vector on the initial cells is invisible. For $b\ge r$ the initial columns of $A$ are independent almost surely. Reading backwards from the last nonzero level of the input gives injectivity.

**Theorem.** For $b\ge r$, as $\epsilon$ decreases to zero,

$$
 \Pr\{\mu(A)\le\epsilon\}
 \asymp
 \epsilon^{\beta(b-r+1/s)}
 \begin{cases}
 1+\log(1/\epsilon),&r\ge2,\quad n_{r-1}>n_r=1,\\
 1,&\text{otherwise}.
 \end{cases}
$$

Constants can depend on the fixed lengths, field and number of probes. The theorem and proof here arise from pursuing the comparison. No priority claim is intended.

Thus positive moments of the amplification $1/\mu$ of order $p$ are finite exactly for $p<\beta(b-r+1/s)$. Indeed integrate the tail against $pR^{p-1}$. With the calibration known, the least possible worst reconstruction error for readings of Euclidean error at most $\delta$ and unrestricted inputs is exactly $\delta/\mu$. The pseudoinverse achieves this, and opposite inputs on a least singular direction of length $\delta/\mu$ can both report zero.

Consider again a real chain of length two and a separate cell that disappears after one reading. With two probes the probability of amplification above $R$ is of order $(\log R)/R$. With three probes the order is $(\log R)/R^2$. Without the separate cell the corresponding powers are $3/2$ and $5/2$, with no logarithm. In particular, adding that single cell can destroy the finite mean even though all three entries can still be recovered exactly from noiseless data.

## What makes a bad calibration

Group the input by levels, zero-padding missing entries. Collect the $b$-component columns of $A$ at level $i$ in a matrix $A_i$, using zero columns at missing cells. Then

$$
 y_t=\sum_{i\ge0} A_i x_{i+t}.
$$

The sum terminates at $N-1-t$. This formula will also explain the extra logarithm.

**A lower bound from one nearly geometric input.** First use only levels $0,\ldots,s-1$ of every chain. At $s=1$ it is enough to put the last initial column within $\epsilon$ of the span of the other $r-1$. Conditional on the others, its orthogonal projection away from them is a standard Gaussian in $b-r+1$ dimensions over $F$. The resulting combination has a coefficient one, so normalization can only improve the bound.

For $s>1$ consider $P(z)=\sum_{i<s} A_i z^i$. Seek a vector $v(z)$ with last coordinate one killing the first $r-1$ rows. On a fixed neighborhood where the upper left block of $A_0$ is near identity and all coefficients are bounded, that solution exists with bounded norm and derivative for small $z$. The first $r-1$ equations are empty when $r=1$.

On row $r$ the equation becomes $a+f(z)=0$, with $a$ the last entry of that row of $A_0$. Restrict the other coefficients to a fixed small box around a model having the identity block, $(A_1)_{rr}=1$ and other entries zero. The map $-f$ is bi-Lipschitz on a fixed small ball because its derivative is uniformly near $-1$. Varying $a$ puts a root at some $|z|\le c\epsilon^{1/s}$ with probability at least a constant times $\epsilon^{\beta/s}$. Now fit the last entry of each of the remaining $b-r$ rows of $A_0$ within $c\epsilon$ of the value making its row vanish at this root. These are independent restrictions about bounded centers.

Use $x_t=z^t v(z)$ for $t<s$ and zero later. The difference between $y_t$ and $z^tP(z)v(z)$ for $t<s$ consists of terms of degree at least $s$ in $z$ with bounded vector coefficients. Thus $\|y\|\le\epsilon$ if $c$ is small. The input has norm at least one. This proves the lower power bound.

**A continuum of ways to lose one short cell.** Suppose exactly one chain has length one, and $r\ge2$. Use only the first two levels of the long chains and the one short cell. Set aside one long chain. Condition on the first columns of the other $r-2$ long chains being well conditioned in a bounded box, and let $E$ be their span. Its orthogonal complement has dimension $m=b-r+2$ over $F$.

Subtract from the initial column of the chosen long chain its projection on $E$ using these columns. This gives a coefficient vector $u$ on the long chains with the chosen coefficient one. The remaining vector $v=A_0u$ is a standard Gaussian on $E^\perp$, independent of the subtracted projection, which we keep bounded. The same coefficients $u$ can be used on level one. Let $w$ be the projection of $A_1u$ on $E^\perp$ and $c$ the projection there of the short column. With probability bounded below the two vectors $c,w$ are bounded and well conditioned, independently of $v$.

In an orthonormal frame starting along $c$ and then the component of $w$ perpendicular to $c$, require

$$
 \sqrt\epsilon\le |v_1|=t\le 1,\qquad
 |v_2|\le c_0\epsilon/t,\qquad
 |v_j|\le c_0\epsilon\quad(j>2).
$$

Use $u$ on level zero and $z u$ on level one. Choose $z$ to cancel the second component of $v+z w$. Then $|z|\le C c_0\epsilon/t$. The short cell cancels the first component and the other initial long cells cancel the error in $E$. The chosen initial coefficient remains one. At the second reading only $zv$ remains. A small fixed $c_0$ suffices. The probability is bounded below by a constant times

$$
 \int_{\sqrt\epsilon}^1
 t^{\beta-1}(\epsilon/t)^\beta
 \epsilon^{\beta(m-2)}\,dt
 =\tfrac12\epsilon^{\beta(b-r+1)}\log(1/\epsilon).
$$

Each factor-of-two range of the unresolved first component makes a comparable contribution. That is the source of the logarithm.

## Integrate the directions that almost fail

We prove the upper bound first for $b\ge r+1$. All calculations may be made on a fixed ball $\|A\|_{\rm F}\le C$ in Frobenius norm, large enough to contain a ball of positive probability. Indeed split the complement into dyadic shells and scale each shell down to a fixed annulus. The bad event survives scaling down. The Gaussian density relative to that on the annulus gains exponential decay in the square of the scale, paying the polynomial volume factor. We will use the same reduction for $b=r$.

For a bad $A$ in this ball there is a unit $x$ with output at most $\epsilon$. Every vector in a tube of radius $\epsilon$ about the segment of scalar multiples $u x$ with $5/4\le |u|\le 7/4$ has output at most $C'\epsilon$. Over the complex field we use the full annulus of scalars. The tube inside $1\le\|x\|\le2$ has volume at least $c\epsilon^{\beta(h-1)}$, by taking displacements perpendicular over $F$.

Change variables $x=\epsilon w$ in this integral. Give each chain its reversed polynomial

$$
 f_j(z)=\sum_{i=0}^{n_j-1}w_{j,i}z^{N-1-i},
 \qquad f=(f_1,\ldots,f_r)^T.
$$

For polynomials taken modulo $z^m$, denote by $L_m(p)$ multiplication by $p$ on the coefficient vector. For a column of polynomials stack the matrices vertically and put

$$
 D_m(f)=\det(I+L_m(f)^* L_m(f)).
$$

Reversing the output times of one probe gives the map with horizontal blocks $L_N(f_j)$ applied to its independent coefficient lists. Pad the lists with fresh random entries to length $N$. These extra entries contribute zero because of the initial powers in $f_j$. The output covariance is $\sum_j L_N(f_j)L_N(f_j)^*$. Reversal conjugates each triangular Toeplitz matrix to its transpose, so adding identity and taking the determinant gives exactly $D_N(f)$, by complex conjugation if necessary.

For a Gaussian vector with this covariance, the probability of lying in a fixed ball is at most $C D_N(f)^{-\beta/2}$. Diagonalize and use the minimum of one and a constant times the reciprocal standard deviation on each real axis. Multiply over the independent probes. Fubini and the tube estimate now give

$$
 \Pr\{\mu\le\epsilon,\ \|A\|_{\rm F}\le C\}
 \ \ll\ \epsilon^\beta
 \int_{1/\epsilon\le\|f\|\le2/\epsilon}
           D_N(f)^{-\beta b/2}\,df .                 \tag{1}
$$

Here $df$ is ordinary volume on the $h$ free coefficients over $F$. The Gram determinant dominates one plus the squared norm of the first column of $L_N(f)$, namely $1+\|f\|^2$. Each probe beyond $r+1$ therefore saves a factor $O(\epsilon^\beta)$. We only need the integral for $b=r+1$.

## Rotate the entire polynomial graph

The troublesome direction in a net argument was the exceptional one. We can afford to give every direction its actual weight in (1) if we know how to integrate the determinant. We do it by rotating the graph of multiplication. The triangular change of variables below is also useful independently of the probability problem.

At level $m$, work modulo $z^m$, with coordinate $j$ divisible by $z^{\max(0,m-n_j)}$. Write $r_m=\#\{j:n_j\ge m\}$. The free constant vector $a=a_m$ has $r_m$ entries, the other coordinates being zero. Set $\rho=(1+\|a\|^2)^{1/2}$, let $P$ project orthogonally onto $F a$ (zero if $a=0$), and put $B=\rho^2 P+\rho(I-P)$. Write

$$
 f(z)=a+\frac{z B g(z)}{1-z a^*g(z)}\pmod {z^m}.             \tag{2}
$$

Here $g$ obeys the level $m-1$ conditions. All denominators have constant one. At degree $i\ge1$ the contribution from the coefficient of $g$ at degree $i-1$ is exactly $B$ applied to it. Earlier degrees give the rest. Multiplication by the scalar inverse series retains each required zero and $B$ mixes only coordinates already available at degree zero. Thus (2) is a triangular bijection. On the $r_{m-i}$ active coordinates at degree $i$, its diagonal block $B$ has determinant $\rho^{r_{m-i}+1}$. The real volume factor, including the unchanged variable $a$, is

$$
 \rho^{\beta\sum_{\ell<m}(r_\ell+1)} .
$$

**Determinant identity.** With $D_0=1$,

$$
 D_m(f)=\rho^{2m}D_{m-1}(g).
$$

Apply the following unitary to the input and output at every coefficient of the graph of multiplication by $zg$.

$$
 U=\begin{pmatrix}
 \rho^{-1} & -a^*/\rho\\
 a/\rho & P/\rho+I-P
 \end{pmatrix}.
$$

On the plane of the input and $a$ this is a rotation, and it is identity on the orthogonal complement. The new input is the old input multiplied by $(1-za^*g)/\rho$. The new output divided by this new input multiplier is precisely (2). The triangular input map has determinant $\rho^{-m}$. The Gram determinant of the original graph columns is $D_{m-1}(g)$ since their last input column has zero output and the first output level vanishes. After the rotation it is $\rho^{-2m}D_m(f)$. This proves the identity.

Consequently the measure with density $D_N(f)^{-\beta(r+1)/2}$ becomes a product of finite measures with factors

$$
 \frac{da_m}
 {(1+\|a_m\|^2)^{\beta(r_m+\tau_m)/2}},
 \qquad
 \tau_m=1+\sum_{j=1}^r (m-n_j)_+ .                         \tag{3}
$$

Indeed the exponent before division by two and multiplication by $\beta$ is
$(r+1)m-\sum_{\ell<m}(r_\ell+1)=r_m+\tau_m$.
Normalize each factor to mass one. Then the independent variables $W_m=1+\|a_m\|$ have tails bounded above by $C R^{-\beta\tau_m}$ for $R\ge1$, by radial integration.

## Why at most one logarithm survives

A rough estimate on (2) could create a logarithm at every level. Keep the actual degrees instead. Each coefficient has norm bounded by a fixed finite sum of products

$$
                       C\prod_{m=1}^N W_m^{e_m}.
$$

A convenient way to see the exponents is to draw a rooted tree. At level $m$ a constant gives a leaf weighted by $W_m$. A term containing $k\ge1$ copies of $g$ uses $z^k$, one $B$ and $k-1$ copies of $a^*$. Charge it $W_m^{k+1}$ and draw those $k$ children at level $m-1$. Roots start at level $N$. Every edge consumes a power of $z$, so at most $N$ vertices occur.

If $v_m$ is the number of vertices at level $m$, then $e_m=v_m+v_{m-1}$, with $v_0=0$. For $v_m>0$ at least one vertex occurs at every higher level, so $e_m\le m$. Equality requires that no vertex occur below $m-1$. Hence at most two indices attain equality, and if two do, they are adjacent.

For each positive exponent the tail power of $W_m^{e_m}$ is at least $\beta\tau_m/m$. For $m\le s$ this is $\beta/m$. For $m>s$ we have $\tau_m\ge1+m-s$. If $s>1$ only $m=s$ can give the limiting power $\beta/s$. If $s=1$ occurs at least twice, then $\tau_m\ge1+2(m-1)$, so only $m=1$ can give it. In the remaining case two factors can have the limiting power, by the tree count.

To multiply independent factors, condition on all those having a moment strictly above the limiting power. One factor with tail $O(R^{-\alpha})$ gives the same bound for the product. Two such factors cost at most one additional $1+\log R$ by integrating the truncated $\alpha$-moment of one up to $R$. The other factors are at least one and have finite $\alpha$-moments. If all powers are strictly larger, ordinary Markov suffices. A finite sum costs only a constant. Thus the integral in (1) for $r+1$ probes is bounded by $C\epsilon^{\beta/s}$ with at most the stated logarithm. This proves the upper bound for every $b>r$.

## At the minimum number of probes

Take $b=r$. If all lengths are $s$, put $\lambda_0=\sigma_{\min}(A_0)$. Back substitution at $s$ levels on the bounded ball gives

$$
 \|x\|\le C\lambda_0^{-s}\|y\|.
$$

Indeed at each stage one solves against the same initial matrix for the current input, after subtracting bounded multiples of the later inputs. As $\lambda_0$ is bounded, constants absorb lower powers of its inverse. The same argument works with rectangular initial matrices and shorter chains by using the full-column left inverse on zero-padded levels.

For a square Gaussian matrix the least singular value has small-ball probability $O(u^\beta)$ at scale $u$. A witnessing unit vector has some coordinate of size at least $1/\sqrt r$. Project that column away from the other columns and use Gaussian independence, then sum over the possible coordinates. This settles equal lengths.

For unequal lengths let $q$ be the number of shortest chains and $k=r-q>0$. Write $A_0=[L,S]$ with $L$ the $k$ longer-chain columns. Let

$$
 \lambda=\sigma_{\min}(L),\qquad
 D=\sqrt{\det(L^*L)},\qquad
 \eta=\sigma_{\min}(\Pi S),
$$

where $\Pi$ projects onto the orthogonal complement of the range of $L$. Conditional on **all** long-chain coefficients, the matrix $\Pi S$ in an orthonormal basis is a square standard Gaussian of size $q$. Its least singular value therefore has the bound just proved, independently of the long chains. On the bounded ball, $\lambda\ge cD$ and $\lambda_0\ge c D\eta$. For the latter inequality first project and solve for the short columns, then solve against $L$.

We shall use that $D$ is the product of the successive distances of the columns of $L$ from the preceding span. These are independent lengths of standard Gaussian vectors in dimensions $r,r-1,\ldots,q+1$ over $F$, by conditioning. In particular

$$
             \mathbb E D^{-p}<\infty\qquad (p<\beta(q+1)).
$$

The readings at times $s$ and later involve just the input at levels $s$ and later on the long chains. They constitute a full experiment of lengths $n_1-s,\ldots,n_k-s$ with the first $n_j-s$ probe coefficients on chain $j$. Write $\nu$ for its least singular value. There are $r>k$ probes, so the result for tall systems already applies. In particular, for $M=N-s$,

$$
             \mathbb E \nu^{-p}<\infty\qquad(p<\beta(1+1/M)).
$$

The two random quantities $D,\nu$ can be very strongly dependent.

### When the shortest chain lasts at least two steps

For a unit input with $\|y\|\le\epsilon$, the tail of the input has norm at most $\epsilon/\nu$. Subtract its remaining bounded contributions from the first $s$ outputs and use back substitution on the first $s$ levels. On the bounded calibration ball this gives

$$
 1\le C\epsilon (D\eta)^{-s}\nu^{-1}.
$$

Conditioning on the long chains and dropping the ball restriction after using this inequality bounds the probability by

$$
 C\epsilon^{\beta/s}\mathbb E\big[D^{-\beta}\nu^{-\beta/s}\big].
$$

The expectation is finite by Hölder. Take the exponent on the first factor slightly below two, so its conjugate divided by $s\ge2$ is less than $1+1/M$. This proves the required estimate.

### When the shortest chain lasts one step

The preceding Hölder estimate now fails. We need a way to use a short cell without first paying for a reconstruction of all the others.

Write $x_0=(u,v)$ for the initial long and short entries. Write $z$ for the entire input at levels one and higher. View a polynomial in the forward shift on the **output list** as a linear combination of the current and subsequent readings, padding by zeros. For each long chain let $p_j(X)=\sum_i A_{i,j}X^i$ be its vector of probe coefficients as a polynomial. A contribution from that chain is $p_j$ applied to its own input list. Form the polynomial map

$$
 B(X)w=p_1(X)\wedge\cdots\wedge p_k(X)\wedge w .
$$

The shift commutes with itself, hence $B(X)p_j(X)=0$ as an operator identity. Applied to the output this kills *all* the long chains without inversion. The short contribution is supported at time zero, so the only term left there is $B(0)S v$. On the bounded ball all coefficients of $B$ are bounded. With the usual exterior norm we obtain

$$
              D\eta\|v\|\le D\|\Pi S v\|
               =\|B(0)S v\|\le C\epsilon .             \tag{4}
$$

There are two possibilities.

* If $\|v\|\ge c_0\lambda$, then $D^2\eta\le C\epsilon$. Given the long columns the probability is bounded by $\min(1,C\epsilon^\beta D^{-2\beta})$. When $q>1$ the expectation is $O(\epsilon^\beta)$. When $q=1$ the last distance in the product for $D$ has small-ball power $2\beta$. Integrating its truncated inverse $2\beta$ moment gives at most one logarithm. The preceding distances have finite inverse moments of order strictly above $2\beta$, so they cost just a constant. This is the asserted logarithmic upper bound.
* Otherwise $\|z\|\ge c_1\lambda$ or $\lambda\le C\epsilon$. Indeed if both $\|v\|$ and $\|z\|$ are small multiples of $\lambda$, then $\|u\|\ge1/2$ and $L u$ in the first reading cannot be canceled to less than $\lambda/4$. Choose the constants using the fixed ball. Thus $\lambda\nu\le C\epsilon$, using the boundedness of $\nu$ in the second alternative. Back substitution on the long tail also gives $\nu\ge c\lambda^M$, with $M=N-1$. It follows that $\nu\le C\epsilon^{M/(M+1)}$. The tall estimate for $\nu$ gives $O(\epsilon^\beta)$ here. Its power is at least $\beta(1+1/M)$, with equality possible only for $q=1$ and all residual lengths equal to $M$. In that equality case the tall estimate has no logarithm. Any strict gain absorbs a logarithm.

This completes the proof.

## One fixed operation

Let an arbitrary linear operation $T$ on $F^h$ be fixed. Draw $b$ independent standard Gaussian probes and read them at all dates from zero to one less than the degree of the minimal polynomial. Use Jordan blocks **separately for each eigenvalue**. Over the reals count a nonreal conjugate pair just once, working over the complex numbers for its block calculation.

At an eigenvalue let $r$ be the number of blocks, $s$ the shortest length and $\beta$ the real dimension of its scalar field in this decomposition. If some $r>b$, the experiment fails identically. Otherwise take the smallest $\beta(b-r+1/s)$ over the eigenvalues. This is the exact small-ball power. Use one logarithm precisely when a minimizing eigenvalue has a unique length-one block and at least one longer block.

Indeed the polynomials in $T$ of the given degrees span the local powers $(T-\lambda I)^i$ on one primary space and zero on the others, by the Chinese remainder theorem. For a real conjugate pair take the two real combinations, giving real and imaginary readings up to fixed factors. The dates and these localized readings are related by a fixed invertible linear change, and Jordan coordinates are another fixed change. Real linear forms on a complex block are real parts of complex linear forms. The transformed calibration has a nonsingular real Gaussian density. It is bounded above by a constant times a suitably dilated standard density and bounded below on any fixed compact box. The preceding upper and lower estimates therefore survive. A direct sum has least singular value the minimum of those of its blocks. A union bound above and one minimizing block below suffice.

This conclusion is for a **fixed** operation. As eigenvalues approach one another the change of readings can become arbitrarily ill conditioned. Nor does a theorem about all powers give the same law for the first window of full rank. The [deadline theorem](https://github.com/Jason1649/Math/blob/7a4ff96b9e8f3f4133b919730eea15cc6228f014/research/local-algebras/probe-deadlines.tex#L74-L108) determines when full rank can first occur. What is the tail if the observer has to stop at that earlier date?

## Checks and provenance

[Exact checks](check_chain.py) use SymPy over rational and Gaussian rational coefficients. Run `leancap-run python3 -B check_chain.py` here. The script compares the graph determinant with the covariance of the actual readings before zero padding, checks the rotation identity, forced zeros and diagonal Jacobians on 110 real and complex examples, and tests the exponent count on 8,192 generation profiles. These calculations test the formulas. The tail bounds use the volume arguments above.

[Simultaneous recovery](https://github.com/Jason1649/Math/blob/7a4ff96b9e8f3f4133b919730eea15cc6228f014/research/local-algebras/probe-deadlines.tex#L476-L557) replaces the tuple of probes while preserving its eventual span. Applying that move to our random tuple would require control of its new law. Instead (2) changes coordinates on the set of **inputs**. The Gaussian law belongs to the unchanged apparatus. The comparison is recorded [for use in other proofs](../../../proof-discovery/cases/probe-noise.md).
