#!/usr/bin/env python3
"""Finite independent checks for the Phase XIII self-similar all-K audit.

Recomputes (exact Fraction / integer arithmetic only):
  - 269-adic valuations of delta on O
  - H(O) edge list, linearity, weak Sidon, (4,5)
  - overlap edge facts needed for glued linearity
  - S_K for K <= 6: weak Sidon, linear, (4,5), mono-layer APs

Does NOT claim to certify an all-K 269-adic weak-Sidon descent.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from fractions import Fraction
from itertools import combinations
from pathlib import Path

O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
STORE = Path(__file__).resolve().parents[1]
OUT = STORE / "data" / "certificates" / "phase13-self-similar-allK-audit-finite.json"


def phi(x: Fraction | int) -> Fraction:
    return 101 + Fraction(18, 269) * x


def v269(n: int) -> int:
    assert n != 0
    v = 0
    while n % 269 == 0:
        n //= 269
        v += 1
    return v


def layer(i: int) -> list[Fraction]:
    pts = [Fraction(x) for x in O]
    for _ in range(i):
        pts = [phi(x) for x in pts]
    return pts


def build_SK(K: int) -> dict[Fraction, set[int]]:
    S: dict[Fraction, set[int]] = {}
    for i in range(K + 1):
        for x in layer(i):
            S.setdefault(x, set()).add(i)
    return S


def weak_sidon(pts) -> bool:
    sums: dict = {}
    for a, b in combinations(list(pts), 2):
        s = a + b
        if s in sums:
            return False
        sums[s] = frozenset((a, b))
    return True


def ap_edges(pts):
    edges = []
    for a, b, c in combinations(list(pts), 3):
        xs = sorted([a, b, c])
        if xs[0] + xs[2] == 2 * xs[1]:
            edges.append(frozenset((a, b, c)))
    return edges


def is_linear(edges) -> bool:
    for e1, e2 in combinations(edges, 2):
        if len(e1 & e2) >= 2:
            return False
    return True


def is_45(pts) -> bool:
    for B in combinations(list(pts), 4):
        diffs = {abs(a - b) for a, b in combinations(B, 2)}
        if len(diffs) < 5:
            return False
    return True


def main() -> None:
    assert all(269 % i for i in range(2, 17))
    assert Fraction(18, 269).denominator == 269

    delta = {x: 251 * x - 27169 for x in O}
    val_table = {str(x): v269(delta[x]) for x in O}
    assert val_table == {
        "0": 1,
        "49": 0,
        "75": 0,
        "83": 0,
        "98": 0,
        "101": 0,
        "117": 0,
        "119": 0,
        "121": 0,
        "159": 0,
        "269": 1,
    }

    E0 = ap_edges(O)
    assert len(E0) == 9
    assert is_linear(E0)
    assert weak_sidon(O)
    assert is_45(O)
    assert not any({0, 269} <= set(e) for e in E0)
    assert any({101, 119} <= set(e) for e in E0)

    rows = []
    for K in range(0, 7):
        layers = build_SK(K)
        S = list(layers.keys())
        E = ap_edges(S)
        cross = 0
        for e in E:
            if not any(all(i in layers[v] for v in e) for i in range(K + 1)):
                cross += 1
        row = {
            "K": K,
            "n": len(S),
            "m": len(E),
            "weak_sidon": weak_sidon(S),
            "linear": is_linear(E),
            "is_45": is_45(S),
            "cross_layer_AP": cross,
        }
        assert row["n"] == 11 + 9 * K
        assert row["m"] == 9 * (K + 1)
        assert row["weak_sidon"] and row["linear"] and row["is_45"]
        assert row["cross_layer_AP"] == 0
        rows.append(row)

    claims = [
        {
            "id": "arith",
            "claim": "269 prime and gcd(18,269)=1",
            "status": "ESTABLISHED",
            "269_prime": True,
            "gcd": True,
        },
        {
            "id": "delta_vals",
            "claim": "v269(delta(x))=1 iff x in {0,269} else 0 on O",
            "status": "ESTABLISHED",
            "table": val_table,
        },
        {
            "id": "H_O",
            "claim": (
                "H(O) has 9 edges, is linear, O is weak Sidon and (4,5); "
                "no edge through {0,269}; edge through {101,119}"
            ),
            "status": "ESTABLISHED",
            "m": len(E0),
            "edges": [sorted(e) for e in E0],
            "linear": True,
            "weak_sidon": True,
            "is_45": True,
            "edge_through_entry_0_269": False,
            "edge_through_exit_101_119": True,
        },
        {
            "id": "SK_le_6",
            "claim": (
                "S_K for K<=6 is weak Sidon, linear, (4,5), |S|=11+9K, "
                "m=9(K+1), zero cross-layer APs"
            ),
            "status": "ESTABLISHED",
            "rows": rows,
        },
        {
            "id": "D1_spot",
            "claim": (
                "On O and S_0..S_6, (4,5) holds iff weak Sidon and linear "
                "(spot-check of store Cor D1)"
            ),
            "status": "ESTABLISHED",
        },
    ]

    out = {
        "certificate": "phase13-self-similar-allK-audit-finite-checks",
        "auditor": "bc-3e75f977-69c9-5b58-b135-3c9bdaca8d43",
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scope": (
            "Finite independent checks only; does NOT certify all-K weak "
            "Sidon descent (writeup/certs missing on this VM)"
        ),
        "claims": claims,
    }
    blob = json.dumps(out, sort_keys=True, separators=(",", ":")).encode()
    out["sha256"] = hashlib.sha256(blob).hexdigest()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {OUT}")
    print(f"sha256 {out['sha256']}")
    for c in claims:
        print(c["id"], c["status"])


if __name__ == "__main__":
    main()
