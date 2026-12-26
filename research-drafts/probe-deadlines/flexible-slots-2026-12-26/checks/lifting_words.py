"""Replay finite-field word-slot lifts, keeping earlier probes and their budgets.

Run with leancap-run python3 -B research/local-algebras/checks/lifting_words.py.
Each candidate probe is tested by Rado ranks on word spans. An independent
search on actual word rows supplies a witness for each feasible input.
"""

from collections import Counter
from dataclasses import dataclass
from itertools import chain, product
from random import Random


Row = tuple[int, ...]
Basis = tuple[Row, ...]
Matrix = tuple[Row, ...]
Word = tuple[int, ...]
SlotWord = tuple[int, int, Word]


@dataclass(frozen=True)
class Action:
    prime: int
    letters: tuple[Matrix, ...]

    @property
    def dimension(self):
        return len(self.letters[0])

    def basis(self, rows) -> Basis:
        pivots = {}
        q = self.prime
        for row in rows:
            for column in range(self.dimension):
                coefficient = row[column]
                if not coefficient:
                    continue
                if column not in pivots:
                    inverse = pow(coefficient, -1, q)
                    pivots[column] = tuple(value * inverse % q for value in row)
                    break
                row = tuple((value - coefficient * pivot) % q
                            for value, pivot in zip(row, pivots[column]))
        return tuple(pivots.values())

    def apply(self, row: Row, letter: int) -> Row:
        matrix = self.letters[letter]
        return tuple(sum(a * b for a, b in zip(row, column)) % self.prime
                     for column in zip(*matrix))

    def step(self, basis: Basis) -> Basis:
        images = (self.apply(row, letter) for row in basis
                  for letter in range(len(self.letters)))
        return self.basis(chain(basis, images))

    def windows(self, probe: Row, length: int) -> tuple[Basis, ...]:
        """The spaces B_0 through B_length, computed from span bases."""
        windows = [()]
        if length:
            windows.append(self.basis((probe,)))
        while len(windows) <= length:
            windows.append(self.step(windows[-1]))
        return tuple(windows)

    def invariant_span(self, probes) -> Basis:
        basis = self.basis(probes)
        while True:
            enlarged = self.step(basis)
            if len(enlarged) == len(basis):
                return basis
            basis = enlarged

    def vectors(self, basis: Basis):
        if not basis:
            yield (0,) * self.dimension
            return
        columns = tuple(zip(*basis))
        for coefficients in product(range(self.prime), repeat=len(basis)):
            yield tuple(sum(a * b for a, b in zip(coefficients, column)) % self.prime
                        for column in columns)

    def add(self, left: Row, right: Row) -> Row:
        return tuple((a + b) % self.prime for a, b in zip(left, right))

    def word_row(self, probe: Row, word: Word) -> Row:
        for letter in word:
            probe = self.apply(probe, letter)
        return probe


@dataclass(frozen=True)
class Earlier:
    probes: tuple[Row, ...]
    budgets: tuple[int, ...]
    invariant: Basis
    prefixes: dict[tuple[int, ...], Basis]

    @property
    def total(self):
        return sum(self.budgets)


def earlier_slots(action: Action, probes: tuple[Row, ...], budgets: tuple[int, ...]):
    windows = tuple(action.windows(probe, budget)
                    for probe, budget in zip(probes, budgets, strict=True))
    prefixes = {}
    for cuts in product(*(range(budget + 1) for budget in budgets)):
        span = action.basis(row for window, cut in zip(windows, cuts) for row in window[cut])
        if len(span) < sum(cuts):
            return None
        prefixes[cuts] = span
    return Earlier(probes, budgets, action.invariant_span(probes), prefixes)


def residuals(action: Action, earlier: Earlier, space: Basis):
    return {cuts: len(action.basis((*span, *space))) - sum(cuts)
            for cuts, span in earlier.prefixes.items()}


def admissible_length(action: Action, earlier: Earlier, probe: Row, length: int) -> int:
    for cut, window in enumerate(action.windows(probe, length)[1:], 1):
        if any(len(action.basis((*span, *window))) < sum(cuts) + cut
               for cuts, span in earlier.prefixes.items()):
            return cut - 1
    return length


