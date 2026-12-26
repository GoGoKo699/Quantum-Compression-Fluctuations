#!/usr/bin/env python3
"""Independent finite checks for the Bell pass count and its asymptotic bounds."""

import json
import math
import random
from fractions import Fraction
from itertools import product
from math import comb, exp, lgamma, log, log2, sqrt
from pathlib import Path

TOL = 2e-10


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def close(actual, reference, detail):
    check(abs(actual - reference) <= TOL, (detail, actual, reference))


def project_law(d, n, amplitudes):
    """Apply the two local projectors successively on the full bipartite space."""
    size = d**n
    states = [(0, amplitudes)]
    for site in range(n):
        stride = d**site
        groups = [
            [(a + j * stride) * size + b + j * stride for j in range(d)]
            for a in range(size) if (a // stride) % d == 0
            for b in range(size) if (b // stride) % d == 0
        ]
        children = []
        for count, vector in states:
            passed = [vector[0] * 0] * (size * size)
            for group in groups:
                mean = sum(vector[i] for i in group) / d
                for i in group:
                    passed[i] = mean
            children.append((count + 1, passed))
            children.append((count, [a - b for a, b in zip(vector, passed)]))
        states = children
    law = [0] * (n + 1)
    for count, vector in states:
        law[count] += sum((v.conjugate() * v).real for v in vector)
    return law


def polynomial_law(d, n, weights):
    """Expand the local count polynomials on two matched strings exactly."""
    coeff = [0] * (n + 1)
    for x, wx in weights.items():
        for y, wy in weights.items():
            term = [wx * wy]
            for a, b in zip(x, y):
                constant = d - 1 if a == b else -1
                term = [constant * u + v for u, v in zip(term + [0], [0] + term)]
            coeff = [u + v for u, v in zip(coeff, term)]
    norm = d**n * sum(w * w for w in weights.values())
    return [Fraction(c, norm) for c in coeff]


def encoder_case(d, n):
    """Store the difference classically and a support index coherently."""
    strings = list(product(range(d), repeat=n))
    number = {x: i for i, x in enumerate(strings)}
    support = [y for y in strings if sum(a != 0 for a in y) <= 1]
    weights = {y: 1 + sum((i + 1) * a for i, a in enumerate(y)) for y in support}
    norm = sum(w * w for w in weights.values())
    size = d**n
    # A classical outcome selects one unnormalized Choi vector.
    branches = {c: [Fraction(0)] * (size * size) for c in strings}
    used = set()
    for x in strings:
        for register, y in enumerate(support):
            c = tuple((a - b) % d for a, b in zip(x, y))
            check((c, register) not in used, "encoder collision")
            used.add((c, register))
            decoded = tuple((a + b) % d for a, b in zip(c, support[register]))
            check(decoded == x, "decoding error")
            branches[c][number[x] * size + number[decoded]] += weights[y]
    expected = polynomial_law(d, n, weights)
    check(sum(expected) == 1 and min(expected) >= 0, "invalid exact law")
    for vector in branches.values():
        law = [x / norm for x in project_law(d, n, vector)]
        check(law == expected, ("classical branch", d, n, law))
    return dict(d=d, n=n, register_dimension=len(support),
                pass_probabilities=list(map(str, expected)))


def entropy(r):
    return -sum(t * log(t) for t in (r, 1 - r) if t)


def rate(d, r):
    return entropy(r) + r * log(d - 1)


def inverse_rate(d, target):
    lo, hi = 0.0, (d - 1) / d
    for _ in range(70):
        r = (lo + hi) / 2
        if rate(d, r) < target:
            lo = r
        else:
            hi = r
    return (lo + hi) / 2


def local(d, s):
    a = math.expm1(s) / d
    return 1 + a, a * sqrt(d - 1), 1 + (d - 1) * a


def shell_limit(d, r, s):
    a, b, c = local(d, s)
    if r == 0:
        return log(a)
    # Positive solution of the stationary quadratic, rationalized for r <= 1/2.
    t = (1 - 2 * r) * b
    z = 2 * r * a / (math.hypot(t, 2 * sqrt(r * (1 - r) * a * c)) + t)
    return log(a + 2 * b * z + c * z * z) - 2 * r * log(z) - entropy(r)


def upper(d, u, s):
    """Log moment per site at rate u in nats."""
    if u <= 0:
        return shell_limit(d, 0, s)
    if u >= log(d) - 1e-14:
        return s
    cut = rate(d, 1 / d)
    if u <= cut:
        return shell_limit(d, inverse_rate(d, u), s)
    share = (u - cut) / (log(d) - cut)
    return (1 - share) * shell_limit(d, 1 / d, s) + share * s


def matrix_cases():
    rng = random.Random(73219)

    def entries(k):
        return [complex(rng.random() - 0.5, rng.random() - 0.5) for _ in range(k)]

    margins = []
    for d, n, ranks in [(2, 3, (1, 2, 5)), (3, 2, (1, 3, 8)), (4, 2, (2, 6, 14))]:
        size = d**n
        for rank in ranks:
            for _ in range(4):
                left, right = ([entries(rank) for _ in range(size)] for _ in range(2))
                # A sum of rank-one matrices, with no diagonal restriction.
                matrix = [sum(x * y for x, y in zip(row, col))
                          for row in left for col in right]
                norm = sqrt(sum(abs(x)**2 for x in matrix))
                law = project_law(d, n, [x / norm for x in matrix])
                close(sum(law), 1, "Born probabilities")
                for s in (0.1, 0.7, 2.0):
                    value = log(sum(p * exp(s * j) for j, p in enumerate(law))) / n
                    margins.append(upper(d, log(rank) / n, s) - value)
        # Check the two sharp endpoints independently of the random samples.
        for rank in (1, size):
            matrix = [0.0] * size**2
            for i in range(rank):
                matrix[(size + 1) * i] = 1 / sqrt(rank)
            law = project_law(d, n, matrix)
            for j, p in enumerate(law):
                target = (int(j == n) if rank == size else
                          comb(n, j) * (d - 1)**(n - j) / size)
                close(p, target, "endpoint law")
    check(min(margins) >= -TOL, "moment bound violated")
    return dict(comparisons=len(margins), minimum_margin_nats=min(margins))


def maximize(function, lo, hi):
    for _ in range(90):
        x, y = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if function(x) < function(y):
            lo = x
        else:
            hi = y
    return function((lo + hi) / 2)


def binary_case():
    r = inverse_rate(2, 0.5 * log(2))
    q = 0.1
    z = (1 - 2 * q - sqrt((1 - 2 * q)**2 - 4 * r * (1 - r))) / (2 * (1 - r))
    amplitude = (1 - q) * log(1 + z) + q * log(1 - z) - r * log(z)
    exponent = 1.5 - (entropy(q) + 2 * amplitude) / log(2)
    dual = maximize(lambda s: (1 - q) * s - upper(2, log(2) / 2, s), 0, 8)
    close(exponent, dual / log(2), "binary Legendre transform")
    finite = []
    for n in (200, 800, 3200):
        # Exact Fourier coefficients of a uniform binary sphere from the
        # generating polynomial (1+x)^(n-j) (1-x)^j.
        k = int(n * r)
        check(comb(n, k)**2 <= 2**n, "rank budget")
        numerator = 0
        for j in range(n // 10 + 1):
            prev, val = 0, 1
            for i in range(k):
                step = (n - 2 * j) * val - (n - i + 1) * prev
                following, remainder = divmod(step, i + 1)
                check(remainder == 0, "nonintegral Fourier coefficient")
                prev, val = val, following
            numerator += comb(n, j) * val**2
        value = (n + log2(comb(n, k)) - log2(numerator)) / n
        check(exponent - TOL <= value <= exponent + 4 * log2(n) / n,
              ("finite qubit exponent", n, value))
        finite.append(dict(n=n, bits=value))
    return dict(rate_bits=0.5, pass_fraction=0.9, threshold=0.5 + sqrt(r * (1 - r)),
                exponent_bits=exponent, finite_sphere_exponents=finite)


def log_choose(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def check_supporting_line(d, s, target, budget):
    """Test the dual power quotient along the family with one large entry."""
    slope = (s - target) / (log(d) - budget)
    p = 2 / (1 + slope)
    m = d - 1

    def bound(t):
        energy = 1 + m * t**2 + math.expm1(s) * (1 + m * t)**2 / d
        return slope * budget + log(energy) - (2 / p) * log(1 + m * t**p)

    close(bound(1), target, "uniform contact")
    close(bound(m**(-2 / p)), target, "nonuniform contact")
    check(max(bound(j / 1000) for j in range(1001)) <= target + TOL,
          "supporting line on the sampled grid")


def mixed_case(d):
    """Compare split blocks with a single shell charged the same total rate."""
    cut = rate(d, 1 / d)
    budget = (cut + log(d)) / 2
    one_shell = inverse_rate(d, budget)
    records = []
    lengths = [24, 120, 600, 120000]
    for s in (0.5, 1.5, 3.0):
        target = upper(d, budget, s)
        check_supporting_line(d, s, target, budget)
        gap = target - shell_limit(d, one_shell, s)
        check(gap > 1e-6, ("no mixing advantage", d, s, gap))
        # Enumerate the binary occupation changes in a shell. The second,
        # equally long, block is transmitted perfectly.
        a, b, c = local(d, s)
        errors = []
        for length in lengths:
            k = length // d
            log_rank = log_choose(length, k) + k * log(d - 1) + length * log(d)
            check(log_rank <= 2 * length * budget + TOL, "split rank")
            terms = [log_choose(k, j) + log_choose(length - k, j)
                     + (length - k - j) * log(a) + (k - j) * log(c)
                     + 2 * j * log(b) for j in range(k + 1)]
            peak = max(terms)
            moment = peak + log(sum(exp(t - peak) for t in terms))
            value = (moment / length + s) / 2
            check(value <= upper(d, log_rank / (2 * length), s) + TOL,
                  "split moment exceeds its actual rank bound")
            errors.append(target - value)
        check(0 <= errors[3] < errors[2] < errors[1] < errors[0], "split errors")
        check(errors[-1] < gap, "finite split block failed to beat single-shell limit")
        records.append(dict(s=s, limit_nats=target, gain_over_single_shell_nats=gap,
                            finite_gaps_nats=errors))
    return dict(d=d, rate_bits=budget / log(2), block_lengths=lengths,
                checks=records)


def compare(actual, expected, path="output"):
    if isinstance(actual, dict):
        check(actual.keys() == expected.keys(), path)
        for key, value in actual.items():
            compare(value, expected[key], path + "." + key)
    elif isinstance(actual, list):
        check(len(actual) == len(expected), path)
        for i, (value, ref) in enumerate(zip(actual, expected)):
            compare(value, ref, f"{path}[{i}]")
    elif isinstance(actual, float):
        close(actual, expected, path)
    else:
        check(actual == expected, (path, actual, expected))


def results():
    return dict(encoder=[encoder_case(2, 3), encoder_case(3, 2), encoder_case(4, 2)],
                non_diagonal=matrix_cases(), binary=binary_case(),
                mixed=[mixed_case(3), mixed_case(4)])


if __name__ == "__main__":
    output = results()
    compare(output, json.loads(Path(__file__).with_name("expected.json").read_text()))
    print(json.dumps(output, indent=2))
