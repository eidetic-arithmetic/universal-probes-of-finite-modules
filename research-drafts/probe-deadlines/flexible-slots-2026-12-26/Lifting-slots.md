# Adding one probe without moving the others

[Thread](README.md#moments-socles-and-probes) ·
[The flexible-slot question](probe-deadlines.tex#L622-L643) ·
[One determinant over larger fields](Flexible-slots.md#one-determinant-suffices-over-large-fields)

A probe is a vector in a finite-dimensional row space over a field $K$.
A word acts by successive right multiplication by any of a fixed
finite list of linear operators. No commutation is required. Write
$B_k(a)$ for the span of the words on $a$ of length strictly less
than $k$, with $B_0=0$ and $B_\infty$ the eventual span. Slot $k$
asks for one **actual** such word, the empty word included. All
chosen rows have to be independent at once.

## Further lifts over small fields

The [additional proofs](Additional-lifts.txt#L1-L161) use exactly
the extension hypotheses below. Over $\mathbb F_q$ the conclusion
holds through $L=q+2$ for **any number of earlier probes**.
Together with the quotient bound below this gives
$L\le q+\max(2,m)$. The [same balanced-prefix proof](#balanced-budgets)
now gives $h\le(q+2)b+2$, since each positive budget after the
first two is at most $q+2$ in that range.

The [key step](Additional-lifts.txt#L91-L132) keeps one escaping
word combination in a prescribed old slot. A whole translate of
failures kills the top coefficient of a minor. At the last step,
[vary the preceding old slot](Additional-lifts.txt#L133-L161)
and add its representative to the escaping row. The replacements
span even over the binary field.

There are two further tests without a length cutoff.

* [Small excess](Additional-lifts.txt#L163-L259) suffices when
  $\dim\sum_i B_{n_i}(a_i)-N\le q-1$. The equality case uses a
  common initial space recovered by intersecting the possible final
  spaces.
* [Invariant quotients](Additional-lifts.txt#L261) can supply
  independent increments. Partition the old probes along an invariant
  filtration of $W$. Each group must generate its quotient and admit
  its prescribed slots there. If $d_i$ is quotient dimension minus
  the total old budget in that group, it suffices that
  $m+\sum_i\min(d_i,q-1)\ge L$. With a compatible invariant direct
  sum of all $H$, including the new quotient, replace $q-1$ by $q$.

The earlier arguments below retain the independent dependence on
the quotient dimension. The finite replay at the end concerns those
earlier bounds.

## The extension theorem

Suppose the earlier probes $a_i$ have feasible budgets $n_i\ge L$
where $L\ge1$. Write

$$
N=\sum_i n_i,\quad W=\sum_i B_\infty(a_i),\quad
H=W+B_\infty(\mu),\quad m=\dim(H/W).
$$

Assume $\dim H\ge N+L$. There is an $x\in\mu+W$ with $L$ feasible
slots jointly with the earlier probes if $K$ is infinite or, for
$K=\mathbb F_q$, if

$$
                         L\le q+\max(1,m).
$$

There is no restriction on $L$ over $\mathbb F_q$ if the excess
$\dim\sum_i B_{n_i}(a_i)-N$ is at most $q-2$.
The earlier **probes** stay fixed. Their word choices can change.
The coset condition preserves the full eventual space. See the
[controls](#why-the-freedoms-matter) for the force of these conditions.

## Balanced budgets

Suppose $b$ probes generate a prescribed space of dimension $h$.
Give them the nonincreasing balanced budgets $s_i$ summing to $h$
and differing by at most one. Over every infinite field, or over
$\mathbb F_q$ when

$$
                            h\le(q+1)b+2,
$$

one may replace the probes inside the prescribed space and choose
one word per slot giving a basis. There is no size condition for
$b\le2$. More generally take the original generators in greedy order
of largest increase $m_i$ in dimension of the eventual span of the
prefix. It suffices that $s_i\le q+\max(1,m_i)$ for $i\ge3$.

**Proof from the extension theorem.** The $m_i$ decrease weakly and
sum to $h$, so each prefix dominates the corresponding balanced sum
([prefix argument](probe-deadlines.tex#L175-L185)). With one probe,
a window grows until the eventual space is reached. For the first
two use the [two-probe theorem](probe-deadlines.tex#L645-L681) inside
their invariant span and truncate its balanced solution to $s_1,s_2$.
Both individual lengths suffice since the two pairs are balanced
and ordered. Truncation concerns the chosen rows alone. The new probes
still generate that whole prefix. Extend successively, keeping the
eventual space of every completed prefix and applying the theorem
with $L=s_i$ whenever this is positive. For $i\ge3$ the displayed
bound on $h$ gives $s_i\le q+1$. ∎

## The rank remaining after the old slots

For $0\le j_i\le n_i$ put $S_j=\sum_i B_{j_i}(a_i)$, $|j|=\sum_i j_i$
and define for a subspace $Y\subseteq H$

$$
                 r(Y)=\min_j\{\dim(S_j+Y)-|j|\}.
$$

By [independent representatives](probe-deadlines.tex#L628-L643),
$r(0)=0$ and length $l$ for $x$ is feasible exactly when
$r(B_k(x))\ge k$ for $0\le k\le l$. It suffices to test prefixes
since within each probe the sets of available words are nested.

Write $I=j\wedge j'$ and $J=j\vee j'$ for coordinatewise minimum
and maximum. The sum of $S_j+Y$ and $S_{j'}+Z$ is $S_J+Y+Z$ and
their intersection contains $S_I+(Y\cap Z)$. Subtract
$|j|+|j'|=|I|+|J|$. Thus $r$ is increasing and submodular, and
there is a greatest minimizing index $T(Y)$. The largest subspace
containing $Y$ with the same rank is

$$
                       C(Y)=S_{T(Y)}+Y.
$$

Indeed any enlargement of unchanged rank must already lie in
$S_j+Y$ for a minimizing index, and the displayed space has unchanged
rank. Submodularity gives monotonicity of $C$. For $Y\subseteq Z$
the same intersection and sum argument gives $T(Y)\le T(Z)$.
Also $T(C(Z))=T(Z)$ since every minimizer for $C(Z)$ minimizes for
$Z$. In particular $Y\subseteq C(Z)$ implies both inclusions.

Suppose for contradiction that the maximum feasible length on
$\mu+W$ is $t<L$, attained at $x$. Always $m\le t$, since the orbit
in the quotient grows without a pause until it spans that quotient,
and $r(Y)\ge\dim((Y+W)/W)$. Write

$$
                       F=C(B_t(x)),\qquad T=T(B_t(x)).
$$

Failure at the next slot forces $r(F)=t$ and $B_{t+1}(x)\subseteq F$.
Thus $\dim F=|T|+t$ and $F\ne H$ since $r(H)\ge L$. If there are
no earlier probes the quotient observation already proves the result.

### Comparing two failed probes

Fix an earlier probe and take $y=x+c a_i$ with $c\ne0$. Let $s\le t$
be the maximum length for $y$. Use $F',T'$ for the corresponding
space and index, and write $I=T\wedge T'$, $J=T\vee T'$, $p=J_i$.
The intersection $F\cap F'$ contains $S_I$. If $T_i=p$ it also
contains $B_{\min(p,s)}(y)$, since the difference from the words on
$x$ lies in $B_p(a_i)$. If $T'_i=p$ use $x$ instead. Feasibility gives

$$
\dim(F\cap F')\ge |I|+\min(p,s),\qquad
\dim(F+F')\le |J|+t+\max(0,s-p).
$$

But the sum contains $S_J+B_t(x)+B_{s+1}(a_i)$ by subtracting
the words on the two probes through their failed slots. Its dimension
is at least $|J|+t+\max(0,s+1-p)$ by feasibility for $x$ and
$n_i\ge L$. Hence $p\ge s+1$ and equality holds in the bounds.
In particular $J$ minimizes for $B_t(x)$, so $J=T$ and

$$
                T_i>s\ge m,\qquad F'\subseteq F.                  \tag{1}
$$

### A determinant testing one length

Whenever $m\le k\le t$, use independent formal coefficients to choose
one linear combination of the allowed words per slot, both for the
earlier probes and for the first $k$ slots at $x$. This is only a
rank test. Its rows are independent over the rational function field
because some actual choices work. The first $m$ new rows can at the
same time span $H/W$ on projection. Indeed growing quotient windows
give such a selection independently, so two nonzero minors have
nonzero product in the formal coefficients. Take a nonzero minor
of all $N+k$ rows including the $m$ quotient columns, in coordinates
adapted to $W$.

Keeping the coefficients fixed, replace $x$ by $x+z$ with $z\in W$.
The resulting polynomial $P_k(z)$ is nonzero at zero, vanishes
at every failed length-$k$ candidate and has degree at most $k-m$,
since all increments are in $W$. Failure really forces vanishing
even with the formal coefficients, by the dimension test. Along
$z=c a_i$ the degree is also at most $k-1$ for $k\ge1$, because
the top-degree term would repeat the mandatory first row on $a_i$.
Finally, if $B_k(z)\subseteq S_n$ for a linear family of increments,
the degree on that family is at most $d=\dim S_n-N$. Any term using
more than $d$ increment rows would be dependent with the $N$ old
rows in $S_n$.

If $T_i<t$, take $k=T_i$. All nonzero $c$ are roots by (1).
The degree is at most $\min(d,k-\max(1,m))$. Over an infinite field,
or if $d\le q-2$, or if $L\le q+\max(1,m)$, this is impossible.
Consequently

$$
                             T_i\ge t\quad\text{for every }i.       \tag{2}
$$

### Where can a word leave the tight space?

Some word of length $T_i$ on some $a_i$ leaves $F$. Otherwise
$F=S_T+B_t(x)$ would be invariant, since $B_{t+1}(x)\subseteq F$.
By (1) it contains all earlier probes, as well as $x$, forcing
$F=H$. Let $z$ be the row given by the first $T_i-t$ letters of
such a word. Then $B_t(z)\subseteq S_T$ and $B_{t+1}(z)$ leaves $F$.
Set

$$
U=\{z\in W:B_t(z)\subseteq F\},\qquad
V=\{z\in W:B_{t+1}(z)\subseteq F\}.
$$

Thus $V$ is a proper subspace of $U$. Every $z\in U\setminus V$
gives a probe $x+z$ failing by slot $t$. Otherwise $B_t(x+z)$
would have rank $t$ and closure $F$. Leaving $F$ at the next slot
would raise rank and contradict maximality. This already rules out
$t=0$. For the particular escaping prefix above, $P_t(cz)$ has all
nonzero scalars as roots and degree at most $d$. This proves the
infinite-field assertion and the arbitrary-length assertion for
$d\le q-2$.

We shall need the reason for each remaining failure. Take
$z\in U\setminus V$, $y=x+z$, and use $s<t,F',T'$ for $y$.
Since $B_s(y)\subseteq F$, we have $F'\subseteq F$ and $T'\le T$.
The inclusion $B_{s+1}(y)\subseteq S_{T'}+B_s(y)$ lets us shorten
every length-$s$ prefix on $y$. Appending at most $t-s$ letters
and repeating on terms still using $y$ gives

$$
         B_{t+1}(y)\subseteq B_s(y)+\sum_i B_{T'_i+t-s}(a_i).
$$

The left side leaves $F$. Some earlier probe has a first escaping
word of length $p$ with
$t\le T_i\le p\le T'_i+t-s-1$. Put $k=p-t+1$, so
$1\le k\le T'_i-s\le n_i$. Its slot space $A=B_k(a_i)$ satisfies

$$
 A\subseteq U,\qquad A\not\subseteq V,\qquad
              B_{s+1}(u)\subseteq S_{T'}\quad(u\in A).
$$

The first two claims use minimality of $p$ and the escaping prefix.
The third uses $k+s\le T'_i$. In particular **every** $y-u$ with
$u\in A$ fails by slot $s+1$ since $B_{s+1}(y-u)\subseteq F'$.
This whole translate of failures will rule out the borderline
polynomial.

### The last two degrees

It remains to consider $L\le q+\max(1,m)$. Take a nonzero
$K$-linear form $\gamma$ on $U$ vanishing on $V$.

If $t-m\le q-1$, then $P_t$ on $U$ has degree at most $q-1$ and
is zero wherever $\gamma\ne0$. In coordinates with last coordinate
$\gamma$, it must equal

$$
                       P_t(0)(1-\gamma^{q-1}).
$$

Indeed the coefficient of $\gamma^{q-1}$ is constant. On each
parallel line all $q-1$ nonzero values are roots, determining the
constant term too. In particular $V=\ker\gamma$ and $P_t$ is nonzero
there. Choose $z$ with $\gamma(z)=1$ and its slot space $A$ above.
Pick $u\in A$ with $\gamma(u)=1$. Then $z-u\in V$ yet $P_t(z-u)=0$.

The only remaining case is $m=0$ and $t=q$. Now $H=W$ and $x\in V$.
We can take the representatives at $x$ over $K$ itself. Start with
independent actual words. In each earlier slot whose space $A$
is contained in $U$ and has $\gamma|_A\ne0$, replace its row by
a vector $u_A\in A$ with $\gamma(u_A)=1$, retaining independence.
This is possible one slot at a time because the affine slice spans
$A$. These combinations are again only for the rank test.

Fix a nonzero minor there. Viewed as a function $Q(y)$ of the
new probe it is homogeneous of degree $q$, nonzero at $x$ and
zero on $U\setminus V$. Its restriction to the **points** of
$\ker\gamma$ is linear. Indeed take $d_0$ with $\gamma(d_0)=1$.
For $v\in\ker\gamma$ the polynomial $Q(v+c d_0)$ has degree at most
$q-1$ in $c$ since $Q(d_0)=0$. It vanishes for $c\ne0$, so it equals
$Q(v)(1-c^{q-1})$. By homogeneity the coefficient of $c^{q-1}$
is linear in $v$. Call the resulting linear functional on
$\ker\gamma$ given by $Q$ there $\ell$. We must have $V=\ker\gamma$,
since otherwise the complement of $V$ in that kernel spans it
and $\ell$ vanishes on the complement, contradicting $Q(x)\ne0$.

For every $y\in U$ with $\gamma(y)=1$, take $z=y-x$. Its slot
space $A$ has a normalized old representative $u_A$ as above.
The translate of failures gives $\ell(y-u_A)=0$. For any two such
slots $A,B$ we also have $\ell(u_A-u_B)=0$, because at $u_A-u_B$
the new first row is already in the span of the old representatives.
Thus $\ell(y-y')=0$ for all pairs on $\gamma=1$. Their differences
fill $\ker\gamma$, again impossible at $x$. This proves the extension
theorem. ∎

## Why the freedoms matter

* On two disjoint shifts of lengths five and one, fix the earlier
  probe at the head of the long chain with three slots. The head of
  the short chain alone has only one independent reading. Adding the
  third vector of the long chain gives the new rows $e_6+e_3,e_4,e_5$
  alongside the old $e_1,e_2,e_3$.
* On two shifts of length two take the first head with one slot
  and ask for three on a lift of the second. The total dimension is
  four and the quotient has dimension two. Every candidate has
  cyclic dimension at most two. This violates $n_i\ge L$.
* Let $A$ send $e_1,e_4$ to $e_2$ and $B$ send $e_1$ to $e_3$,
  all other images zero. Give $e_1,e_4$ two slots apiece. Committing
  the old second slot to $A$ blocks the new one. Using $B$ there
  and $A$ on $e_4$ gives a basis.

[Finite replay](checks/lifting_words.py#L193-L399) compares residual
ranks with independent searches through actual words on 90,200
binary and ternary candidates in 14,904 feasible lifting problems. It also
checks 24 seeded examples over two fields, the four boundary cosets,
all 256 candidates in a binary length-four problem of zero excess
outside the field bound and the three controls.

~~~sh
leancap-run python3 -B research/local-algebras/checks/lifting_words.py
~~~

**Open direction.** Can one remove the size restriction altogether?
The escape argument makes a failure cost at least $q-1$ dimensions
of earlier excess. Beyond that, vanishing on the escaping directions
alone need not determine the determinant on the remaining subspace.
The whole translates of failures carry additional information.
