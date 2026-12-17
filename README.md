# One measure with optimal positive cubature in every degree

[**Singularitree**](https://github.com/Singularytree) · Research preprints · v1.0.0 · 17 December 2026

[Main paper](Cubature-in-Every-Degree.pdf) · [Triangle paper](Triangle-Node-Bounds.pdf) · [Theorems and prior work](RESULT.md) · [Verify](VERIFY.md) · [Cite](CITATION.cff)

**Can the same distribution of mass admit an optimal integration rule at every polynomial degree?**

Yes. On each compact convex body of dimension at least two, we construct one probability measure for which a positive weighted sum of function values attains the generic complex rank in every degree. Even allowing complex nodes and weights cannot reduce the number of evaluations for this measure.

The measure stays fixed. The points and weights can change with the degree. The measure has no atoms and gives positive mass to every relatively open nonempty region. It can nevertheless be concentrated on a set of Hausdorff dimension zero.

## Why one measure matters

Finding a suitable measure separately at each degree leaves open whether the choices are compatible. Our construction keeps earlier integration rules feasible as it imposes each new requirement. The fixed-degree rank formula is established work. The proposed contribution is attaining those ranks simultaneously. [The proof](Cubature-in-Every-Degree.pdf) is mathematical and uses no computation for Theorem A.

## The triangle examples

![The 166 certified node centers on an equilateral triangle, with the centroid in orange and one cyclic triple in teal](NodeBounds/triangle.svg)

*The uniform-area example has one centroid and 55 triples related by cyclic permutation. [Download the approximate coordinates and normalized weights](NodeBounds/Nodes166.csv).*

| Measure on the triangle | What the papers establish |
| --- | --- |
| Uniform area | A certified 166-node rule at degree 30. The minimum remains between **136 and 166**. |
| A specified nonuniform polynomial density | The degree-30 minimum is **exactly 166**. |
| A measure agreeing with area through degree 30 | Exact minima from degree 31 onward, beginning at **176**. |
| Another measure agreeing with area through degree 29 | Exact minima from degree 30 onward, beginning at **166**. |

The last two rows concern different constructed measures. [Jörg Kubitz’s Cubature Atlas](https://github.com/jukzi/cubature_atlas/commit/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d) had already reported 166 nodes and a cyclic interval proof. We certify a different configuration and use its differential in the extension argument.

## Reproduce the finite checks

Extract the complete source tree. On Windows double-click **Verify.cmd**. On Linux or macOS with Python 3.10 or later, run

```sh
python3 -B verify.py
```

Look for `PASS finite tests.` at the end. [VERIFY.md](VERIFY.md) covers the optional interval and modular checks, seven Lean files and remaining proof obligations. The general theorems rely on written arguments. [Review questions](REFEREE.md) identify where a counterexample would matter most.

## Credits and review

Singularitree prepared this project with AI assistance. [NOTICE.md](NOTICE.md) records contributions, attribution and reuse terms. The preprints have no claim of human peer review or confirmed priority. Please open an issue with a counterexample, a verification discrepancy or an earlier reference, identifying the theorem and page.
