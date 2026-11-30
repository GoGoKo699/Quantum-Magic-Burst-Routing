"""Verify the layout profiles and their exact mixed-noise decision curves."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isclose

from run_all import SLOTS, burst_classes, raw_pattern_counts, syndrome


PROFILES = {
    (0, (1, 1, 1, 1, 1)): 431_424,
    (0, (2, 1, 1, 1)): 473_760,
    (0, (3, 1, 1)): 30_240,
    (1, (1, 1, 1, 1)): 331_800,
    (1, (2, 2)): 65_520,
    (1, (4,)): 840,
    (2, (1, 1, 1)): 62_720,
    (3, (2,)): 5_040,
    (5, ()): 56,
}

RANK_FOUR = (0, (1, 1, 1, 1, 1))
RANK_THREE = (0, (2, 1, 1, 1))
RANK_TWO = (0, (3, 1, 1))


def group_mask(group):
    return sum(1 << (label - 1) for label in group)


def find_profiles():
    """Enumerate unordered partitions by assigning the least unused label."""
    by_least_slot = [[] for _ in SLOTS]
    for group in combinations(SLOTS, 3):
        by_least_slot[group[0] - 1].append((group_mask(group), syndrome(group), group))

    counts = Counter()
    representatives = {}
    columns = []
    groups = []

    def search(remaining):
        if not remaining:
            multiplicity = Counter(columns)
            zero = multiplicity.pop(0, 0)
            profile = zero, tuple(sorted(multiplicity.values(), reverse=True))
            counts[profile] += 1
            if profile not in representatives:
                representatives[profile] = tuple(groups)
            return

        first = (remaining & -remaining).bit_length() - 1
        for mask, column, group in by_least_slot[first]:
            if (remaining & mask) == mask:
                columns.append(column)
                groups.append(group)
                search(remaining ^ mask)
                groups.pop()
                columns.pop()

    search(group_mask(SLOTS))
    assert counts == PROFILES
    assert sum(counts.values()) == 1_401_400
    return representatives


def bernoulli_weights(rate, size):
    return [rate**k * (1 - rate)**(size - k) for k in range(size + 1)]


def burst_masses(groups, p):
    weights = bernoulli_weights(p, 5)
    unsigned = [Fraction(0)] * 16
    signed = [Fraction(0)] * 16
    for observed, histories in burst_classes(groups).items():
        for history in histories:
            size = len(history)
            unsigned[observed] += weights[size]
            signed[observed] += (-1)**size * weights[size]
    return unsigned, signed


def closed_distribution(groups, p, q):
    unsigned, signed = burst_masses(groups, p)
    x = 1 - 2*q
    y = 1 - 2*p
    return [
        (x**8 * total + (1 - x**8)/16,
         x**7 * (difference - (1 - x**8)*y**5/16))
        for total, difference in zip(unsigned, signed)
    ]


def direct_distribution(groups, p, q, raw_counts):
    """Sum every source/slot pair, grouping the slot sets by size and syndrome."""
    logical = [[Fraction(0), Fraction(0)] for _ in range(16)]
    source_weights = bernoulli_weights(p, 5)
    slot_weights = bernoulli_weights(q, 15)
    for burst_syndrome, histories in burst_classes(groups).items():
        for history in histories:
            source_size = len(history)
            for (slot_syndrome, slot_size), count in raw_counts.items():
                observed = burst_syndrome ^ slot_syndrome
                parity = (source_size + slot_size) % 2
                logical[observed][parity] += (
                    count * source_weights[source_size] * slot_weights[slot_size]
                )
    return [(even + odd, even - odd) for even, odd in logical]


def infidelity(distribution, acceptance):
    """Minimize accepted error at the requested yield for one layout."""
    records = sorted(
        ((total - abs(signed))/(2*total), total)
        for total, signed in distribution if total
    )
    remaining = acceptance
    error = Fraction(0)
    for risk, mass in records:
        accepted = min(remaining, mass)
        error += accepted * risk
        remaining -= accepted
        if not remaining:
            return error/acceptance
    raise ValueError("Acceptance exceeds the syndrome probability mass.")


def verify_full_yield_phases(representatives):
    # The shift c is checked in its algebraic form so the two exact ties
    # can be exercised even if the corresponding local rate is irrational.
    for p in map(Fraction, ("0.001", "0.04", "0.10")):
        w = p**2 * (1 - p)**2 * (1 - 2*p)
        u = (1 - p)**5 - p**5
        _, signed = zip(*(burst_masses(groups, p) for groups in representatives.values()))
        signed_by_profile = dict(zip(representatives, signed))
        for ratio in map(Fraction, ("0", "3/7", "1/2", "1", "4/3", "3/2", "2")):
            c = ratio*w
            positive = {
                profile: sum(max(weight - c, 0) for weight in cells)
                for profile, cells in signed_by_profile.items()
            }
            assert positive[RANK_FOUR] == u-c + 10*max(w-c, 0)
            assert positive[RANK_THREE] == u-c + w + 3*max(2*w-c, 0)
            assert positive[RANK_TWO] == u-c + 3*w

            best = {profile for profile, score in positive.items() if score == max(positive.values())}
            expected = set()
            if ratio <= Fraction(3, 7):
                expected.add(RANK_FOUR)
            if Fraction(3, 7) <= ratio <= Fraction(4, 3):
                expected.add(RANK_THREE)
            if ratio >= Fraction(4, 3):
                expected.add(RANK_TWO)
            assert best == expected


def main():
    representatives = find_profiles()
    counts = raw_pattern_counts()
    assert sum(counts.values()) == 2**15
    points = (
        ("0", "0"),
        ("0.001", "0.000001"),
        ("0.001", "0.000002"),
        ("0.05", "0"),
        ("0", "0.05"),
        ("0.10", "0.10"),
        ("1/2", "1/2"),
    )
    for p_text, q_text in points:
        p, q = Fraction(p_text), Fraction(q_text)
        distributions = {}
        for profile, groups in representatives.items():
            closed = closed_distribution(groups, p, q)
            assert closed == direct_distribution(groups, p, q, counts)
            assert sum(total for total, _ in closed) == 1
            assert all(total >= abs(signed) for total, signed in closed)
            distributions[profile] = closed

        if (p_text, q_text) == ("0.001", "0.000001"):
            full_yield = {
                profile: infidelity(rule, Fraction(1))
                for profile, rule in distributions.items()
            }
            assert min(full_yield, key=full_yield.get) == RANK_THREE
            assert isclose(float(full_yield[RANK_THREE]), 6.0378395e-6, rel_tol=1e-7)
            assert isclose(float(full_yield[RANK_FOUR]), 9.9800003e-6, rel_tol=1e-7)

            zero_yield, zero_bias = distributions[RANK_FOUR][0]
            matched = {
                profile: infidelity(rule, zero_yield)
                for profile, rule in distributions.items()
            }
            assert min(matched, key=matched.get) == RANK_FOUR
            assert matched[RANK_FOUR] == (zero_yield - zero_bias)/(2*zero_yield)
            print(f"Matched rank-four yield {float(zero_yield):.8f}: "
                  f"optimal infidelity {float(matched[RANK_FOUR]):.8g}.")

        if (p_text, q_text) == ("0.001", "0.000002"):
            assert min(
                distributions, key=lambda profile: infidelity(distributions[profile], Fraction(1))
            ) == RANK_TWO

    verify_full_yield_phases(representatives)
    print("Mixed routing: 1,401,400 assignments, all 9 profiles, and exact density "
          "agreement at 7 parameter pairs. Both full-yield transition ties verified.")


if __name__ == "__main__":
    main()
