# Independent audit programs

These programs were written by the auditing system (Claude Fable 5.2) on 6 and 7 December 2026, during the audit of the paper. They were written separately from the author's companion script and import nothing from it. They are not part of any proof. `AUDIT.md` in the repository root says what the audit covered and what it did not.

The programs were written against the manuscript as supplied for audit:

| Supplied file | SHA-256 |
|---|---|
| `Adelic_Algebraic_Coefficients_Logarithms.tex` | `ea35c33025198e1674c079c765d4d18cf4d2168ef7548095dc2ccc9992ad0caa` |
| `Adelic_Algebraic_Coefficients_Logarithms.pdf` | `2c56ec83fe6428cc5f4dc9d5336a67a3fd4c99cfde7388ae896f13a4956e2094` |
| `verify_algebraic_coefficients.py` | `5a9ec4fef97af1ab046f156e45bc50634979bf8c2271622c148b2b06d1e17c38` |

The companion script is unchanged in this repository. The paper in this repository is the corrected one; item 6 of the checks in its Section 8 now reports the results of `weighted_slopes.py`.

## Files

| File | Content |
|---|---|
| `witnesses.py` | Recomputes the numerical witnesses of the section "Quadratic examples and exact arithmetic", independently of the author's script. |
| `weighted_slopes.py` | Builds interpolation matrices for the chart (G2) of the section "Interpolation for algebraic coefficient rows", for rational and irrational slopes. |
| `logs/witnesses.log` | Output of `witnesses.py`. |
| `logs/weighted_slopes.log` | Output of `weighted_slopes.py`. |
| `logs/verify_algebraic_coefficients.log` | Output of the author's script as run for the audit (Python 3.13.18, SymPy 1.14.0). |

## Running

From the repository root:

    python3 audit/witnesses.py          # under a second
    python3 audit/weighted_slopes.py    # about three seconds

Both programs use the Python standard library only (Python 3.8 or later) and exact arithmetic. The logs were produced with Python 3.13.18. The checks are `assert` statements, so run the programs without `-O`; each program ends with `ALL CHECKS PASSED` or stops at a failed assertion.

## What the programs show

**1. The printed witnesses are correct (`witnesses.py`).**

- Inert place 2 of Q(√5): v_2(log_2 φ - 14√5/13) = 17 and v_2(log_2 φ + 314√5) = 12, with relative heights 980 and 492980. The coefficients of log_2 φ in the basis (1, φ) modulo 2^16 are (45370, 40332), the values printed in Paper 6.
- Gaussian witnesses: for (22 + 86i)/(102 + 17i), H_K = 10693 and the squared error is 6.7e-10, below H_K^-2 = 8.7e-9. For 51i/55, H_K = 3025 and the squared error is 5.1e-10, below H_K^-2 = 1.1e-7. The targets are enclosed by rational bounds for arctan and atanh.
- Q(√-5): the cleared eight-row minor 186187776 - 51511296√-5 has norm 47932956009824256. The coordinate ideal (2, 1 + √-5) has index 2 and is not principal, so the point (1 + √-5 : 2) has relative height 6/2 = 3.

**2. The paper's unweighted interpolation test does not see the slopes (`weighted_slopes.py`, part U).**

The test of the companion script (item 6 of the checks in Section 8 of the paper and the first two rows of its first table) uses two centres, all monomials of degree at most 5 and all jets of order at most 2, a 30 by 126 matrix. The program rebuilds that matrix for four slope packets:

| Slopes | Hypothesis (G1) | Rank |
|---|---|---|
| √2 and 1 + √2 (the paper's row 1) | holds | 30 |
| √2 and √2 (the paper's row 2) | holds | 30 |
| 1 and 1 | fails | 30 |
| 0 and 0 | fails | 30 |

The rank is 30 in every case. When all jet weights are equal, the conditions at a centre are the complete 2-jet at that point, and the change of chart that carries the slopes is an invertible change of local coordinates, so the conditions do not depend on the slopes. This is why the paper's first table shows the same minor, 904 modulo 1009, in its first two rows. The test checks Hermite interpolation at two points and nothing about (G1).

**3. A weighted test does see them (`weighted_slopes.py`, part W).**

One centre (2, 3; 1/3, 2/5), torus source weight 2, torus jet weight 1, additive source weights (1, 1), θ = 1/4 (additive jet weight 4), H = 8, a 56 by 175 matrix:

| Slopes | Hypothesis (G1) | Rank |
|---|---|---|
| 1 and 1 | fails | 49 (defect 7) |
| √2 and √2 | holds | 56 (full) |
| √2 and 1 + √2 | holds | 56 (full) |
| 1 and 2 | holds | 56 (full) |
| 3/2 and 3/2 | fails | 56 (full) |
| 7/5 and 7/5 | fails | 56 (full) |
| 0 and 0 | fails | 45 (defect 11) |

For the repeated slope 1 an elementary count predicts a defect of at least 3: on the line t_1 = t_2, u = 0 through the centre both additive coordinates are constant, the polynomials restrict to a space of dimension 5, and the conditions contain the first 8 Taylor coefficients along that line. For the repeated slopes 3/2 and 7/5 the corresponding curve has higher degree and forces no defect at this size. Every case in which (G1) holds has full rank, and rank is lost only in cases where (G1) fails.

## Arithmetic

Matrices with entries in Q(√2) are reduced modulo the primes 10007 and 99991, with √2 sent to a square root of 2. A rank found modulo a prime is a lower bound for the true rank, so full rank modulo a prime proves full rank. The two deficient cases have rational slopes and are confirmed in exact rational arithmetic.

## Limits

These are finite checks of printed numbers and of small matrices. They verify no theorem. The weighted test uses small weights (ratio of torus source weight to torus jet weight equal to 2), not the separated weights required by (G3) of the paper, and one centre. The audit did not re-prove the interpolation results of the sources the paper builds on.
