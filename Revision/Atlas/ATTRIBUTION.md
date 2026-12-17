# Public comparison data

Copyright © 2026 Jörg Kubitz. [Cubature Atlas](https://github.com/jukzi/cubature_atlas), [Zenodo concept record](https://doi.org/10.5281/zenodo.24037245). The Atlas credits Claude (Anthropic), commissioned and directed by Jörg Kubitz. Reproduced under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/). No endorsement is implied.

The following files are byte copies. Rule files were renamed to distinguish repository snapshots. In each tree the original rule stem is `rules/minimal_pointcount_for_degree_n_PI/triangle/CA-T2-30-166-PI-MPC`.

| Local file | Original | Git revision |
|---|---|---|
| 575f8d-rule.json | stem + .json | [7 November](https://github.com/jukzi/cubature_atlas/tree/575f8d4dfbb1a9324983d54aef20dc73b5547ba5) |
| 78c776-rule.json and 78c776-rule.proof | stem + .json and .proof | [18 November UTC](https://github.com/jukzi/cubature_atlas/tree/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d) |
| tools/verify_rigorous.py | same relative path | [18 November UTC](https://github.com/jukzi/cubature_atlas/tree/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d) |
| eb19af-rule.json | stem + .json | [17 December](https://github.com/jukzi/cubature_atlas/tree/eb19af2b0cb823a21cb93fb520059545a1396a07) |

The independent rational comparison in the parent folder and the new execution logs are separate from the Atlas. The default launcher reads the data and does not execute this third-party code. To rerun both interval checks from this directory after inspecting the script, with NumPy installed, use

    python -I -B tools/verify_rigorous.py --strict 78c776-rule.json
    python -I -B tools/verify_rigorous.py --strict 575f8d-rule.json

The logged runs used Python 3.12.16 and NumPy 2.3.5 with OPENBLAS_NUM_THREADS=1. The --report option supplied an output file. On a fresh replay use a path outside the checked archive to preserve its hashes. The tool recomputes the test from the rule JSON. The .proof is an archived report.
