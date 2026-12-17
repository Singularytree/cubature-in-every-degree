# Triangle certificates

Read [the paper](../Triangle-Node-Bounds.pdf) and [verification guide](../VERIFY.md). The absolute minimum for degree 30 on the uniform triangle is unresolved here.

- certificate.json stores p, pin and A. Each row of p gives x,y,w with denominator 3 times 10^84. The omitted barycentric component is 1-x-y. Pin indices 0 and 1 fix the centroid position. The stored inverse multiplier is scaled by 10^40. See Sections 1–2 and check.py.
- second.json is the cyclic multiplier scaled by 10^62. audit.py reads only p from the primary certificate. It expands an invariant basis, differentiates independently and checks strict opposite face signs. See Section 3.
- centers.txt duplicates p as space-separated integers for Lean. Nodes166.csv gives x,y,z and normalized weight, truncating each rational center downward at 90 decimal places. export_nodes.py checks both files. Per component the error to the exact solution is at most 10^-45 + 10^-90 for x,y,w and 2 times 10^-45 + 10^-90 for z. Use barycentric coordinates with any nondegenerate triangle and multiply weights by its area for integration. The CSV describes uniform area only.
- controls.py checks a known degree-two formula, the scaled degree-15 Gram matrix modulo 1009, Robinson interpolation, ordinary moments, and seventeen negative controls including a wider-radius test. weight.py verifies Theorem 4's derivative integrals independently by coefficient expansion in integer arithmetic. The NodeBounds proof replay uses integer arithmetic. The separate prior-art comparison also includes the upstream Atlas interval program.

[Source](NodeBounds.tex) uses nodes.tex for the illustration. Run plot.py for the README graphic. Literature.md describes prior work. To regenerate the accepted numerical refinement, use a disposable copy with NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0 and run `python refine.py seed.npy recreated.json`. The finite replay does not require the numerical refinement.
