# Reproduction guide · v1.0.0

Extract the entire release ZIP or use a clean checkout. Work at the repository root. Read the scripts before running them. No GPU or network is required for the default finite checks. The final message begins with `PASS finite tests.` A printed `REJECT` during the negative controls is expected. Treat any nonzero exit as a failure.

## Windows

Double-click **Verify.cmd** or use PowerShell with Python 3.10 or later.

```powershell
py -3 -B verify.py --hash-only
py -3 -B verify.py
```

Optional extended replay in a disposable virtual environment. The extra path includes the default tests.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install python-flint==0.9.0
.\.venv\Scripts\python.exe -B verify.py --extra
```

## Linux and macOS

```sh
python3 -B verify.py --hash-only
python3 -B verify.py
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0
.venv/bin/python -B verify.py --extra
```

Only the last three lines need a virtual environment and the optional dependency. Run `python3 -B NodeBounds/check.py --pure` and `python3 -B EveryDegree/first.py --pure` to force Python integer matrix products even if FLINT is installed. Budget several minutes for the default tests on a CPU without FLINT.

## Reading the evidence

- The [extended Linux replay](Revision/logs/replay.log) ran on a Xeon Platinum 8370C with Python 3.12.16 and python-flint 0.9.0 in 103.751 seconds with peak child RSS of 434,408 KiB. It records the verification tree before final documentation, graphic and logs were added. The distributed SHA256SUMS covers the final files, including this log. SHA-256 checks consistency against a known copy and provides no signature.
- [NodeBounds](NodeBounds) uses 496 Bernstein equations and a pinned centroid. The integer checker tests radii 10⁻⁴⁵ and 10⁻⁴². A second 166-variable cyclic checker verifies face signs. Both use the same centers. There are 17 fault injections, including a large-radius control, and 15,376 integrals in the polynomial density check.
- [EveryDegree](EveryDegree) verifies a 528-dimensional product and determinant reductions at degrees 32–53, plus seven negative controls. The optional checks use Arb intervals in a different basis and modular rank over the field of order 65,537.
- [Revision](Revision) compares published decimal coordinates with rationals. For the separate upstream interval replay see the [Atlas instructions](Revision/Atlas/ATTRIBUTION.md). The default command does not execute upstream code.
- Per-file Lean logs in [Revision/logs](Revision/logs) report dependencies, timings and memory. In the recorded runs Bridge reached about 2.3 GiB. Lean and its dependency cache require additional disk space. The native Windows and macOS environments were not tested.

## Lean 4.24.0 and Mathlib v4.24.0

Use a separate working copy with Git and elan installed. For each of the two projects prepare its dependencies. These commands require internet during setup. From the repository root use PowerShell or a POSIX shell, replacing the last command with `py -3 -B verify_lean.py` on Windows.

```sh
cd NodeBounds/lean
lake update
lake exe cache get
cd ../../EveryDegree/lean
lake update
lake exe cache get
cd ../..
python3 -B verify_lean.py
```

With a preconfigured toolchain and Mathlib on LEAN_PATH, the tested Linux command is `python3 -B verify_lean.py --configured`. In that environment use `python3 -B Revision/parser_regression.py` to check two malformed inputs on disposable copies. The launcher supplies unambiguous source paths for include_str. Check the exit status and printed axiom dependencies. Do not accept placeholder proofs.

| Lean files | Scope |
| --- | --- |
| Finite, Rank31, Triples | Integer and combinatorial certificate tests. Large Boolean tests use native_decide, trusting Lean.ofReduceBool, the compiler and runtime. |
| Bridge | A contraction theorem conditional on differentiability and explicit operator inequalities. |
| Generic, Thresholds, Selection | Abstract recurrence, numerical inequalities, nested selection and energy lemmas. |

The logs identify uses of propext, Quot.sound and Classical.choice. The analytic translation of the certificates, the interpolation and transcendence inputs, and the measure constructions remain written mathematics. No complete headline theorem has been verified end to end in Lean.

## Rebuilding the papers

With a LaTeX distribution, run `pdflatex EveryDegree.tex` in EveryDegree and `pdflatex NodeBounds.tex` in NodeBounds. The corresponding release PDFs at the root have descriptive filenames. Build in a disposable checkout. PDF timestamps may differ. The numerical search and certificate generation are separate from verification. Historical unsuccessful experiments have been omitted.
