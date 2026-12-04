#!/usr/bin/env python3
"""Exact verifier for Phase IX Ass3–4 deletion-restoration slack identities.

Recomputes:
  - S_CE(n) = 9(g(n)-1)-5n per surviving residue
  - necessary budget 4|R|-5|D| vs S_CE
  - exact gaps g(n)-(g(n-|R|-|D|)+|R|)
  - Ass4 delete-5 / restore-3 gaps

Exit code 0 iff all expected identities hold.
"""
from __future__ import annotations

from collections import Counter
from math import ceil


def g(n: int) -> int:
    return ceil(5 * n / 9)


def S_CE(n: int) -> int:
    return 9 * (g(n) - 1) - 5 * n


SURVIVING = (1, 2, 4, 6, 8)
EXPECTED_S = {1: -5, 2: -1, 4: -2, 6: -3, 8: -4}


def main() -> int:
    failures: list[str] = []

    # Global S_CE constant on each residue
    for res in SURVIVING:
        vals = {S_CE(9 * k + res) for k in range(0, 300) if 9 * k + res >= 1}
        if vals != {EXPECTED_S[res]}:
            failures.append(f"S_CE residue {res}: got {vals}")

    catalog = [
        ("T5", 1, 1, {2}),          # survives only residue 2
        ("T6", 2, 1, set()),        # kills all
        ("Ass4", 3, 2, set()),      # kills all
        ("pack_t2", 2, 2, {2, 4}),  # fractional survivors
    ]
    for name, r, d, survive_frac in catalog:
        budget = 4 * r - 5 * d
        for res in SURVIVING:
            S = EXPECTED_S[res]
            frac_survive = budget <= S
            if frac_survive != (res in survive_frac):
                failures.append(
                    f"{name} res {res}: budget={budget}, S={S}, "
                    f"frac_survive={frac_survive}, expected {res in survive_frac}"
                )
            gaps = []
            for k in range(0, 200):
                n = 9 * k + res
                if n < r + d + 1:
                    continue
                gaps.append(g(n) - (g(n - r - d) + r))
            always_kill = bool(gaps) and all(gap <= 0 for gap in gaps)
            always_miss = bool(gaps) and all(gap > 0 for gap in gaps)
            if frac_survive:
                # CE-compatible residues must have strictly positive exact gap
                if not always_miss:
                    failures.append(
                        f"{name} res {res}: expected positive gaps on fractional survivor, got {Counter(gaps)}"
                    )
            else:
                # Overdrawing budget should exactly kill
                if not always_kill:
                    failures.append(
                        f"{name} res {res}: expected always kill, gaps={Counter(gaps)}"
                    )
            if name in {"T6", "Ass4"} and not always_kill:
                failures.append(f"{name} res {res}: T6/Ass4 must kill, gaps={Counter(gaps)}")

    # Ass4 exact identity on all residues
    for res in range(9):
        for k in range(0, 500):
            n = 9 * k + res
            if n < 6:
                continue
            gap = g(n) - g(n - 5) - 3
            if res in SURVIVING and gap != 0:
                failures.append(f"Ass4 gap at n={n}: {gap}")
            if res in (0, 7) and gap != -1:
                failures.append(f"Ass4 strong gap at n={n}: {gap}")

    # Fractional budget inequality via g >= 5m/9
    for r in range(0, 6):
        for d in range(0, 6):
            for n in range(r + d, 250):
                if 9 * (g(n - r - d) + r) - 5 * n < 4 * r - 5 * d:
                    failures.append(f"budget ineq fail r={r},d={d},n={n}")
                    break

    if failures:
        print("FAILURES:")
        for f in failures[:50]:
            print(" ", f)
        print(f"total={len(failures)}")
        return 1
    print("OK: Phase IX Ass3–4 slack identities verified")
    print("S_CE:", EXPECTED_S)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