def actual_word_options(action: Action, probe: Row, budget: int):
    """Enumerate actual words by length and retain one word per distinct row."""
    options = {}
    for length in range(budget):
        for word in product(range(len(action.letters)), repeat=length):
            options.setdefault(action.word_row(probe, word), word)
        yield tuple(options.items())


def choose_words(action: Action, probes: tuple[Row, ...], budgets: tuple[int, ...]):
    """Search directly for representatives, pruning only dependent partial choices."""
    slots = [(i, cut, options)
             for i, (probe, budget) in enumerate(zip(probes, budgets, strict=True))
             for cut, options in enumerate(actual_word_options(action, probe, budget), 1)]
    slots.sort(key=lambda slot: len(slot[2]))

    def search(index, rows):
        if index == len(slots):
            return ()
        i, cut, options = slots[index]
        for row, word in options:
            extended = (*rows, row)
            if len(action.basis(extended)) == len(extended):
                tail = search(index + 1, extended)
                if tail is not None:
                    return ((i, cut, word), *tail)
        return None

    return search(0, ())


def check_words(action: Action, probes: tuple[Row, ...], budgets: tuple[int, ...],
                words: tuple[SlotWord, ...]) -> None:
    expected = {(i, cut) for i, budget in enumerate(budgets) for cut in range(1, budget + 1)}
    assert len(words) == len(expected) and {(i, cut) for i, cut, _ in words} == expected
    assert all(len(word) < cut for _, cut, word in words)
    assert len(action.basis(action.word_row(probes[i], word) for i, _, word in words)) == len(words)


def check_closure(action: Action, earlier: Earlier, ambient: Basis, *spaces: Basis) -> int:
    """Compare the largest minimizing cutoff with the closure found by vector tests."""
    vectors = tuple(action.vectors(ambient))
    for space in spaces:
        values = residuals(action, earlier, space)
        minimum = min(values.values())
        tight = tuple(cuts for cuts, value in values.items() if value == minimum)
        largest = tuple(max(coordinates) for coordinates in zip(*tight))
        assert largest in tight, tight
        closure = action.basis((*earlier.prefixes[largest], *space))
        unchanged = {row for row in vectors
                     if min(residuals(action, earlier, action.basis((*space, row))).values())
                     == minimum}
        assert unchanged == set(action.vectors(closure)), (space, largest, minimum)
        assert len(closure) == sum(largest) + minimum, (space, largest, minimum)
        closure_values = residuals(action, earlier, closure)
        assert {cuts for cuts, value in closure_values.items() if value == minimum} == {largest}
        assert min(closure_values.values()) == minimum
    return len(spaces)


def coset_lengths(action: Action, earlier: Earlier, center: Row, length: int):
    coset = (action.add(center, row) for row in action.vectors(earlier.invariant))
    return {probe: admissible_length(action, earlier, probe, length) for probe in coset}


def check_lift(action: Action, earlier: Earlier, center: Row, length: int, counts: Counter,
               *, closure=False, compare_all=False):
    ambient = action.invariant_span((*earlier.invariant, center))
    m = len(ambient) - len(earlier.invariant)
    excess = len(earlier.prefixes[earlier.budgets]) - earlier.total
    if ((length > action.prime + max(1, m) and excess > action.prime - 2)
            or len(ambient) < earlier.total + length
            or any(budget < length for budget in earlier.budgets)):
        return False
    lengths = coset_lengths(action, earlier, center, length)
    budgets = (*earlier.budgets, length)
    if compare_all:
        for probe, feasible in lengths.items():
            words = choose_words(action, (*earlier.probes, probe), budgets)
            assert (words is not None) == (feasible == length), (probe, feasible, budgets)
        counts["direct comparisons"] += len(lengths)
    chosen = next((probe for probe, feasible in lengths.items() if feasible == length), None)
    assert chosen is not None, (action, earlier.probes, earlier.budgets, center, length, lengths)
    probes = (*earlier.probes, chosen)
    words = choose_words(action, probes, budgets)
    assert words is not None, (probes, budgets)
    check_words(action, probes, budgets, words)
    preserved = action.invariant_span(probes)
    assert len(action.basis((*ambient, *preserved))) == len(ambient) == len(preserved)
    counts["lifts"] += 1
    counts["candidate probes"] += len(lengths)
    counts["candidates failing Rado"] += sum(value < length for value in lengths.values())
    counts["actual word rows"] += len(words)
    if closure:
        spaces = action.windows(chosen, length)
        blocked = next(((probe, feasible) for probe, feasible in lengths.items()
                        if feasible < length), None)
        if blocked is not None:
            probe, feasible = blocked
            before, after = action.windows(probe, feasible + 1)[-2:]
            assert min(residuals(action, earlier, before).values()) == feasible
            assert min(residuals(action, earlier, after).values()) == feasible
            spaces = (*spaces, before, after)
        counts["closures"] += check_closure(action, earlier, ambient, *spaces)
    return True


