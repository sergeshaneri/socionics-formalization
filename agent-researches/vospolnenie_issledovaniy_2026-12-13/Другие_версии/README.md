# Cullinane / Diamond Theorem ↔ socionics: reproducible computations

Python 3 only; no external packages are required.

Run:

```bash
python run_all.py
```

Files:

- `core.py` — binary coordinates, projective points/lines/planes, socionic trait names, group law.
- `01_pg32_socionics.py` — 15 points, 35 lines, 15 planes of `PG(3,2)`, incidence and the `1+6+12+16` line classification.
- `02_relation_affine_action.py` — left/right affine transvections from the relation-group law; derives `7/11/7`, `7/7/3`, and subgroup-fiber counts `7/15/11`.
- `03_8t9_function_partitions.py` — exact 16 Model-A function permutations, parity/order/transitivity checks, action on all 35 unordered `4+4` function partitions, and conjugacy to the LMFDB 8T9 generators.
- `04_spreads_packings.py` — exhaustive generation of 56 spreads and 240 packings of `PG(3,2)`.
- `05_negative_symplectic_test.py` — checks a tempting but false identification: the 15 tetrachotomies with subgroup identity fiber are not the 15 totally isotropic lines of any nondegenerate alternating form in the present coordinates.
- `outputs/` — CSV/JSON results.

Coordinate convention in the scripts:

`(e,n,d,c)` = extraversion, irrationality, democracy, carefree bit; addition is over `F_2`.

The nonabelian composition law is

`(e,n,d,c)*(E,N,D,C) = (e+E,n+N,d+D,c+C+dN)`.

The 15 named traits are represented by the 15 nonzero linear forms in these four coordinates.
