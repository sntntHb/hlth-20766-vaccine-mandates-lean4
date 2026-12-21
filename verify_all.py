#!/usr/bin/env python3
"""Independent verification suite for HLTH-20766: COVID-19 Vaccine Mandates."""

from fractions import Fraction
import random
import sys


def test_theorem_1():
    rng = random.Random(2076601)
    for _ in range(5000):
        R0 = Fraction(rng.randint(15, 80), 10)
        e = Fraction(rng.randint(70, 100), 100)
        if e * R0 <= 1:
            continue
        pH = (1 - 1 / R0) / e
        r_max = e * (1 - 1 / R0)
        r = r_max * Fraction(rng.randint(1, 95), 100)
        pN = (1 - e / (R0 * (e - r))) / e
        gap = pH - pN
        assert gap == r / (e * R0 * (e - r)) > 0
        assert pN < pH
    print("[PASS] Theorem 1 (5,000 random vaccination games: exact free-rider gap pH - pN = r/(e R0 (e - r)) > 0)")


def test_theorem_2():
    rng = random.Random(2076602)
    for _ in range(5000):
        beta0 = Fraction(rng.randint(1, 30), 10)
        e = Fraction(rng.randint(50, 100), 100)
        phi = Fraction(rng.randint(10, 50), 100)
        k2 = Fraction(rng.randint(5, 20), 10)
        k1 = k2 + Fraction(rng.randint(5, 30), 10)
        p1 = Fraction(rng.randint(10, 70), 100)
        p2 = Fraction(rng.randint(10, 70), 100)
        dbar = Fraction(rng.randint(1, 10), 100)
        reff = lambda q1, q2: beta0 * (phi * k1 * k1 * (1 - e * q1) + (1 - phi) * k2 * k2 * (1 - e * q2))
        drop_inst = reff(p1, p2) - reff(p1 + dbar / phi, p2)
        drop_comm = reff(p1, p2) - reff(p1, p2 + dbar / (1 - phi))
        assert drop_inst - drop_comm == beta0 * e * (k1 * k1 - k2 * k2) * dbar > 0
    print("[PASS] Theorem 2 (5,000 random 2-group NGMs: institutional mandate per-dose dominance & spillover)")


def test_theorem_3():
    # High-transmission institutional setting passes: E=10, alpha=1/2, h=1/5, rho=1/10, v=1/5, CM=1/2
    E1, a1, h1, rho1, v1, C1 = Fraction(10), Fraction(1, 2), Fraction(1, 5), Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)
    assert E1 * (a1 * h1 - rho1 * v1) == Fraction(4, 5) > C1
    # Low-transmission / high-reactance setting fails: E=2, alpha=1/5, h=1/5, rho=1/2, v=1/5, CM=1/2
    E2, a2, h2, rho2, v2, C2 = Fraction(2), Fraction(1, 5), Fraction(1, 5), Fraction(1, 2), Fraction(1, 5), Fraction(1, 2)
    assert a2 * h2 - rho2 * v2 == Fraction(-3, 50) < 0
    assert E2 * (a2 * h2 - rho2 * v2) < C2
    print("[PASS] Theorem 3 (Mandate reactance paradox & exact rational context witnesses)")


def test_theorem_4():
    rng = random.Random(2076604)
    for _ in range(5000):
        a = Fraction(rng.randint(1, 30), 10)
        b = a + Fraction(rng.randint(1, 30), 10)  # persuasion cheaper than coercion: a < b
        r = Fraction(rng.randint(15, 60), 10)
        t1 = Fraction(rng.randint(10, 100), 10)
        t2 = (r * r) / t1
        cost = a * a * (t1 - 1) + b * b * (t2 - 1)
        c_opt = 2 * a * b * r - a * a - b * b
        assert cost - c_opt == (a * t1 - b * r) ** 2 / t1 >= 0
        t1_star, t2_star = b * r / a, a * r / b
        assert t1_star > t2_star
        assert a * a * (t1_star - 1) + b * b * (t2_star - 1) == c_opt
    print("[PASS] Theorem 4 (5,000 random Nuffield portfolios: exact SOS optimum & persuasion > coercion when a < b)")


if __name__ == "__main__":
    test_theorem_1()
    test_theorem_2()
    test_theorem_3()
    test_theorem_4()
    print("\nALL FOUR HLTH-20766 THEOREMS VERIFIED SUCCESSFULLY (EXIT 0).")
    sys.exit(0)
