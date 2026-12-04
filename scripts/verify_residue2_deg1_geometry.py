#!/usr/bin/env python3
"""Exact certificates for Erdős #757 residue-2 deg-1 geometry (Phase VIII / Assignment 4)."""
from math import ceil
from fractions import Fraction
from collections import Counter
import json, sys

def g(n):
    return (5 * n + 8) // 9

def main():
    # 1) Pack T5 gap formula
    fail = 0
    for k in range(0, 200):
        n = 9 * k + 2
        for t in range(1, n // 2 + 1):
            if g(n) - (g(n - 2 * t) + t) != ceil(t / 9):
                fail += 1
    # 2) Algebraic ceil identity
    alg = 0
    for t in range(1, 100):
        for k in range((2 * t) // 9 + 1, (2 * t) // 9 + 30):
            n = 9 * k + 2
            a = Fraction(5 * (n - 2 * t), 9)
            if ceil(a + Fraction(t, 9)) - ceil(a) != ceil(Fraction(t, 9)):
                alg += 1
    # 3) Slack identities
    slack_fail = 0
    for k in range(1, 200):
        n = 9 * k + 2
        a = g(n - 1)
        s = 9 * a - 5 * (n - 1)
        s1 = 9 * (a - 1) - 5 * (n - 2)
        sb1 = 9 * (a - 1) - 5 * (n - 3)
        sb2 = 9 * (a - 2) - 5 * (n - 3)
        if not (s == 4 and s1 == 0 and sb1 == 5 and sb2 == -4):
            slack_fail += 1
        if g(n) - g(n - 3) != 2:
            slack_fail += 1
    out = {
        "pack_gap_formula_failures": fail,
        "algebraic_ceil_failures": alg,
        "slack_identity_failures": slack_fail,
        "ok": fail == 0 and alg == 0 and slack_fail == 0,
    }
    print(json.dumps(out, indent=2))
    return 0 if out["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
