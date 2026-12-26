"""Exact word ranks for the commuting-branch probe construction."""

from itertools import product
from random import Random


class Basis:
    def __init__(self, q):
        self.q = q
        self.rows = {}

    def add(self, entries):
        row = {key: val % self.q for key, val in entries.items() if val % self.q}
        while row:
            pivot = min(row)
            coefficient = row[pivot]
            if pivot not in self.rows:
                inverse = pow(coefficient, -1, self.q)
                self.rows[pivot] = {key: val * inverse % self.q for key, val in row.items()}
                return
            for key, val in self.rows[pivot].items():
                residue = (row.get(key, 0) - coefficient * val) % self.q
                if residue:
                    row[key] = residue
                else:
                    row.pop(key, None)


class Branches:
    def __init__(self, q, b, lengths):
        self.q, self.b, self.top = q, b, b + 1
        self.forms = tuple(form for form in product(range(q), repeat=self.top)
                           if next((x for x in form if x), 0) == 1)
        assert len(lengths) == len(self.forms)
        self.branches = []
        start = self.top
        for group, sizes in enumerate(lengths):
            for length in sizes:
                assert length >= 1
                self.branches.append((group, start, length))
                start += length
        self.z, self.n = start, start + 1
        self.limit = max(length for _, _, length in self.branches) + 2

    def linear(self, group, probe):
        return sum(a * b for a, b in zip(self.forms[group], probe[:self.top], strict=True)) % self.q

    def image(self, probe, branch, power):
        """Exact row for a power of one branch generator."""
        group, start, length = branch
        coefficient = self.linear(group, probe)
        if power == length + 1:
            return {self.z: coefficient}
        if power > length:
            return {}
        image = {start + power - 1: coefficient}
        for offset in range(length - power + 1):
            destination = offset + power
            key = start + destination if destination < length else self.z
            image[key] = probe[start + offset]
        return image

    def profile(self, probes, horizon=None):
        """Include the initial probes, extra top-to-z operators and all repeated words."""
        horizon = self.limit if horizon is None else horizon
        basis = Basis(self.q)
        for probe in probes:
            basis.add(dict(enumerate(probe)))
        ranks = [len(basis.rows)]
        for t in range(1, horizon + 1):
            if t == 1 and any(any(probe[:self.top]) for probe in probes):
                basis.add({self.z: 1})
            for branch in self.branches:
                if t <= branch[2] + 1:
                    for probe in probes:
                        basis.add(self.image(probe, branch, t))
            ranks.append(len(basis.rows))
        return tuple(ranks)

    def formula(self, group, t, speed):
        return self.b + 1 + sum(min(speed * t, length - (candidate == group))
                                for candidate, _, length in self.branches)

    def witness(self, group, speed):
        """Top hyperplane basis with balanced seeds chosen independently per branch."""
        form = self.forms[group]
        pivot = next(i for i, val in enumerate(form) if val)
        probes = []
        for i in range(self.top):
            if i != pivot:
                probe = [0] * self.n
                probe[i] = 1
                probe[pivot] = -form[i] * pow(form[pivot], -1, self.q) % self.q
                probes.append(probe)
        for candidate, start, length in self.branches:
            available = length - (candidate == group)
            if not available:
                continue
            blocks = min(speed, available)
            width, remainder = divmod(available, blocks)
            starts = tuple(i * width + min(i, remainder) for i in range(blocks))
            if candidate == group:
                for probe, offset in zip(probes, starts):
                    probe[start + offset] = 1
            else:
                primary = next(i for i, probe in enumerate(probes) if self.linear(candidate, probe))
                others = (probe for i, probe in enumerate(probes) if i != primary)
                # In each branch subtract the primary image from the other
                # images to eliminate their top contribution at its first coordinate.
                for probe, offset in zip(others, starts[1:]):
                    probe[start + offset - 1] = 1
        return tuple(map(tuple, probes))

    def missed(self, probes):
        return tuple(group for group in range(len(self.forms))
                     if all(self.linear(group, probe) == 0 for probe in probes))

    def verify_bound(self, probes, ranks):
        """Check the theorem. Return whether counting just one row per branch would suffice."""
        missed = self.missed(probes)
        assert missed
        for group in missed:
            assert all(rank <= self.formula(group, t, self.b)
                       for t, rank in enumerate(ranks) if t)
        return any(all(rank <= self.formula(group, t, 1)
                       for t, rank in enumerate(ranks) if t) for group in missed)

    def verify_witnesses(self, horizon, speed):
        profiles = []
        for group in range(len(self.forms)):
            probes = self.witness(group, speed)
            assert self.missed(probes) == (group,)
            ranks = self.profile(probes, horizon)
            assert ranks == (self.b, *(self.formula(group, t, speed) for t in range(1, horizon + 1)))
            profiles.append(ranks)
        return profiles

    def verify_kernel(self):
        dual = Basis(self.q)
        for i in range(self.top):
            dual.add({i: 1})
        for group, start, length in self.branches:
            dual.add(dict(enumerate(self.forms[group])))
            for coordinate in range(start, start + length):
                dual.add({coordinate: 1})
        assert len(dual.rows) == self.n - 1
        # Each branch image lies on that branch plus z, so operators on
        # different branches annihilate it. Its own operator only shifts
        # it forward, and all operators annihilate z.
        for index in range(self.n):
            probe = tuple(int(i == index) for i in range(self.n))
            assert all(not self.image(probe, branch, self.limit) for branch in self.branches)

    def verify_literal_operators(self):
        operators = []
        for branch in self.branches:
            group, start, length = branch
            action = {i: (start, val) for i, val in enumerate(self.forms[group]) if val}
            action.update({
                start + i: (start + i + 1 if i + 1 < length else self.z, 1)
                for i in range(length)
            })
            operators.append(action)
        operators.extend({i: (self.z, 1)} for i in range(self.top))
        for i, first in enumerate(operators):
            for j, second in enumerate(operators):
                if i != j:
                    assert all(position not in second for position, _ in first.values())
        for branch, action in zip(self.branches, operators[:len(self.branches)], strict=True):
            for index in range(self.n):
                entry = index, 1
                probe = tuple(int(i == index) for i in range(self.n))
                for power in range(1, self.limit + 1):
                    if entry is not None:
                        position, coefficient = entry
                        entry = action.get(position)
                        if entry is not None:
                            entry = entry[0], coefficient * entry[1] % self.q
                    expected = {} if entry is None else {entry[0]: entry[1]}
                    actual = self.image(probe, branch, power)
                    assert {key: val for key, val in actual.items() if val} == expected


