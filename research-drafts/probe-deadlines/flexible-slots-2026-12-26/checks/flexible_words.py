"""Construct and replay word rows for the graded copy-or-write example."""

from dataclasses import dataclass
from functools import cache
from math import isqrt
from itertools import combinations, pairwise, product


LETTERS = "CLR"
PROBES = "ABDE"
GRADE_SIZE = 4
LEFT, RIGHT = 2, 3

Pair = tuple[int, int]
Transition = tuple[Pair, Pair]
Row = dict[int, int]
Matrix = tuple[Row, ...]
SlotWords = tuple[str, str, str, str]


@dataclass
class Plan:
    probes: tuple[Row, Row, Row, Row]
    words: tuple[SlotWords, ...]


@dataclass(frozen=True)
class Replay:
    rank: int
    later_probe_grades: tuple[tuple[str, int], ...]
    shortened_slots: tuple[tuple[str, int, int], ...]

    @property
    def saved_letters(self):
        return sum(date - length for _, date, length in self.shortened_slots)


def evaluate(form: Pair, active: Pair, prime: int) -> int:
    a, b = form
    x, y = active
    return (a * x + b * y) % prime


def active_row(active: Pair, grade: int = 0) -> Row:
    return {GRADE_SIZE * grade + coordinate: value for coordinate, value in enumerate(active) if value}


def bad_dates(forms, line, prime):
    return tuple(date for date, (f, g) in enumerate(forms, 1)
                 if not evaluate(f, line, prime) and not evaluate(g, line, prime))


def construct(forms: tuple[Transition, ...], prime: int) -> Plan:
    """Use a prime field and two nonzero forms per transition."""
    if prime < 2 or any(prime % k == 0 for k in range(2, isqrt(prime) + 1)):
        raise ValueError("expected a prime")
    if any(a % prime == b % prime == 0 for step in forms for a, b in step):
        raise ValueError("need nonzero forms")

    words = [("", "", "", "")]
    if prime > 2:
        lines = ((1, 0), (1, 1), (0, 1), (1, 2))
        probes = tuple(map(active_row, lines))
        probes[1][LEFT] = probes[3][RIGHT] = 1
        for d, (f, g) in enumerate(forms, 1):
            left = next(i for i, x in enumerate(lines) if evaluate(f, x, prime))
            right = next(i for i, x in enumerate(lines) if i != left and evaluate(g, x, prime))
            letters = ["C"] * 4
            letters[left], letters[right] = "L", "R"
            words.append(tuple("C" * (d - 1) + letter for letter in letters))
        return Plan(probes, tuple(words))

    lines = ((1, 0), (0, 1), (1, 1))
    # Prefer a line good at every date. Otherwise the first date must be good.
    u = min(lines, key=lambda line: (bool(bad_dates(forms, line, prime)),
                                      1 in bad_dates(forms, line, prime)))
    v, w = (line for line in lines if line != u)
    dates = bad_dates(forms, u, prime)
    probe_a, probe_b, probe_d, probe_e = map(active_row, (u, u, v, w))
    probe_b[LEFT] = 1
    probe_e[RIGHT] = 1
    if dates:
        seed_grades = {1, *(later - earlier for earlier, later in pairwise(dates))}
        for grade in seed_grades:
            probe_b.update(active_row(v, grade))

    for date, (f, g) in enumerate(forms, 1):
        prefix = "C" * (date - 1)
        if date in dates:
            b_prefix = "C" * (dates[0] - 2) if date == dates[-1] else prefix
            words.append((prefix + "C", b_prefix + "L", prefix + "C", prefix + "R"))
        else:
            a, second, other = ("L", "R", g) if evaluate(f, u, prime) else ("R", "L", f)
            d, e = ("C", second) if evaluate(other, w, prime) else (second, "C")
            words.append((prefix + a, prefix + "C", prefix + d, prefix + e))
    return Plan((probe_a, probe_b, probe_d, probe_e), tuple(words))


def letter_matrices(forms: tuple[Transition, ...], prime: int) -> dict[str, Matrix]:
    """Build the three global row-action matrices in the graded basis."""
    size = GRADE_SIZE * (len(forms) + 1)
    matrices = {letter: tuple({} for _ in range(size)) for letter in LETTERS}
    for grade, (f, g) in enumerate(forms):
        source = GRADE_SIZE * grade
        target = source + GRADE_SIZE
        for i in range(2):
            matrices["C"][source + i][target + i] = 1
            if f[i] % prime:
                matrices["L"][source + i][target + LEFT] = f[i] % prime
            if g[i] % prime:
                matrices["R"][source + i][target + RIGHT] = g[i] % prime
    return matrices


