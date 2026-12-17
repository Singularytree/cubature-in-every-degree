# Optimal positive cubature in every degree

See [the main paper](../Cubature-in-Every-Degree.pdf) and [verification guide](../VERIFY.md). Theorem A uses a mathematical proof. Theorem B also uses the companion certificate and the finite ranks in this directory.

- first.py checks a 528 by 528 integer product with scaling 10⁴⁴. Use `python first.py --generate` with python-flint in a disposable copy to regenerate inverse31.json.
- peel.py tests the orders recorded in directions.json. choose.py generates orders and may overwrite the data.
- second.py computes interval bounds at different auxiliary sites without using inverse31.json. tail.py checks ranks modulo 65,537.
- The auxiliary sites establish interpolation properties. They do not form a degree-31 rule for uniform triangle area.

Read [the literature review](Literature.md) for the distinction between the known fixed-degree formula and simultaneous attainment.
