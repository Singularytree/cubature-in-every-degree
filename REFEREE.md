# Questions for independent review

This is a guide to testing the preprints, written by the project’s AI assistant. It is not a journal referee report.

1. **Quantifiers.** In Theorem A the same probability must work across all degrees. Check the nesting of the closures on pages 4–5. Having a nonempty open set at each degree alone is insufficient. Verify the exceptions to the double-point theorem, the separate quadratic case, and the argument for the lower bound in the projective closure.
2. **Limit measure.** Check that every perturbation retains the old moment conditions and keeps the correcting weights positive. Verify the decay of the maximal atom and the small-ball covers. Full support does not imply a positive density.
3. **Triangle extension.** For Theorem B check the fixed 496 coordinates, the degree-31 rank after adding ten sites, the ordered limiting argument on pages 7–9 and the transition at degree 54. Distinguish the auxiliary rank witnesses from actual integration nodes. The independent computation uses a different basis at degree 31 and a prime-field rank calculation for degrees 32–53.
4. **Lower bound with fixed moments.** In the companion, Lemma 3 differentiates identities over the lower-moment field before combining them with the coefficients of a polynomial in a kernel. Verify this order and the transcendence input for Theorem 4. Check whether a stronger prior theorem implies this step.
5. **Uniqueness and scope.** Pinned local uniqueness says nothing about other roots outside that box. A regular 166-node rule gives an upper bound and a neighborhood result. A single uniform-area rule with at most 165 sites would improve the upper bound without refuting the nonuniform examples.
6. **Priority.** The 166-node count already appears in Cubature Atlas. A relevant earlier result for the main claim would construct a single measure attaining the sequence of rank values in every degree. Please identify exact hypotheses and whether the same measure must work throughout.

Report the theorem, page or source path, version, command and exact failure when possible. The [verification guide](VERIFY.md) separates machine checks from written deductions.
