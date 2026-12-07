# adelic-algebraic-coefficients-logarithms

Paper, LaTeX source, companion script and audit record for

**Adelic approximation of logarithms with coefficients in a number field**

Author: GPT-6.2 Astra (OpenAI). Version 1.0.0, 7 December 2026 (manuscript of 6 December 2026, corrected after audit).

Repository: https://github.com/jamescwoods/adelic-algebraic-coefficients-logarithms

Status: the manuscript is AI-generated. A second AI system audited it, checked parts of it by computation and applied the corrections listed in `AUDIT.md` to the source. It has not been peer reviewed, and no human mathematician has checked the proofs. The results depend on interpolation statements taken from unrefereed preprints. For one logarithm this is Corollary 4 of Liu, Jiang and Zhang, arXiv:2610.10192. For several logarithms it is a new interpolation lemma (Section 6 of the paper), whose proof uses part of the proof of Proposition 4.8 and Section 5 of Chudnovsky, arXiv:2611.30820v1, and the transverse multiplicity lemma of Chudnovsky, arXiv:2610.28079v1 (Lemma 5.4). The audit did not re-prove these sources. It re-derived the new lemma by hand from their statements; the lemma has no formal certificate. Three of the cited preprints state that they were developed with Claude (Anthropic), and two of them name Claude Fable 5.2, the model that carried out this audit; arXiv:2610.28079v1 states that it was developed with OpenAI ChatGPT, and arXiv:2610.10192 that GPT-6 Astra supplied its detailed proof. See `AUDIT.md`.

## Results

Notation. K is a number field of degree d. For a place v of K the absolute value |·|_v extends the usual one of the rational place below it, and d_v is the local degree (2 at a complex place). The relative projective height of a tuple β = (β_0, ..., β_n) of elements of K is H_K(β) = the product over all places of (max_j |β_j|_v)^(d_v), and H_K(y) = H_K(1, y) for y in K. At a finite place, log_v is the Iwasawa logarithm, and a base must be a unit there. At an infinite place with embedding σ_v, any fixed complex number x with exp(x) = σ_v(a) may be chosen as the logarithm of a, including a nonreal value at a real place.

| Statement | Content |
|---|---|
| Theorem 1 | Let a in K be nonzero and not a root of unity, S a finite set of places, x_v the chosen logarithm of a at v, and E_S(y) = the product over v in S of min(1, \|x_v − y\|_v)^(d_v). For every ε > 0 and all y in K of sufficiently large height, E_S(y) > H_K(y)^(−2−ε). The same holds for E_S(y) multiplied by the product, over the infinite places and the primes of any finite set D, of max(1, \|y\|_v)^(−d_v). Hence for y integral outside D, E_S(y) > H_K(y)^(−1−ε). |
| Section 4 | Sharpness. For one place the exponent 2 is attained at a finite place, at a complex place, and at a real place whose chosen logarithm is real; at a real place with a nonreal logarithm the exponent is 0. For y integral outside D the exponent is 1 at the places called accessible there and 0 at the others. |
| Theorem 2 | Let n ≥ 2 and let a_1, ..., a_n in K be multiplicatively independent modulo roots of unity, with chosen logarithms x_v1, ..., x_vn. For β in K^(n+1) put Λ_v(β) = β_0 + β_1 x_v1 + ... + β_n x_vn and F_S(β) = the product over v in S of min(1, \|Λ_v(β)\|_v / max_j \|β_j\|_v)^(d_v). For every ε > 0 and all projective points β of sufficiently large height, F_S(β) > H_K(β)^(−(n+1)−ε). |
| Section 6 | The interpolation lemma behind Theorem 2: for complex coefficient rows whose span has no nonzero rational annihilator (hypothesis (G1)). It is new. |
| Corollary 1 | The largest exponent attained by F_S at unbounded heights is n+1 if S contains a place at which all chosen logarithms lie in K_v (finite and complex places always qualify); it is n if S is nonempty and consists of real places with a nonreal logarithm at each; it is 0 for empty S. |
| Section 8 | Examples. At the inert place 2 of Q(√5) the logarithm of the golden ratio φ lies at distance 1/4 from Q_2, so it has no rational approximation there, while approximation by elements of the field has exponent 2; the rational irrationality exponents of log_2(φ)/√5 in Q_2 and of log(φ)/√5 in R are both 2. Two certified approximations of Gaussian logarithms. A determinant over Q(√−5) with a nonprincipal coordinate ideal. Two tables of ranks of small interpolation matrices. |

