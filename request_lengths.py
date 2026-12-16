"""Reproduce the half-cent comparison offline using only Python 3.9+.

Amounts are fictional integer cents. A policy stays fixed across months.
No contract or user data. Code and synthetic examples created with OpenAI Codex.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

MONTHS = range(3)


def path(share, cost, revenue, pool, cumulative, even):
    """Use exact running entitlements, independently of the JS ledger."""
    accrued = paid = gross = 0
    for amount in revenue:
        gross += amount
        total = max(gross - cost, 0) * share if pool else max(gross * share - cost, 0)
        due = total if cumulative else total - accrued
        rounded = round(due) if even else int(due + Fraction(1, 2))
        yield rounded - paid if cumulative else rounded
        accrued, paid = total, rounded


def shortest(groups, known):
    """Return all shortest requests. An empty list means none guarantees separation."""
    missing = [i for i in MONTHS if known[i] is None]
    pairs = list(product(*groups))
    for size in range(1, len(missing) + 1):
        options = [ids for ids in combinations(missing, size)
                   if all(any(a[i] != b[i] for i in ids) for a, b in pairs)]
        if options:
            return options
    return []


def main():
    counts = Counter()
    examples = {}
    grid = product([0, 1, 33, 50, 99, 100], [0, 1, 100, 300],
                   product([0, 1, 99, 100, 101], repeat=3))
    for percent, cost, revenue in grid:
        counts['deals'] += 1
        schedules = [[tuple(path(Fraction(percent, 100), cost, revenue, pool, cumulative, even))
                      for even, cumulative in product([False, True], [True, False])]
                     for pool in [True, False]]
        # Include the all-unknown record. Merge repeats within one deal only.
        seen = set()
        for group in schedules:
            for payments, mask in product(group, range(7)):
                known = tuple(payments[i] if mask & (1 << i) else None for i in MONTHS)
                if known in seen:
                    continue
                seen.add(known)
                counts['records'] += 1
                def compatible(n):
                    return [{p for p in g[:n] if all(x is None or x == y
                             for x, y in zip(known, p))} for g in schedules]
                narrow = compatible(2)
                if not all(narrow):
                    continue
                before = shortest(narrow, known)
                if not before:
                    continue
                counts['baseline'] += 1
                after = shortest(compatible(4), known)
                if not after:
                    counts['no guarantee'] += 1
                elif before[0] in after:
                    counts['same request'] += 1
                else:
                    change = (len(before[0]), len(after[0]))
                    counts[change] += 1
                    examples.setdefault(change, (percent, cost, revenue, known, before, after))
                    if set(before).isdisjoint(after):
                        counts['all previous shortest options lost'] += 1
    print('Months use 0=Jan, 1=Feb, 2=Mar. Requests prefer earlier months on ties.')
    for key, value in counts.items():
        print(key, value)
    for change, example in examples.items():
        print('Example (share %, bill, revenue, known, before, after)', change, example)
    if (counts['deals'], counts['records'], counts['baseline'], counts['same request'],
            counts['no guarantee']) != (3000, 24983, 2409, 2199, 150):
        raise RuntimeError('Recheck the grid and request comparison.')


if __name__ == '__main__':
    main()
