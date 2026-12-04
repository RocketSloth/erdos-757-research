from __future__ import annotations

import hashlib
import json
import os
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
from typing import Dict, List, Tuple

# Ensure repository root on sys.path for direct invocation.
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from erdos757.self_similar import O_INTS
from erdos757.weak_sidon import is_weak_sidon


@dataclass(frozen=True)
class Certificate:
    script: str
    created_at_utc: str
    O: Tuple[int, ...]
    checks: Dict[str, object]


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def main() -> None:
    O = tuple(O_INTS)
    target = 269

    complements_all: List[Tuple[int, int]] = []
    for a, b in combinations(O, 2):
        if a + b == target:
            complements_all.append((a, b))

    nonboundary = [a for a in O if a not in (0, 269)]
    complements_nonboundary: List[Tuple[int, int]] = []
    for a, b in combinations(nonboundary, 2):
        if a + b == target:
            complements_nonboundary.append((a, b))

    # Useful modular identity in the weak-Sidon proof around the fixed point:
    # u_a := 251*a - 27169 satisfies u_a (mod 269) == 251*a (mod 269) since 27169 = 101*269.
    mod = 269
    inv251 = pow(251, -1, mod)
    u_mod: Dict[int, int] = {a: (251 * a) % mod for a in O}
    u_mod_nonboundary = {a: u_mod[a] for a in nonboundary}
    u_mod_values = list(u_mod_nonboundary.values())

    # sanity: injective residues on nonboundary points
    injective_nonboundary = len(set(u_mod_values)) == len(u_mod_values)

    # sanity: no two nonboundary residues sum to 0 mod 269 <=> no a+b == 269 among nonboundary points
    sums_to_zero_mod = []
    for a, b in combinations(nonboundary, 2):
        if (u_mod[a] + u_mod[b]) % mod == 0:
            sums_to_zero_mod.append((a, b))

    checks = {
        "O_is_weak_sidon": is_weak_sidon(O),
        "O_pair_count": len(O) * (len(O) - 1) // 2,
        "pairs_summing_to_269_all": complements_all,
        "no_distinct_pair_sums_to_269_all": len(complements_all) == 0,
        "pairs_summing_to_269_nonboundary": complements_nonboundary,
        "no_distinct_pair_sums_to_269_nonboundary": len(complements_nonboundary) == 0,
        "u_mod_nonboundary_injective": injective_nonboundary,
        "u_mod_nonboundary": u_mod_nonboundary,
        "inv251_mod269": inv251,
        "u_mod_pairs_summing_to_zero_mod269": sums_to_zero_mod,
    }

    cert = Certificate(
        script=str(Path(__file__).name),
        created_at_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        O=O,
        checks=checks,
    )

    payload = json.dumps(asdict(cert), sort_keys=True, indent=2)
    out_dir = Path("data/certificates")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"self-similar-weak-sidon-allK-certificate-{cert.created_at_utc.replace(':','').replace('-','')}.json"
    out_path.write_text(payload + "\n", encoding="utf-8")

    print(str(out_path))
    print("sha256:", sha256_text(payload))


if __name__ == "__main__":
    main()