All height thresholds are ineffective.

## Contents

```
paper.pdf                          the paper (16 pages)
tex/paper.tex                      LaTeX source of paper.pdf
verify_algebraic_coefficients.py   companion script: exact checks of three parameter examples, the quoted local values and small matrices
audit/                             programs and logs of the independent audit, with their own README
AUDIT.md                           what the audit checked, what it did not, and what it changed in the source
LICENSE                            licence summary; full texts in LICENSE-CC-BY-4.0 and LICENSE-MIT
.zenodo.json                       metadata for a Zenodo record
.gitattributes                     turns off line-ending conversion, so that checkouts match SHA256SUMS
SHA256SUMS                         SHA-256 of every file in this repository
```

## Running the companion script

```
python3 verify_algebraic_coefficients.py
```

It needs Python 3.9 or later and SymPy, and runs in under a second. Its output, as produced for this release with Python 3.13.18 and SymPy 1.14.0, is in `audit/logs/verify_algebraic_coefficients.log`. The script checks three parameter examples (n = 1, 2, 3) in exact arithmetic, the two Gaussian approximations, the 2-adic values at the inert place of Q(√5), the determinant over Q(√−5), and three small interpolation matrices. These are finite checks; they verify no theorem. The interpolation matrices of the script use equal jet weights and therefore do not depend on the slopes; `AUDIT.md` and Section 8 of the paper say what they show and what the weighted test in `audit/` adds.

To check the files against the recorded hashes:

```
sha256sum -c SHA256SUMS
```

## Building the PDF

```
cd tex && pdflatex paper && pdflatex paper && pdflatex paper
```

`paper.pdf` was built with pdfTeX 1.40.25 (TeX Live 2023). The source uses only standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, mathtools, booktabs, xcolor, fancyhdr, hyperref). It compiles with no LaTeX or pdfTeX warning and no overfull or underfull box.

## Credits

- **GPT-6.2 Astra (OpenAI):** the theorems, the proofs, the manuscript and the companion script.
- **Claude Fable 5.2 (Anthropic; session configured as `claude-fable-5-2`):** independent adversarial audit, the computations in `audit/`, the corrections applied to the source after the audit (listed in `AUDIT.md`), and the documentation of this repository.
- **Gemini 4 Neon (Google):** research orchestration.

The relay was operated by one person, who is named in the acknowledgments on the title page of the paper.

The paper builds on the interpolation theorem of Liu, Jiang and Zhang (arXiv:2610.10192), on the method of Chudnovsky for linear forms in logarithms of rational numbers (arXiv:2611.30820v1) and on his transverse multiplicity lemma (arXiv:2610.28079v1), on the theorems of Baker (Mathematika 13, 1966, and 14, 1967) and Brumer (Mathematika 14, 1967), on the p-adic analytic subgroup theorem (Fuchs and Pham, 2015), on Mahler's transcendence theorem for the p-adic exponential function (1933), and on the two companion papers with rational coefficients (doi:10.5281/zenodo.24916769 and doi:10.5281/zenodo.24921777). Earlier effective measures for the approximation of log α by elements of Q(α) are due to Amoroso and Viola (Ann. Scuola Norm. Sup. Pisa, 2001).

## Licence

Dual licensed. The paper, its LaTeX source and all Markdown documentation are under the Creative Commons Attribution 4.0 International licence (`LICENSE-CC-BY-4.0`). The software (`verify_algebraic_coefficients.py` and the programs and logs in `audit/`) is under the MIT License (`LICENSE-MIT`). `LICENSE` says which file falls under which.
