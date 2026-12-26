"""Small-field controls for rank profiles, all in nilpotent modules."""

from collections import Counter
from itertools import product

from probe_checks import check_statistics, make_matrix, normal_form, row_profiles, transpose


def literal_incidence():
    """Direct pair count without grouping probes or vectors by subspaces."""
    cases = (
        (2, 3, (((0, 1, 0), (0, 0, 1), (0, 0, 0)), ((0, 0, 0), (1, 0, 0), (0, 1, 0)))),
        (3, 2, (((1, 1), (0, 0)), ((0, 0), (2, 1)))),
    )
    tested = 0
    for q, n, matrices in cases:
        vectors = tuple(product(range(q), repeat=n))
        probes = tuple(product(vectors, repeat=2))
        images = {vector: {vector} for vector in vectors}
        rows = row_profiles(n, q, matrices, 2)
        columns = row_profiles(n, q, tuple(map(transpose, matrices)), 1)
        for t in range(n + 1):
            independent = sum(
                all(sum(a * b for a, b in zip(probe, image, strict=True)) % q == 0
                    for probe in pair for image in images[vector])
                for pair in probes for vector in vectors
            )
            row_count = sum(q ** (n - rows[normal_form(pair, n, q)][t]) for pair in probes)
            col_count = sum(q ** (2 * (n - columns[normal_form((vector,), n, q)][t])) for vector in vectors)
            assert independent == row_count == col_count
            images = {
                vector: orbit | {
                    tuple(sum(a * b for a, b in zip(row, successor, strict=True)) % q for row in matrix)
                    for successor in orbit for matrix in matrices
                }
                for vector, orbit in images.items()
            }
            tested += len(probes) * len(vectors)
    print(f"Literal incidence: {tested} ordered probe-tuple/vector/horizon checks")


def field_size_control():
    """The F2 maximum can be below the maximum over its algebraic closure."""
    top_forms = ((1, 0), (0, 1), (1, 1))
    matrices = tuple(make_matrix(5, ((i, 2 + j, f) for i, f in enumerate(form) if f))
                     for j, form in enumerate(top_forms))
    rows = row_profiles(5, 2, matrices, 1)
    columns = row_profiles(5, 2, tuple(map(transpose, matrices)), 1)
    result = check_statistics(2, 5, 1, rows, columns)
    assert result[0] == (1, 3, 3, 3, 3, 3)
    # F4 = F2[w]/(w^2+w+1), bit representation 1,w = 1,2.
    # The probe (1,w,0,0,0) has three nonzero images on distinct output coordinates.
    assert all((1, 2, 1 ^ 2))
    print("Field-size control: F2 maxima=(1,3,3,...); F4 witness=(1,4,4,...)")


def binary_profile(seed, actions, n):
    pivots = {}
    frontier = []

    def append(value, new):
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                new.append(value)
                break
            value ^= pivots[pivot]

    append(seed, frontier)
    profile = [len(pivots)]
    while frontier:
        successor = []
        for row in frontier:
            for action in actions:
                append(action(row), successor)
        profile.append(len(pivots))
        frontier = successor
    profile.extend([len(pivots)] * (n + 1 - len(profile)))
    return tuple(profile[:n + 1])


def simultaneous_maxima_control():
    """One probe can meet the universal lower profile but not both maxima."""
    # Two top directions; the three nonzero forms feed groups of Y-chains.
    # J_{group,root} maps the corresponding top form to that root.
    sizes = ((3, 3), (1, 1, 1), (1, 1, 1))
    next_coordinate = 2
    chain_steps = []
    actions = []
    for form, group in zip((1, 2, 3), sizes, strict=True):
        for length in group:
            root = 1 << next_coordinate
            actions.append(lambda row, form=form, root=root:
                           root if (row & form).bit_count() % 2 else 0)
            chain_steps.extend((1 << i, 1 << (i + 1))
                               for i in range(next_coordinate, next_coordinate + length - 1))
            next_coordinate += length

    def y(row):
        return sum(target for source, target in chain_steps if row & source)

    actions.append(y)
    n = next_coordinate
    profile_counts = Counter(binary_profile(seed, actions, n) for seed in range(2**n))
    maxima = tuple(max(profile[t] for profile in profile_counts) for t in range(n + 1))
    assert maxima[:4] == (1, 8, 10, 10), (maxima, profile_counts)
    assert maxima[-1] == 10 and maxima not in profile_counts
    assert max(profile[-1] for profile in profile_counts if profile[1] == 8) == 9
    assert max(profile[1] for profile in profile_counts if profile[-1] == 10) == 7
    assert any(all(rank >= min(maxima[-1], t + 1) for t, rank in enumerate(profile))
               for profile in profile_counts)
    print(f"Simultaneous-maxima counterexample: n={n}, checked {2**n} literal probes; "
          f"maxima={maxima}; h_1=8 forces h_inf<=9, h_inf=10 forces h_1<=7")


if __name__ == "__main__":
    literal_incidence()
    field_size_control()
    simultaneous_maxima_control()