def apply_letter(row: Row, matrix: Matrix, prime: int) -> Row:
    """Multiply one sparse row by the full matrix of one letter."""
    result = {}
    for source, value in row.items():
        for target, coefficient in matrix[source].items():
            residue = (result.get(target, 0) + value * coefficient) % prime
            if residue:
                result[target] = residue
            else:
                result.pop(target, None)
    return result


def word_row(probe: Row, word: str, matrices: dict[str, Matrix], prime: int) -> Row:
    row = probe
    for letter in word:
        row = apply_letter(row, matrices[letter], prime)
    return row


def rank(rows, prime: int) -> int:
    """Gaussian elimination on the actual rows."""
    pivots = {}
    for entries in rows:
        row = {key: value % prime for key, value in entries.items() if value % prime}
        while row:
            pivot = min(row)
            coefficient = row[pivot]
            if pivot not in pivots:
                inverse = pow(coefficient, -1, prime)
                pivots[pivot] = {key: value * inverse % prime for key, value in row.items()}
                break
            for key, value in pivots[pivot].items():
                residue = (row.get(key, 0) - coefficient * value) % prime
                if residue:
                    row[key] = residue
                else:
                    row.pop(key, None)
    return len(pivots)


def replay(forms: tuple[Transition, ...], prime: int, plan: Plan) -> Replay:
    """Check every slot cap and measure rank and edit costs from the supplied plan."""
    if len(plan.words) != len(forms) + 1:
        raise ValueError("need slots at every date from 0 through T")
    size = GRADE_SIZE * len(plan.words)
    if any(not 0 <= key < size for probe in plan.probes for key in probe):
        raise ValueError("probe coordinate outside the graded space")
    matrices = letter_matrices(forms, prime)
    rows = []
    shortened = []
    for date, words in enumerate(plan.words):
        for name, probe, word in zip(PROBES, plan.probes, words, strict=True):
            if len(word) > date:
                raise ValueError(f"probe {name} exceeds its length cap at date {date}")
            if len(word) < date:
                shortened.append((name, date, len(word)))
            rows.append(word_row(probe, word, matrices, prime))

    later_grades = []
    for name, probe in zip(PROBES, plan.probes, strict=True):
        grades = {key // GRADE_SIZE for key, value in probe.items() if key >= GRADE_SIZE and value % prime}
        later_grades.extend((name, grade) for grade in sorted(grades))
    return Replay(rank(rows, prime), tuple(later_grades), tuple(shortened))


def binary_controls(forms: tuple[Transition, ...]) -> tuple[int, int, int]:
    """Count unordered initial bases, exact successes, and pure-initial cap successes."""
    matrices = letter_matrices(forms, 2)
    n = len(forms)

    def binary_row(code):
        return {coordinate: 1 for coordinate in range(GRADE_SIZE) if code & (1 << coordinate)}

    # For positive lengths only the initial active pair contributes to this grade.
    images = {}
    for active in range(4):
        rows = [binary_row(active)]
        for date in range(1, n + 1):
            unique = {
                tuple(sorted(apply_letter(row, matrix, 2).items()))
                for row in rows
                for matrix in matrices.values()
            }
            rows = [dict(entries) for entries in unique]
            images[active, date] = rows

    @cache
    def successes(active_pairs):
        # Exact lengths give a block upper triangular matrix. Arbitrary later
        # probe components are above the diagonal and cannot change this test.
        exact = True
        for date in range(1, n + 1):
            options = (images[active, date] for active in active_pairs)
            if not any(rank(choices, 2) == GRADE_SIZE for choices in product(*options)):
                exact = False
                break

        # For pure-initial probes each candidate row lies in a single grade.
        # Check the independent representatives inequalities for every union
        # of initial slots, adding the ranks of its separate grade spaces.
        grade_ranks = {
            (date, mask): rank(
                (row for index, active in enumerate(active_pairs) if mask & (1 << index)
                 for row in images[active, date]),
                2,
            )
            for date in range(1, n + 1)
            for mask in range(1 << GRADE_SIZE)
        }
        for cutoffs in product(range(n + 2), repeat=GRADE_SIZE):
            union_rank = sum(cutoff > 0 for cutoff in cutoffs)
            for date in range(1, n + 1):
                mask = sum(1 << index for index, cutoff in enumerate(cutoffs) if cutoff > date)
                union_rank += grade_ranks[date, mask]
            if union_rank < sum(cutoffs):
                return exact, False
        return exact, True

    bases = exact_count = capped_count = 0
    for codes in combinations(range(1, 1 << GRADE_SIZE), GRADE_SIZE):
        if rank(map(binary_row, codes), 2) == GRADE_SIZE:
            bases += 1
            active_pairs = tuple(sorted(code & 3 for code in codes))
            exact, capped = successes(active_pairs)
            exact_count += exact
            capped_count += capped
    return bases, exact_count, capped_count


def check_witness(forms: tuple[Transition, ...], prime: int) -> Replay:
    """Check full rank and the exact costs for a constructed plan."""
    plan = construct(forms, prime)
    result = replay(forms, prime, plan)
    assert result.rank == GRADE_SIZE * (len(forms) + 1), (prime, forms, result)
    u = tuple(plan.probes[0].get(coordinate, 0) for coordinate in (0, 1))
    dates = bad_dates(forms, u, prime) if prime == 2 else ()
    if prime == 2:
        obstructed = all(bad_dates(forms, line, prime) for line in ((1, 0), (0, 1), (1, 1)))
        if bool(dates) != obstructed:
            raise ValueError("nonminimal edit costs")
    if dates:
        grades = sorted({1, *(later - earlier for earlier, later in zip(dates, dates[1:]))})
        assert result.later_probe_grades == tuple(("B", grade) for grade in grades)
        assert result.shortened_slots == (("B", dates[-1], dates[0] - 1),)
        assert result.saved_letters == dates[-1] - dates[0] + 1
    else:
        assert not result.later_probe_grades and not result.shortened_slots
    return result


def same(forms):
    return tuple((f, f) for f in forms)


def main():
    if not __debug__:
        raise RuntimeError("run the checks with assertions enabled")
    # In a single shift chain the capped spans of the original probes can
    # already be too small. The two empty words are mandatory at date zero.
    for prime in (2, 3, 5):
        a, b, c, d = ({i: 1} for i in range(4))
        assert max(rank([a, b, x, y], prime) for x in (a, b) for y in (b, c)) == 3
        assert rank([a, c, b, d], prime) == 4
    matrices = letter_matrices(same(((1, 2), (2, 1), (3, 4))), 5)
    mixed_row = {0: 2, 1: 1, 2: 4, 4: 3, 5: 1, 7: 2, 12: 4}
    assert word_row(mixed_row, "C", matrices, 5) == {4: 2, 5: 1, 8: 3, 9: 1}
    assert word_row(mixed_row, "L", matrices, 5) == {6: 4, 10: 2}
    assert word_row(mixed_row, "R", matrices, 5) == {7: 4, 11: 2}
    assert word_row(mixed_row, "CL", matrices, 5) == {14: 3}
    assert not word_row(mixed_row, "LC", matrices, 5)
    assert not word_row(mixed_row, "CCCC", matrices, 5)

    forms_2 = ((1, 0), (0, 1), (1, 1))
    binary_forms = same(forms_2)
    plan = construct(binary_forms, 2)
    over_cap = Plan(plan.probes, (("C", "", "", ""), *plan.words[1:]))
    try:
        replay(binary_forms, 2, over_cap)
    except ValueError as error:
        assert "length cap" in str(error)
    else:
        raise AssertionError("replay accepted a one-letter word at date zero")

    for size in range(7):
        for forms in product(binary_forms, repeat=size):
            check_witness(forms, 2)
    print("Checked all 1093 sequences over F2 through T=6.")

    for size in range(5):
        for seq in product(tuple(product(forms_2, repeat=2)), repeat=size):
            check_witness(seq, 2)
    print("Checked all 7381 two-form binary sequences through T=4.")

    ternary_forms = tuple(form for form in product(range(3), repeat=2) if any(form))
    for size in range(4):
        for forms in product(ternary_forms, repeat=size):
            check_witness(same(forms), 3)
    check_witness((((0, 2), (2, 0)), ((3, 4), (4, 2)), ((1, 0), (1, 0))), 5)
    print("Checked all 585 sequences over F3 through T=3 and a case over F5.")

    repeated = check_witness(same(((1, 1), (1, 0)) + ((0, 1),) * 254), 2)
    assert repeated.later_probe_grades == (("B", 1),) and repeated.saved_letters == 254
    print(f"Repeated zero dates at T=256: rank {repeated.rank}, one later probe grade.")

    zero_dates = {4, 7, 10, 16, 17, 29, 41, 66, 67, 109, 146, 237}
    sequence = tuple((0, 1) if d in zero_dates else (1, int(d == 2)) for d in range(1, 241))
    uneven = check_witness(same(sequence), 2)
    assert uneven.later_probe_grades == tuple(("B", grade) for grade in (1, 3, 6, 12, 25, 37, 42, 91))
    assert uneven.shortened_slots == (("B", 237, 3),) and uneven.saved_letters == 234
    print(f"Uneven zero dates at T=240: rank {uneven.rank}, eight later probe grades.")

    bases, exact, pure = binary_controls(binary_forms[:2])
    assert bases == 840 and exact > 0 and pure > 0
    assert binary_controls(binary_forms) == (840, 0, 0)
    flexible = check_witness(binary_forms, 2)
    print(
        f"Three-form example: flexible rank {flexible.rank}, "
        "zero successes among 840 bases in either control."
    )


if __name__ == "__main__":
    main()
