# Theorems, proof structure and prior work

## What is minimized

Let $K$ be a compact convex subset of $\mathbb R^n$ with nonempty interior, $n\ge2$. For a probability $\mu$ on $K$, a positive rule through degree $d$ integrates every real polynomial of total degree at most $d$ by $\sum_{j=1}^t w_j f(x_j)$ with distinct sites in $K$, positive weights and total weight one. Its size is $t$. Write $m_d=\binom{n+d}{n}$ and $k_d=\lceil m_d/(n+1)\rceil$.

## Theorem A · One probability for all degrees

Set $g_d=k_d$ except that $g_2=n+1$ and the cases $(n,d)=(4,3),(2,4),(3,4),(4,4)$ have values $8,6,10,15$ respectively. For each such $K$ there exists a single atomless full-support probability for which the minimum is $g_d$ for **every** $d\ge1$. Positive rules with distinct interior sites attain the bound. The complex border rank of the homogenized moments is also $g_d$. The [main paper, pages 1–5](Cubature-in-Every-Degree.pdf) gives the definitions and proof.

1. At a fixed degree the differential of the moment map consists of evaluation columns and their weight-scaled derivatives. The Alexander–Hirschowitz theorem gives the generic threshold. Below it a polynomial relation on the homogenized moments excludes even limits of smaller complex decompositions when nonconstant moments are algebraically independent.
2. Start with finite positive atomic measures. Split weights and perturb the sites to get a regular representation at the next degree. With prescribed moments, retain independent columns to correct the weights. Surjectivity makes successful representations persist on an open neighborhood.
3. Nest neighborhoods with each closure inside the preceding one. At successive stages exclude algebraic relations, decrease the largest atom and put mass in a countable basis of open sets. Compactness gives a single probability satisfying all stages. Small covers also allow concentration on a set of Hausdorff dimension zero. A dense set of dimension zero can carry a full-support measure.

For any relative-interior moment vector through degree $r$, the general extension gives the sharp count $k_d$ for every $d\ge D$ if $D>r$, $D\ge5$ and $k_D\ge m_r$. The uniform triangle through degree 30 would give $D=54$ by this general argument alone.

## Theorem B · Closing the intervening degrees

On the standard triangle let $\lambda$ denote normalized area. The [main paper, pages 5–10](Cubature-in-Every-Degree.pdf) constructs two probabilities. One matches $\lambda$ through 30 and attains $\lceil(d+1)(d+2)/6\rceil$ from degree 31. The second matches $\lambda$ through 29, uses modified degree-30 moments and attains the same formula from 30. These assertions concern the same measure across degrees **within each row**.

The starting configuration has a nonsingular pinned degree-30 Jacobian. Degree 31 uses a 528-dimensional interpolation certificate. For 32–53 the proof reduces determinants to ordered triples and possible singleton remainders. Additional sites in these rank tests are interpolation witnesses. They are not lists of nodes for uniform integration at those degrees.

## Companion results

The [triangle paper](Triangle-Node-Bounds.pdf) proves existence of a cyclic 166-site positive interior rule for area within radius $10^{-45}$ of the supplied center. Uniqueness is local in a box of radius $10^{-42}$ with centroid coordinates fixed. The full differential is onto. A second proof uses cyclic invariants and face signs.

Lemma 3 shows that fixing the lower moments forces algebraic dependence of the top layer over their field whenever a representation uses fewer than $k_d$ sites. Differentiate the moment identities over that field and then contract against a polynomial vanishing to second order at the sites. Theorem 4 combines this obstruction with Lindemann–Weierstrass and a small explicit polynomial change of density. It gives the exact degree-30 minimum of 166 for that density.

Uniform area has rational moments. Lower bounds for nearby targets do not pass to this one. If fewer than $\binom{17}{2}=136$ real sites sufficed, a nonzero polynomial of degree at most 15 would vanish at all sites. Its square has positive area integral and zero quadrature value, a contradiction. This leaves 136–165 unexcluded. The companion also studies recurrence, oscillation and prescribed subsequences.

## Context and priority · 17 December 2026

- [Brambilla and Ottaviani](https://arxiv.org/abs/0705.4448) give the double-point interpolation theorem. [Di Dio and Schmüdgen](https://arxiv.org/abs/1703.01494), Proposition 52 and Theorem 53, give the fixed-degree differential count. Neither the count nor the dimension argument is claimed here.
- [Cubature Atlas](https://github.com/jukzi/cubature_atlas/commit/78c7760e58fbe97cf1fede9a3fd1beffcf1d6c6d) precedes this work. Our center 14 remains more than 0.025 from every node in its cyclic rule under all six triangle symmetries in planar maximum norm. [Exact comparison](Revision/compare_atlas.py) and [output](Revision/logs/comparison.log) document that distinction.
- See the [general literature review](EveryDegree/Literature.md) and [triangle literature review](NodeBounds/Literature.md). Unindexed or differently formulated results could anticipate these arguments. No exhaustive search of subscription databases is claimed.
