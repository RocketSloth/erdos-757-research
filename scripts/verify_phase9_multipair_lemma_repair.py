#!/usr/bin/env python3
"""Verifier for OL-47 multipair Lemma A/B repair-or-demote.

Exact integer arithmetic. Independence from OPL / Erdos checkout.
Exit 0 iff Step-1 refutation witness checks and diophantine identities hold.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / "data/certificates/phase9-multipair-lemma-repair.json"


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def g(n: int) -> int:
    return ceil_div(5 * n, 9)


def is_3ap(x: int, y: int, z: int) -> bool:
    a, b, c = sorted((x, y, z))
    return a + c == 2 * b


def edges(S):
    S = list(S)
    return [tuple(sorted((x, y, z))) for x, y, z in combinations(S, 3) if is_3ap(x, y, z)]


def distances(S):
    S = sorted(S)
    return {S[j] - S[i] for i in range(len(S)) for j in range(i + 1, len(S))}


def is_45(S) -> bool:
    S = list(S)
    for Q in combinations(S, 4):
        if len(distances(Q)) < 5:
            return False
    E = [set(e) for e in edges(S)]
    for i, e1 in enumerate(E):
        for e2 in E[i + 1 :]:
            if len(e1 & e2) >= 2:
                return False
    return True


def alpha(S) -> int:
    S = list(S)
    n = len(S)
    for k in range(n, -1, -1):
        for T in combinations(S, k):
            if not edges(T):
                return k
    return 0


def main() -> int:
    cert = json.loads(CERT.read_text())
    failures = []

    # Diophantine
    for t in range(1, 41):
        a = 5 * t
        m = 9 * t - 1
        R = 9 * t - 5
        if 9 * a - 5 * m != 5:
            failures.append(f"slack identity t={t}")
        if g(R) != 5 * t - 2:
            failures.append(f"g(R) t={t}")
        if g(9 * t - 3) != 5 * t - 1:
            failures.append(f"g(9t-3) t={t}")
        if 9 * (5 * t - 2) - 5 * R != 7:
            failures.append(f"tight-R slack t={t}")

    w = cert["step1_refutation_witness"]
    core = list(w["core"])
    J = list(w["J"])
    ambient = list(w["ambient"])
    if sorted(ambient) != sorted([0] + core + J):
        failures.append("ambient mismatch")
    if not is_45(ambient):
        failures.append("witness not (4,5)")
    if not (is_3ap(0, 3, 6) and is_3ap(0, 11, 22)):
        failures.append("rays missing")
    if edges(J):
        failures.append("J not AP-free")
    a0 = alpha(J)
    aI0 = alpha(core + J)
    if a0 != 6 or aI0 != 7:
        failures.append(f"alpha mismatch a0={a0} aI0={aI0}")
    if aI0 - a0 != 1:
        failures.append("witness does not give lift 1")
    if a0 <= 4:
        failures.append("witness should have a0>=5")
    # Corrected Step-1: for a0<=4, 6 >= a0+2
    for a0_test in range(0, 5):
        if 6 < a0_test + 2:
            failures.append(f"corrected floor arithmetic a0={a0_test}")

    # Status labels present
    claims = cert["claims"]
    if claims.get("lemma_B_step1_alpha_I0_ge_a0_plus_2_always") != "REFUTED":
        failures.append("Step-1 claim not marked REFUTED")
    if claims.get("multipair_half_B_minCE_t_ge_2") != "INCOMPLETE":
        failures.append("multipair half not marked INCOMPLETE")

    if failures:
        print("FAIL", len(failures))
        for f in failures:
            print(" -", f)
        return 1
    print("OK")
    print("step1_refutation: lift", aI0 - a0, "on a0", a0)
    print("diophantine: t=1..40 ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
