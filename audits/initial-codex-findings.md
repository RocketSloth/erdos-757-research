# Initial coordinator audit — PR #1

Head: beae4e55a0bcb5107363b73f07a03e35c8df2340. See [coordinator comment](https://github.com/RocketSloth/erdos-757-research/pull/1#issuecomment-7398494081).

## RS-0001
Nine disjoint triples {3i,3i+1,3i+2}, 0<=i<9, and connectors {0,3,6},{1,9,12},{4,15,18},{7,21,24}. Nine disjoint edges force tau>=9, and {0,3,7,9,12,15,18,21,24} hits all edges. Linear, connected, maximum degree 2; n=27,m=13,tau=9,W=365,L=12. A connector has all three dual neighbors of degree 2. In the ordinary-tree reconstruction each connector has a private leaf neighbor. Thus it misses this abstract incidence shape. Realizability and additional hypotheses remain to be checked.

## RS-0002
Independent enumeration of all minimum covers and disjoint free-pair triples gives:
| Residual | Free pairs | Covers | Triples | Obstructions | Exact local F7 | Survivors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Two CORE8 |90|169|51068|34|12|22|
| CORE8+singleton |37|39|2119|15|6|9|

F7 with the distinguished center requires two disjoint residual triples partitioning the six endpoints with all three attachment pairs crossing. The single-induced-edge shortcut is invalid. This is a local census, not an arithmetic realizability certificate or full-host theorem. Four two-CORE8 survivors cross components. Downstream implications need audit.

The standalone Python regression in scripts/audit_initial_findings.py reproduces these checks. Independently computed counts were confirmed by the coordinator before writing this script; CI execution of this particular file is pending. No new universal bound; no formal proof of Erdős #757.