def exhaustive() -> Counter:
    counts = Counter()
    for prime, letters in ((2, 2), (3, 1)):
        vectors = tuple(product(range(prime), repeat=2))
        matrices = tuple(product(vectors, repeat=2))
        for operators in product(matrices, repeat=letters):
            action = Action(prime, operators)
            for budgets, length in (((), 1), ((), 2), ((1,), 1)):
                for probes in product(vectors, repeat=len(budgets)):
                    earlier = earlier_slots(action, probes, budgets)
                    if earlier is not None:
                        for center in vectors:
                            check_lift(action, earlier, center, length, counts,
                                       closure=counts["closures"] < 80, compare_all=True)

    # Exhaust every strictly upper triangular operator in four binary dimensions.
    # In this family two old slots and two new slots can exhaust the ambient space.
    positions = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
    vectors = tuple(product(range(2), repeat=4))
    for entries in product(range(2), repeat=len(positions)):
        coefficients = dict(zip(positions, entries))
        matrix = tuple(tuple(coefficients.get((i, j), 0) for j in range(4)) for i in range(4))
        action = Action(2, (matrix,))
        for probe in vectors:
            earlier = earlier_slots(action, (probe,), (2,))
            if earlier is not None:
                for center in vectors:
                    check_lift(action, earlier, center, 2, counts, compare_all=True)
    return counts


def seeded() -> Counter:
    rng = Random(1729)
    counts = Counter()
    for prime, budgets, length, quotient, slack in (
        (2, (3,), 3, 0, 0),
        (2, (3,), 3, 1, 1),
        (2, (3, 3), 3, 0, 0),
        (2, (4, 3), 3, 2, 0),
        (2, (4,), 4, 2, 0),
        (2, (5,), 5, 3, 0),
        (2, (3,), 3, 3, 0),
        (3, (2,), 2, 1, 0),
    ):
        dimension = sum(budgets) + length + slack
        old_dimension = dimension - quotient
        units = tuple(tuple(int(i == j) for j in range(dimension)) for i in range(dimension))
        accepted = 0
        for _ in range(100):
            operators = tuple(
                tuple(tuple(rng.randrange(prime) if i >= old_dimension or j < old_dimension else 0
                            for j in range(dimension)) for i in range(dimension))
                for _ in range(2)
            )
            action = Action(prime, operators)
            if all(action.word_row(row, (0, 1)) == action.word_row(row, (1, 0)) for row in units):
                continue
            probes = tuple(tuple(rng.randrange(prime) for _ in range(old_dimension)) + (0,) * quotient
                           for _ in budgets)
            earlier = earlier_slots(action, probes, budgets)
            if earlier is None or len(earlier.invariant) != old_dimension:
                continue
            center = tuple(rng.randrange(prime) for _ in range(dimension))
            if len(action.invariant_span((*earlier.invariant, center))) != dimension:
                continue
            verified = check_lift(action, earlier, center, length, counts, closure=accepted == 0)
            assert verified
            accepted += 1
            if accepted == 3:
                break
        assert accepted == 3, (prime, budgets, length, quotient, slack, accepted)
        print(f"Seeded F_{prime}, old budgets {budgets}, L={length}, m={quotient}: {accepted} lifts")
    return counts


