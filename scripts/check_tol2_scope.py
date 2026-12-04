"""Exact counterexample to the unqualified total-obstruction corollary."""
from collections import Counter
from itertools import combinations


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    edges = ((0,1,2),(0,3,4),(0,5,6),(1,3,5),(2,4,6))
    vertices = set(range(7))
    assert max(Counter(v for e in edges for v in e).values()) == 3
    assert all(len(set(a)&set(b)) <= 1 for a,b in combinations(edges,2))
    seen = {0}
    while True:
        expanded = seen | set().union(*(set(e) for e in edges if seen & set(e)))
        if expanded == seen:
            break
        seen = expanded
    assert seen == vertices
    maxima = []
    for size in range(2,8):
        maximum = max(sum(set(e) <= set(s) for e in edges)
                      for s in combinations(range(7),size))
        assert maximum <= size-2
        maxima.append(maximum)
    assert maxima == [0,1,1,2,3,5]
    residual = tuple(e for e in edges if 0 not in e)
    assert residual == ((1,3,5),(2,4,6))
    covers = [set(c) for c in combinations(range(1,7),2)
              if all(set(c)&set(e) for e in residual)]
    assert len(covers) == 9
    pairs = ((1,2),(3,4),(5,6))
    assert not any(all(c & set(p) for p in pairs) for c in covers)
    assert len(edges) <= len(vertices)-2
    print("F7: linear connected subcubic; hereditary maxima", maxima)
    print("T={0}; two singleton residuals; zero connectors; one obstructed center")
    print("UNQUALIFIED TOTAL COROLLARY REFUTED; F7-FREE QUALIFICATION REQUIRED")


if __name__ == "__main__":
    main()
