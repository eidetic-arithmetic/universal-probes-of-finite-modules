"""Exact finite checks for noise-on-a-chain.md. Requires SymPy."""
from itertools import combinations_with_replacement
from sympy import I, Matrix, Rational, eye, zeros, cancel, expand


def mul(coefficients):
    m = len(coefficients)
    return Matrix(m, m, lambda i, j: coefficients[i-j] if i >= j else 0)


def clean(x):
    return cancel(expand(x))


def graph(series):
    m = len(series)
    if not m:
        return 1
    vertical = Matrix.vstack(*(mul([v[j] for v in series]) for j in range(len(series[0]))))
    return clean((eye(m) + vertical.H * vertical).det(method='berkowitz'))


def check_rotation(lengths, complex_field):
    """Check the fractional change, covariance and support on unequal flags."""
    m, r = lengths[0], len(lengths)
    unit = I if complex_field else Rational(-1)
    a = zeros(r, 1)
    a[0] = Rational(3, 4)
    for j in range(1, lengths.count(m)):
        a[0], a[j] = 3*a[0]/5, unit*4*a[0]/5
    rho = Rational(5, 4)
    assert (a.H * a)[0] == rho**2 - 1
    g = [Matrix([((2*i - 3*j + 2) + unit*(i*j + j + 1))/7
                 if i >= m-1-d else 0 for j, d in enumerate(lengths)])
         for i in range(m-1)]
    P = a * a.H / (rho**2-1)
    B = rho**2 * P + rho * (eye(r)-P)
    # Multiply (2) by its denominator and solve one degree at a time.
    f = [a]
    for i in range(1, m):
        v = B * g[i-1]
        for k in range(1, i):
            v += (a.H*g[k-1])[0] * f[i-k]
        f.append(v.applyfunc(clean))
    assert all(f[i][j] == 0 for i in range(m) for j, d in enumerate(lengths) if i < m-d)
    d = graph(f)
    assert clean(d - rho**(2*m)*graph(g)) == 0

    # Directly form the map from the h actual coefficients of ONE probe
    # to the m readings, in chronological order, without zero padding.
    C = Matrix.hstack(*(Matrix(m, size, lambda t, k: f[m-1-t-k][j]
                              if m > t+k else 0)
                       for j, size in enumerate(lengths)))
    assert C.cols == sum(lengths)
    assert clean((eye(m)+C*C.H).det(method='berkowitz') - d) == 0
    # On every free coefficient space the diagonal derivative has the
    # predicted determinant, even when some coordinates were initially zero.
    for level in range(1, m):
        active = sum(size >= level for size in lengths)
        assert clean(B[:active, :active].det() - rho**(active+1)) == 0


def compositions(n):
    if not n:
        yield ()
    for t in range(1, n+1):
        for rest in compositions(n-t):
            yield (t,) + rest


def check_powers(n):
    # All possible nonzero generation sizes of an ordered rooted tree.
    total = 0
    for count in range(1, n+1):
        for children in compositions(count-1):
            v = (1,) + children + (0,)*(n-count+1)
            tight = []
            for depth in range(1+len(children)):
                m = n-depth
                e = v[depth] + v[depth+1]
                assert e <= m
                if e == m:
                    tight.append(m)
            assert len(tight) <= 2
            assert len(tight) < 2 or tight[0] == tight[1]+1
            total += 1
    assert total == 2**(n-1)
    return total


if __name__ == '__main__':
    cases = 0
    for r in range(1, 4):
        for lengths in combinations_with_replacement(range(1, 6), r):
            for complex_field in (False, True):
                check_rotation(lengths[::-1], complex_field)
                cases += 1
    print(cases, 'real and complex chain lists through length five and width three')
    print(check_powers(14), 'generation profiles with at most fourteen nodes')