def shift(*blocks: int) -> tuple[Action, tuple[Row, ...]]:
    dimension = sum(blocks)
    units = tuple(tuple(int(i == j) for j in range(dimension)) for i in range(dimension))
    matrix = []
    offset = 0
    for block in blocks:
        matrix.extend(units[offset + 1:offset + block])
        matrix.append((0,) * dimension)
        offset += block
    return Action(2, (tuple(matrix),)), units


def boundary_cases() -> None:
    counts = Counter()
    for m in (0, 1, 2, 3):
        length = 2 + max(1, m)
        old_dimension = 2 * length - m
        blocks = (old_dimension, m) if m else (old_dimension,)
        action, units = shift(*blocks)
        earlier = earlier_slots(action, (units[0],), (length,))
        assert earlier is not None
        tail = units[old_dimension - length + 1]
        center = units[old_dimension] if m else tail
        blocked = action.add(center, tail) if m else center
        assert admissible_length(action, earlier, blocked, length) == length - 1
        ambient = action.invariant_span((*earlier.invariant, center))
        assert len(ambient) - len(earlier.invariant) == m
        before, after = action.windows(blocked, length)[-2:]
        check_closure(action, earlier, ambient, before, after)
        verified = check_lift(action, earlier, center, length, counts, compare_all=True)
        assert verified
    print("Boundary cases: 4 binary cosets contain a probe stopping at L-1 and a full lift")


def long_windows() -> None:
    counts = Counter()
    action, units = shift(8)
    earlier = earlier_slots(action, (units[0],), (4,))
    assert earlier is not None and len(earlier.prefixes[(4,)]) == 4
    assert check_lift(action, earlier, units[1], 4, counts, compare_all=True, closure=True)
    print(f"Long binary window: {counts['direct comparisons']} direct comparisons with zero excess")


def controls() -> None:
    # Fixing the new probe at the center removes the necessary freedom to lift it.
    action, units = shift(5, 1)
    earlier = earlier_slots(action, (units[0],), (3,))
    center = units[5]
    assert earlier is not None and admissible_length(action, earlier, center, 3) == 1
    assert choose_words(action, (units[0], center), (3, 3)) is None
    counts = Counter()
    verified = check_lift(action, earlier, center, 3, counts, closure=True, compare_all=True)
    assert verified
    print("Fixed-center control: 1 of 3 new slots at the center, 3 after lifting")

    # Two length-two chains leave enough total dimension, but the short old
    # budget cannot support a lift to three slots from a single square-zero orbit.
    action, units = shift(2, 2)
    earlier = earlier_slots(action, (units[0],), (1,))
    center = units[2]
    assert earlier is not None
    ambient = action.invariant_span((*earlier.invariant, center))
    assert len(ambient) == earlier.total + 3 and len(ambient) - len(earlier.invariant) == 2
    lengths = coset_lengths(action, earlier, center, 3)
    assert len(lengths) == 4 and set(lengths.values()) == {2}
    assert all(choose_words(action, (*earlier.probes, probe), (1, 3)) is None for probe in lengths)
    print("Short-window control: all 4 lifts stop after 2 of 3 new slots")

    # For this fixed candidate, an old slot must switch from the first letter to the second.
    zero = (0, 0, 0, 0)
    action = Action(2, ((units[1], zero, zero, units[1]), (units[2], zero, zero, zero)))
    center = units[3]
    fixed_rows = (units[0], units[1], center)
    assert all(len(action.basis((*fixed_rows, action.word_row(center, word)))) == 3
               for word in ((), (0,), (1,)))
    words = choose_words(action, (units[0], center), (2, 2))
    assert words is not None and (0, 2, (1,)) in words
    check_words(action, (units[0], center), (2, 2), words)
    print("Representative control: changing the old slot's word gives 4 independent readings")


def main() -> None:
    for name, run in (("Exhaustive", exhaustive), ("Seeded", seeded)):
        counts = run()
        print(f"{name}: " + ", ".join(f"{count:,} {label}" for label, count in counts.items()))
    boundary_cases()
    long_windows()
    controls()


if __name__ == "__main__":
    main()