def small_cases():
    one = Branches(2, 1, ((1,), (2, 2), (1,)))
    assert one.n == 9
    one.verify_kernel()
    one.verify_literal_operators()
    one.verify_witnesses(one.limit, 1)
    profiles = []
    for probe in product(range(2), repeat=one.n):
        ranks = one.profile((probe,))
        assert one.verify_bound((probe,), ranks)
        profiles.append(ranks)
    maxima = tuple(map(max, zip(*profiles, strict=True)))
    assert maxima == (1, 6, 7, 7, 7) and maxima not in profiles
    print(f"q=2 b=1 n=9: 512 probes, maxima={maxima}; no simultaneous maximizer")

    tiny = Branches(2, 2, ((2,), (), (), (), (), (), ()))
    tiny.verify_kernel()
    tiny.verify_witnesses(tiny.limit, 2)
    probes = tuple(product(range(2), repeat=tiny.n))
    failures = 0
    for pair in product(probes, repeat=2):
        failures += not tiny.verify_bound(pair, tiny.profile(pair))
    assert failures
    print(f"q=2 b=2 n={tiny.n}: {len(probes)**2} pairs; {failures} exceed the one-row-per-branch estimate")

    two = Branches(2, 2, ((2,),) * 7)
    two.verify_literal_operators()
    two.verify_witnesses(two.limit, 2)
    pair = two.witness(0, 2)
    ranks = two.profile(pair)
    assert ranks[1] == 16 and all(two.formula(group, 1, 1) == 10 for group in range(7))
    assert not two.verify_bound(pair, ranks)
    print(f"q=2 b=2 n={two.n}: window two rank {ranks[1]} exceeds the one-row estimate 10; "
          f"probe supports={tuple(tuple(i for i, a in enumerate(row) if a) for row in pair)}")

    three = Branches(3, 2, tuple((i % 5 + 1,) for i in range(13)))
    three.verify_kernel()
    three.verify_literal_operators()
    three.verify_witnesses(three.limit, 2)
    random = Random(713)
    for _ in range(48):
        pair = tuple(tuple(random.randrange(3) for _ in range(three.n)) for _ in range(2))
        three.verify_bound(pair, three.profile(pair))
    print(f"q=3 b=2 n={three.n}: 13 hyperplane witnesses, 48 arbitrary pairs, mixed branch lengths")


def branch_lengths(groups, scale):
    lengths = []
    for group in range(1, groups + 1):
        counts = [0, *(t - (t == group) for t in range(1, groups + 1)), groups + 1]
        lengths.append(tuple(t * scale for t in range(1, groups + 2)
                             for _ in range(counts[t] - counts[t - 1])))
    return tuple(lengths)


def many_groups(q, b, scale, random):
    groups = (q ** (b + 1) - 1) // (q - 1)
    model = Branches(q, b, branch_lengths(groups, scale))
    model.verify_kernel()
    horizon = groups + 2
    witness_profiles = model.verify_witnesses(horizon, scale)
    if scale == b:
        for group, profile in enumerate(witness_profiles):
            for t, rank in enumerate(profile[1:], 1):
                losses = sum(1 for g, _, length in model.branches if g == group and length <= b * t)
                assert rank == b + 1 + sum(min(b*t, length) for _, _, length in model.branches) - losses
    else:
        model.verify_witnesses(horizon, b)
    for t in range(1, groups + 1):
        values = tuple(profile[t] for profile in witness_profiles)
        assert [i for i, value in enumerate(values) if value == max(values)] == [t - 1]
    assert len({profile[-1] for profile in witness_profiles}) == 1
    failures = 0
    for _ in range(48):
        probes = tuple(tuple(random.randrange(q) for _ in range(model.n)) for _ in range(b))
        failures += not model.verify_bound(probes, model.profile(probes, horizon))
    if b == 1:
        assert failures == 0
    print(f"q={q} b={b} n={model.n} scale={scale}: {groups} groups, {groups} uniquely designated "
          f"windows, 48 arbitrary tuples, {failures} exceed the one-row estimate")


if __name__ == "__main__":
    small_cases()
    random = Random(20261226)
    for q, b, scale in ((2, 1, 1), (3, 1, 1), (2, 2, 1), (2, 2, 2)):
        many_groups(q, b, scale, random)
