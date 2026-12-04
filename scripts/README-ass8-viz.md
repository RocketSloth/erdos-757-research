# Ass8 Plotly viz (store fallback)

`Erdos-757-Research` was not checked out on the Ass8 worker VM, so the viz lives here.

## Run tests (Ass8.4)

```bat
cd scripts
python verify_phase11_ass8_geometry.py
```

Writes `data/certificates/phase11-ass8-geometry.json`.

## Run viz (Ass8.3)

```bat
pip install plotly
cd scripts
python plotly_ass8_anchor_viz.py --mode geometric --example Pasch --out ..\media\ass8-pasch-geometric.html
python plotly_ass8_anchor_viz.py --mode structural --example A_base --out ..\media\ass8-A_base-structural.html
```

Options: `--mode structural|geometric`, `--example A_base|O|Pasch|small_p3|private_C3`, `--triangles/--no-triangles`, `--spokes/--no-spokes`, `--labels/--no-labels`, `--out PATH.html`.

Offline single-file HTML (plotly.js bundled) — Windows-compatible.

**Disclaimer:** visual patterns are hypotheses, not proofs. Do not read Euclidean lengths as Sidon distances.
