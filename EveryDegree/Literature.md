# Literature review and limits of the originality claim

17 December 2026. See the revised NodeBounds literature review for the 168- and 169-site historical comparisons and the starting data.

## Priority correction after audit

[**Jörg Kubitz, Cubature Atlas**](https://github.com/jukzi/cubature_atlas), [concept DOI 10.5281/zenodo.24037245](https://doi.org/10.5281/zenodo.24037245), precedes this draft. The initial search missed this repository. We withdraw any implication that 166 improves the public node count or that a cyclic rule or an interval proof at that count is unprecedented.

- [7 November 2026](https://github.com/jukzi/cubature_atlas/commit/575f8d4dfbb1a9324983d54aef20dc73b5547ba5) records a 166-site degree-30 rule with the Atlas label PI. The stored site at one-based index 15 has x + y = 1 exactly. The Atlas accepts the boundary. We do not cite this snapshot for strict interiority.
- [18 November 2026 at 23:33 UTC, 19 November in Madrid](https://github.com/jukzi/cubature_atlas/commit/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d) replaces the earlier rule with a cyclic formula. Its [interval proof record](https://github.com/jukzi/cubature_atlas/blob/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d/rules/minimal_pointcount_for_degree_n_PI/triangle/CA-T2-30-166-PI-MPC.proof) covers a 222-variable symmetry-reduced system. Repository dates are commit dates.
- We reran the November verifier on both stored configurations. Both passed. The cyclic data agree exactly with the reformatted December snapshot. The cyclic rule has minimum stored barycentric coordinate 0.00061820850281982, well above the reported displacement below 1.4 × 10⁻¹². In our independent rational data comparison the largest normalized ordinary moment residual is between 3.1 × 10⁻¹⁶ and 3.2 × 10⁻¹⁶. Exactness is an existence statement about a nearby root.
- Our one-based center 14 stays over 0.025 away from all cyclic Atlas sites even after minimizing over all six triangle symmetries in planar maximum norm. Moving the root in either certified box cannot erase that gap. The comparison establishes distinctness from those data. We make no global first-certificate claim. The priority of the simultaneous upper bounds and the dependence lemma remains uncertain. See Revision/ for code, credit and logs.

## Established input

- [Philipp J. di Dio and Konrad Schmüdgen, The multidimensional truncated moment problem, Carathéodory numbers](https://arxiv.org/pdf/1703.01494), Proposition 52, Theorem 53 and Corollary 54. This is the closest input. It gives the least number of sites for full differential rank in a fixed degree, including all exceptions used here. That number is not itself a new discovery.
- [Maria Chiara Brambilla and Giorgio Ottaviani, On partial polynomial interpolation](https://arxiv.org/pdf/0705.4448). The double-point interpolation theorem and maximal-rank criterion are established mathematics. Positive regular representations of open sets at fixed order follow by the inverse function theorem.
- [Philipp J. di Dio and Mario Kummer, Carathéodory numbers from Hilbert functions](https://doi.org/10.1007/s00208-021-02166-x). Worst-case atomic sizes for truncated moments are a distinct issue.
- [Blekherman and Teitler, On maximum, typical, and generic ranks](https://staff.math.su.se/shapiro/ProblemSolving/BlekhermanTeitler.pdf) concerns the fixed-variety rank framework. Complex border rank differs in principle from real positive rank. In this application the matching positive upper bound is supplied separately.
- [Lindemann–Weierstrass](https://mathworld.wolfram.com/Lindemann-WeierstrassTheorem.html) supplies the sole transcendence input for the explicit second degree-30 vector. It is not required in the abstract all-degree proof.

## What was searched

Prior to the extension and again after isolating its conclusions, searches covered multivariate cubature, Gaussian quadrature, minimal formulas in every degree, simultaneously optimal rules and all orders, generic rank and Carathéodory numbers of truncated moments, completely positive and symmetric tensor rank, positive Waring decomposition, generic measures, double-point interpolation and infinite sequences of moment vectors. Sources included arXiv, academic indexes, public preprints and indexed results on GitHub, Zenodo and Left to Solve, including public solution claims. The earlier review covers AI and numerical claims. No research files or private witness coordinates were sent as queries.

## Assessment

The searches did not locate an equivalent simultaneous all-degree construction. In particular the cited fixed-degree theorem does not by itself select one probability with simultaneous attainment. The construction here uses nested neighborhoods of regular atomic approximants with a separate lower-bound argument. The full-support atomless extension with exact low moments of area is a more specific target than any of the fixed-degree statements found. Novelty could still fail through unindexed literature, prior general results under different terminology, or an unpublished announcement. No first-ever or breakthrough claim is made. The classical components, including interpolation, compactness, Wronskians, determinant reductions and dimension counting, are not claimed as new.
