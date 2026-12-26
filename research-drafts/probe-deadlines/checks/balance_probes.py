"""Replace a tuple by one meeting every universal rank target over a prime field."""

from itertools import product
from random import Random

from probe_checks import apply_row, make_matrix, normal_form


def image(rows, operators, n, q):
    return normal_form((apply_row(row, x, q) for row in rows for x in operators), n, q)


def windows(rows, operators, n, q):
    """D[0] through D[n], with repetitions at the end."""
    levels = [()]
    current = normal_form(rows, n, q)
    while len(levels) <= n:
        if current == levels[-1]:
            levels.extend([current] * (n + 1 - len(levels)))
            break
        levels.append(current)
        current = normal_form((*current, *image(current, operators, n, q)), n, q)
    return levels


def balance(probes, operators, q):
    """Return (tuple of probes, number of replacements), with the same eventual row space."""
    b, n = len(probes), len(probes[0])
    full = windows(probes, operators, n, q)[-1]
    h = len(full)
    if h <= b:
        return full + ((0,) * n,) * (b - h), 0

    # Complete a basis of the initial rows to b independent rows.
    rows = normal_form(probes, n, q)
    for row in full:
        if len(rows) == b:
            break
        rows = normal_form((*rows, row), n, q)
    steps = 0
    while True:
        levels = windows(rows, operators, n, q)
        ranks = list(map(len, levels))
        assert levels[-1] == full
        t = next((j for j, rank in enumerate(ranks) if rank < min(j * b, h)), None)
        if t is None:
            return rows, steps
        assert 2 <= t < n
        for i, v in enumerate(rows):
            # H is the coordinate hyperplane opposite v.
            hyperplane = rows[:i] + rows[i+1:]
            exact = hyperplane
            for s in range(t):
                lost = ranks[s+1] - len(normal_form((*levels[s], *exact), n, q))
                limit = 0 if s == t-1 else 1 + ranks[s+1] - b * (s+1)
                if lost > limit:
                    break
                exact = image(exact, operators, n, q)
            else:
                break
        else:
            raise AssertionError("all coordinate functionals failed the grade test")

        for u, matrix in product(hyperplane, operators):
            offset = apply_row(u, matrix, q)
            exact = (offset,)
            for _ in range(t-1):
                exact = image(exact, operators, n, q)
            if len(normal_form((*levels[t], *exact), n, q)) > ranks[t]:
                break
        else:
            raise AssertionError("no surviving first step")
        replaced = tuple((a + b0) % q for a, b0 in zip(v, offset, strict=True))
        rows = (*hyperplane, replaced)
        steps += 1
        assert steps <= h * ((h + b - 1) // b)
        after = windows(rows, operators, n, q)
        assert len(after[t]) > ranks[t] and after[-1] == full
        assert all(len(after[j]) >= b * j for j in range(t))

def test():
    rng = Random(20261226)
    cases = changes = replacements = most = 0

    def check(q, operators, probes):
        nonlocal cases, changes, replacements, most
        b, n = len(probes), len(probes[0])
        original = windows(probes, operators, n, q)[-1]
        result, steps = balance(probes, operators, q)
        levels = windows(result, operators, n, q)
        assert len(result) == b and levels[-1] == original
        assert all(len(level) >= min(len(original), b * j) for j, level in enumerate(levels))
        cases += 1
        changes += int(steps > 0)
        replacements += steps
        most = max(most, steps)
        return steps

    for n in (3, 5, 7, 10, 14, 18):
        eye = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
        shift = make_matrix(n, ((i, i+1, 1) for i in range(n-1)))
        for q in (2, 3, 5):
            for b in (2, 3, 4):
                check(q, (shift,), eye[:b])
                check(q, (shift,), (eye[0],) * b)
                # Operations are independently labelled steps on a path.
                edges = [[], []]
                for i in range(n-1):
                    edges[rng.randrange(2)].append((i, i+1, 1))
                check(q, tuple(make_matrix(n, group) for group in edges), eye[:b])
    for _ in range(220):
        q = rng.choice((2, 3, 5))
        n = rng.randrange(2, 12)
        b = rng.randrange(1, min(n, 5) + 1)
        operators = tuple(tuple(tuple(rng.randrange(q) if rng.randrange(5) == 0 else 0
                                      for _ in range(n)) for _ in range(n))
                          for _ in range(rng.randrange(1, 4)))
        probes = tuple(tuple(rng.randrange(q) for _ in range(n)) for _ in range(b))
        check(q, operators, probes)

    assert changes and most > 1
    print(f"{cases} tuples, {changes} required exchanges after initialization, "
          f"{replacements} exchanges, maximum {most}")


if __name__ == "__main__":
    test()
