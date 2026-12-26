# One actual word per probe and date

[Thread guide](README.md#moments-socles-and-probes) · [The slot question](probe-deadlines.tex#L622-L646)
· [Length obstruction](probe-deadlines.tex#L693-L725)

A guarantee for all words of bounded length leaves a scheduling question.
Can one make the same number of independent readings using **one actual
word in each slot**? Two different arguments help. First choose the
words before descending from a larger field. In the small-field example
where exact lengths fail, keep all the independent rows already available
and fill just the quotient that remains.

The [extension theorem](Lifting-slots.md#the-extension-theorem)
keeps the earlier probes fixed and improves the general finite-field
range to [balanced total dimension at most $(q+1)b+2$](Lifting-slots.md#balanced-budgets).
It handles some arbitrarily long windows as well.

## One determinant suffices over large fields

**Theorem.** Let a finite list of linear operators act on a
finite-dimensional row space over a field $K$. They need not commute.
Suppose a tuple of $b\ge1$ probes generates an invariant row space $W$
of dimension $h$ under all words, including the empty word. Give them
balanced budgets $s_i$ summing to $h$, each equal to $\lfloor h/b\rfloor$
or $\lceil h/b\rceil$. If $K$ is infinite or has at least
$\lceil h/b\rceil$ elements, one can replace the probes by vectors in
$W$ and choose one word $w_{ik}$ of length $<k$ for each $1\le k\le s_i$
such that the $h$ rows $\lambda_i X_{w_{ik}}$ form a basis of $W$.
The conclusion preserves the eventual space. The words for a probe need
not be successive prefixes of one path.

The permission to replace the probes matters even over the reals. Let
$X$ shift $e_1$ to $e_2$ to $e_3$ to $e_4$ to zero. The original probes
$e_1,e_2$ generate the whole space, but with budgets $2,2$ their four
readings lie in the first three coordinates. Taking $e_1,e_3$ and using
the empty word and $X$ on each gives all four basis vectors.

**Proof.** Restrict the operators to $W$ and first work over an infinite
extension $L$ of $K$. The given tuple still generates $W_L$. Write
$B_j(\lambda)$ for the span of word rows of length $<j$, with $B_0=0$.
For a fixed choice of $0\le j_i\le s_i$, sort the $j_i$ decreasingly.
Their order statistics are bounded by the decreasingly sorted $s_i$.
The [unequal-window theorem](probe-deadlines.tex#L95-L113), with
[proof by a prescribed flag](probe-deadlines.tex#L122-L188), therefore gives

$$
\max_\lambda \dim\sum_i B_{j_i}(\lambda_i)
   \ \ge\ \min_r\left(\sum_{i\le r}s_i^\downarrow+
                \sum_{i>r} j_i^\downarrow\right)=\sum_i j_i.
$$

Permuting the tuple back is allowed for this one test. For each test
some minor of size $\sum_i j_i$ is a nonzero polynomial on $W_L^b$.
Their product is nonzero and $L$ is infinite. Thus one tuple meets all
tests. The [independent representatives criterion](probe-deadlines.tex#L628-L643)
now supplies **actual words** with the asserted lengths. The case $h=0$
is empty.

Keep these words. In a $K$-basis of $W$ the determinant of their rows
is a nonzero polynomial over $K$, homogeneous of degree $s_i$ in the
coordinates of probe $i$ separately. The descent uses this one
determinant. The product used above may have much too high a degree.

If $|K|=q$, reduce polynomial functions by $x^q=x$ in each coordinate.
Within a block of degree at most $q$, the only monomials affected are
the pure powers $x^q$. Their images are distinct linear monomials and
cannot coincide with any unchanged degree-$q$ monomial. Thus reduction
is injective on the given multihomogeneous component, also when some
$s_i=q$. The reduced determinant is nonzero and has degree below $q$
in every coordinate. It cannot vanish everywhere on the grid, by
induction using the one-variable root bound. For infinite $K$ use the
same root bound directly. This gives the required ground-field tuple.
$\square$

This leaves the smaller fields. When a block has degree $q+1$, the
nonzero form $x^qy-xy^q$ already vanishes on the entire grid. This is a
limit of the descent, not a counterexample to the slot assertion.

## One shortened word for arbitrarily many bad dates

For $T\ge0$ take grades $0,\ldots,T$, each a copy of
$K^2\oplus K e_L\oplus K e_R$. The first summand is active. There
are three global letters. From grade $d-1$ to grade $d$, the letter
$C$ copies the active pair. Letter $L$ sends it to $f_d(v)e_L$, and
$R$ to $g_d(v)e_R$, with **each** of $f_d,g_d$ a nonzero linear form.
All other actions vanish. Each letter acts on every grade at once.
Use four probes and one word per probe at each date $d$, of length at
most $d$. Use of a shorter word and use of a later component in a
probe are two separately counted resources.

**Theorem.** Over every field all $4(T+1)$ slots can give independent
rows. One may use exact lengths and pure grade-zero probes except
in the following case.

* $K=\mathbb F_2$ and each of the three active lines lies in the common
  kernel of $f_d$ and $g_d$ at some date $d$.

In that case **one shortened word and one probe with later components
are jointly sufficient and individually necessary**. Larger fields,
unboundedly many transitions and two different lists of forms are
allowed in the positive result.

**When exact lengths suffice.** The date-zero rows must project to
a basis in grade zero when all lengths are exact. Choose four active
directions including two independent ones. Add the two different
inactive unit vectors to the other two probes. This makes the grade-zero
rows independent. At positive dates a word ends with $C,L$ or $R$ after
$d-1$ copies. We need two independent copies and two nonzero writers,
one for each inactive coordinate. When $K$ has at least three elements,
take four different lines. Each form kills at most one. Choose two
distinct writers and the remaining two lines give independent copies.

Otherwise, if a line $u$ is never killed by both forms, use it twice
and the other two lines $v,w$ once each, naming a line by a nonzero
representative. One $u$ writes to a surviving coordinate. At least
one of $v,w$ can write to the other. The remaining copy directions
are independent. This works also for $T=0$.

**Why both concessions are necessary.** Exact lengths give a block
upper triangular matrix in grade order. The positive diagonal blocks
depend only on the initial active pairs. None can be zero in a full
rank realization. Over the binary field two of the four must therefore
coincide. At a date when both forms kill that pair, the two corresponding
diagonal rows lie in the same active line. A word which writes before
its last step gives zero. Later components cannot rescue this diagonal
block. Conversely, with pure grade-zero probes, a nonzero word row lies
in the grade of its length. Independence needs four rows in every
grade, so the sum of all lengths equals the sum of all caps. Every
length must then be exact. These are the two obstructions in the
[original four-grade example](probe-deadlines.tex#L693-L725).

**How to repair every bad date.** Take a line $u$ on which at least
one of $f_1,g_1$ survives. Let $v,w$ be the other two lines. Put
$J=\{d:f_d(u)=g_d(u)=0\}=\{d_1<\cdots<d_m\}$. Here $m\ge1$ and
$d_1\ge2$. Start with these grade-zero rows.

| Probe | $A$ | $B$ | $D$ | $E$ |
| --- | --- | --- | --- | --- |
| Row | $u$ | $u+e_L$ | $v$ | $w+e_R$ |

Only $B$ gets additional components. Put an active $v$ in each
**distinct** grade in
$$
S=\{1\}\cup\{d_{j+1}-d_j:1\le j<m\}.
$$
Use each grade once, even when a gap repeats. The number $r$ of such
grades satisfies $r(r+1)/2\le 1+d_m-d_1\le T-1$ by summing distinct
positive integers.

Outside $J$ use the exact-length rule above, with $A$ a writer and
$B$ a copy. At every date in $J$ let $A,D$ copy and let $E$ write
$R$. The remaining probe $B$ writes $L$. All these words have length
$d$ except the one for $B$ at $d_m$, which has length $d_1-1$.

To see why the offsets work, quotient by the rows already paid for.
The empty words give an invertible grade-zero block. Positive-length
copies span the positive active grades by triangularity, even with
the extra components of $B$. The $R$ rows are pure and nonzero, as
are the $L$ rows outside $J$. Quotient by all of these. The residual
coordinates are precisely $e_L$ at the dates in $J$.

Order the remaining $B$ words by lengths
$d_1-1,d_1,\ldots,d_{m-1}$. In the first word the initial component
lands outside $J$ and the grade-one component reaches $d_1$. In the
word of length $d_j$, the initial component is killed. The component
at offset $d_{j+1}-d_j$ reaches $d_{j+1}$, with no earlier surviving
entry. At the target grade $d$ the pivot is $f_d(v)\ne0$. Each word
has a different first pivot on the quotient. This proves independence.
$\square$

If the letters instead act on just one specified transition, use the
same copies and clean writes from grade zero. For each of the residual
words, choose the consecutive transitions starting at the offset that
supplies its pivot. This isolates that component and keeps all lengths
unchanged.

**Scope.** A shortened slot is counted once regardless of how many
letters are saved. A changed probe is counted once regardless of the
number of added grades. The proof does not minimize those other
quantities. In particular this construction answers the graded example,
leaving general small-field operators outside the family open here.

## Replay and reuse

Run `leancap-run python3 -B research/local-algebras/checks/flexible_words.py`
from the root. The [construction](checks/flexible_words.py#L53) emits
four probes and the actual words. [Replay](checks/flexible_words.py#L156)
multiplies them by the three global sparse matrices, then eliminates the
rows over the indicated prime field without assuming triangularity.
[The controls](checks/flexible_words.py#L181) enumerate all 840 unordered
initial bases for the original binary three-form example. None gives
exact lengths. None gives even flexible lengths with pure-initial probes,
using the independent representatives inequalities. The constructed
rows have rank sixteen. The tests include all 7,381 binary sequences
of pairs of nonzero forms through four transitions, all 1,093 binary
and 585 ternary sequences of single forms through six and three
respectively, and uneven gaps through 240 transitions.

For another problem, try the following operation. Mark the columns the
first proof already covers and project the proposed repair onto the
missing coordinates **in their required order**. A change of length
can make one choice of offset useful at a later missing coordinate.
Choose the offset from the difference of those indices. Before
summing several corrections into one probe, verify that every
unwanted term occurs after its intended pivot or in the old span.
Counting changes without that verification gives only a relaxation.
