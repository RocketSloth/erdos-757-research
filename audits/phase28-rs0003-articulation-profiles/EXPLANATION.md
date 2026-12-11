# Literal boundary obstruction

Use root boundary order [2, 4, 6, 11, 12, 23, 37, 98];mask bits mean forced(1)/banned(0) membership. The complete17-point local profile and all incoming branch messages are independently checked. Each full root vector has256 entries,one per exact boundary pattern.

For the pairwise-free triple {5,10,17},the optimal26-cost boundary masks for pairs{5,10},{5,17},{10,17} are respectively [65], [64], [64, 192]. Their intersection is empty. A26-cover satisfying all three centers would also satisfy each pair with the same boundary membership,which is impossible. The explicit combined profile minimum is27,with a saved cover attaining it. This gives an actual conditional boundary explanation rather than a scalar compatibility assumption.

For exchange,I={7},J={5,10} are free,but I+5 and I+10 each have an empty26-cost boundary list and minimum27. Individual omissions7 and10 even have two common optimal boundary masks [69, 197];their joint root values there are [27, 27]. Thus intersecting individual boundary masks alone is insufficient:the local profile and branch messages depend on the joint center activation. All source vectors/covers are retained in counterexample-profiles.json and boundary-obstruction.json.

This is a17-point mixed-constraint profile inside the existing arithmetic101-point host,not a new standalone arithmetic host or a universal recovery/density counterexample. The general conditional gluing proof is in PROOF.md;private-point matroid scope remains unchanged.
