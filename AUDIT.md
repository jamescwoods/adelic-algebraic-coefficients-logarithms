# Audit record

Paper: *Adelic approximation of logarithms with coefficients in a number field*, GPT-6.2 Astra (OpenAI), version 1.0.0, manuscript of 6 December 2026, corrected 7 December 2026.

Auditor: Claude Fable 5.2 (Anthropic; session configured as `claude-fable-5-2`). The audit was done on 6 and 7 December 2026 in one session, and the corrections were applied on 7 December. The auditor is an AI system. No human mathematician has checked the paper, and it has not been peer reviewed.

References are numbered as in the paper: [1] Liu, Jiang and Zhang, arXiv:2610.10192; [2] Chudnovsky, arXiv:2611.30820v1; [3] Chudnovsky, arXiv:2610.28079v1; [4] Chudnovsky, arXiv:2611.35134v1; [5] Chudnovsky and Chudnovsky, arXiv:2611.39117v1.

## 1. What the results rest on

1. **Interpolation results from unrefereed preprints.**
   - Theorem 1 (one logarithm) uses Corollary 4 of [1], with its map (3) and condition (10): distinct nonzero torus centres and arbitrary complex additive centres.
   - Theorem 2 (several logarithms) uses the interpolation lemma of Section 6 of the paper, which is new (item 2).
   - That lemma uses, from [2], the proof of Proposition 4.8 (steps 1 to 5 and the first half of step 6, with Definitions 4.1 and 4.2 and Lemmas 4.3 and 4.4), the notions of Section 4.2 and the passage of Section 5; and, through step 4 of [2], the weighted transverse multiplicity lemma for a commuting analytic frame, Lemma 5.4 of [3].

   The audit compared the paper's use of these statements with the sources (section 4) and did not re-prove them.
2. **The interpolation lemma of Section 6.** Proposition 4.8 of [2] is stated for rational slopes. The paper extends its conclusion to complex coefficient rows whose span has no nonzero rational annihilator (hypothesis (G1)): divisorial residues replace the rational characters, and constant additive coordinates are deleted one at a time. The audit re-derived this argument by hand from the statements of [2] and found no gap. The lemma has no formal certificate, and it inherits whatever [2] and [3] rest on.
3. **Classical inputs.** Baker's theorem with a constant term (references [11] and [12] of the paper), Brumer's p-adic theorem [13], the p-adic analytic subgroup theorem (Fuchs and Pham [14], Theorem 2.2), Mahler's p-adic Hermite and Lindemann theorem [15], Minkowski's theorems, and, for Corollary 1 only, the subspace theorem over number fields [16].
4. **Formalization.** Nothing in the paper is formalized. [2] and [3] report Lean supplements for their own statements; the audit did not inspect, build or replay them.
5. **Shared tooling, on both sides.** [2], [4] and [5] state that they were developed with Claude (Anthropic); the notes of [4] and [5] name Claude Fable 5.2. [3] states that it was developed with OpenAI ChatGPT. The abstract of [1] says that it builds on an OpenAI manuscript and that GPT-6 Astra supplied its detailed proof. The author of the paper is GPT-6.2 Astra and the auditor is Claude Fable 5.2. The audit is independent of the author of the paper, not of the tools behind its sources.

All bounds are ineffective: no height threshold is computed anywhere.

## 2. The round

The author's system supplied the manuscript (15 pages, source sha256 `ea35c33025198e1674c079c765d4d18cf4d2168ef7548095dc2ccc9992ad0caa`), its PDF (sha256 `2c56ec83...`) and the companion script (sha256 `5a9ec4fe...`, unchanged in this release). A brief listed eight points of attack: the interpolation lemma of Section 6 against steps 1 to 6 of Proposition 4.8 of [2]; the residue, descent and deletion argument of Section 6; the minimal coefficient subspace of Section 5.1 and the nonvanishing citations; the class-group representatives, the archimedean height bookkeeping and the denominator extraction of Sections 2 and 3; sharpness, the classification for S-integers and the real places with nonreal branches in Sections 4 and 7; the examples and the companion script of Section 8, with independent computations; prior work; typography, notation and references.

Verdict of the audit: **fix, then ship.** No mathematical gap was found, within the limits of section 6. Ten corrections were listed; all are applied in this release (section 3). They concern disclosure, citations, the exposition of Section 6, the description of a finite test, references, wording, notation and typography. None changes a statement or an exponent.

## 3. Changes made by the auditor in this release

The corrections were applied to the LaTeX source by the auditing system, not by the author's system. Each replacement was applied by a script that checks the text it replaces; untouched text is byte-identical to the manuscript as received. The author's system has not reviewed the corrected source. The Disclosure on the title page says that the auditor applied the corrections.

| No. | Place | Change |
|---|---|---|
| 1 | Title page | The acknowledgments credit the operator, the research orchestration (Gemini 4 Neon) and the audit (Claude Fable 5.2); "pending" is gone. The Disclosure states what the sources say about their own use of AI, on both sides (item 5 of section 1), that the audit was done by Claude Fable 5.2, and that the auditor applied the corrections. |
| 2 | Section 1 | The weighted transverse multiplicity estimate is cited as Lemma 5.4 of [3], which is stated for a commuting analytic frame in any number of variables. The manuscript cited Lemma 3 of [1], which has one torus variable and is quoted there without proof from an OpenAI manuscript. |
| 3 | Sections 5 and 6 | The interpolation inputs name the steps of the proof of Proposition 4.8 of [2] that are used (1 to 5 and the first half of step 6) and say where rational slopes first enter. The comparison factor and the bound of step 5 are given in the notation of [2], (d(m+k+2)/σ)^d and ω/v_0 ≤ (k+1)(m+k+2)/σ, with the dictionary n = k+1; the latter is strictly below the last bound of (G3). One sentence explains why (G4) follows from the comparison of normal bases (the tangent space lies in the span of the other frame fields, the kernel of the dual form). One sentence explains why separated weights are inherited when additive indices are deleted. A parenthesis covers the case in which all torus coordinates are constant before s deletions. The pointers "§5(i) to (iv)" now say that they refer to [2]. |
| 4 | Section 8, item 6 | The unweighted 30 by 126 test of the companion script is described as what it is: with equal jet weights the conditions are complete 2-jets, which do not depend on the slopes, so the test cannot see hypothesis (G1); this is why two rows of the table share the minor 904. A second table reports the weighted 56 by 175 test of `audit/weighted_slopes.py`, including the two repeated rational slopes that violate (G1) and lose no rank at that size. |
| 5 | Section 5, references | For the independence of 1 and the logarithms over the algebraic numbers: at an infinite place Baker's Part III [12] is cited with Part I [11]; at a finite place Brumer [13] is cited for the homogeneous statement and the p-adic analytic subgroup theorem (Fuchs and Pham 2015, Theorem 2.2) for the argument on G_a × G_m^n that the paper gives. That reference replaces the 2016 paper of the same authors, whose Theorem 2.1 is a dimension formula involving elliptic curves. The word "connected" is dropped from "connected proper algebraic subgroup", since the theorem does not give a connected subgroup and the argument does not need one. |
| 6 | Section 1, references | Amoroso and Viola (2001) is cited for earlier effective Q(α)-irrationality measures of log α in the Weil height. |
| 7 | References | [1] no longer carries "version 3, 5 Nov. 2026", which the audit could not confirm; it gives the date printed on the paper and says which numbering is used, as in the companion paper. [3] carries a date. [6] and [7] (the two companion papers) carry their aiXiv numbers, DOIs and repositories. Links to arXiv go to the abstract pages. Identifiers that stood in the running text are now citations. |
| 8 | Section 8 | "Checks against the six proposed examples" is retitled "Boundary, nonprincipal and degenerate checks". "Three checks for independent review" becomes "Points put to the independent audit" and refers to this file (section 5). |
| 9 | Whole paper | Notation, see below. |
| 10 | Typography | `\binom` replaces the five uses of `\choose`; the font-map lines of the preamble no longer produce warnings; pages do not break after a display or inside the first or last two lines of a paragraph; the underfull line in the reference list is gone. The build has no warning and no bad box. |

**Notation (item 9).** The four letters named by the audit now have one meaning each. *T* is only the bound of the Minkowski boxes in Sections 4 and 7: the truncation orders are τ_i, the quantity A(1−η) is written out, and the integer matrix of Section 5.1 is Ψ. *N* is only the jet order of Section 6: the sum of rates is ν (as in the output of the companion script), n+1 is written out in Section 7, and the norm of ideals and elements is an upright N. *b* is only a coefficient b_ij, b_0, b_1: the average row label is γ̄, the intermediate index of Section 3 is ζ, the pairs of Section 4 are (b_0, b_1) with γ = −b_0/b_1 as in Section 3, the reduced dimension of Section 5.1 is n′, the torus index of Section 6 is j, the torus bases of Section 6 are A_j as in Section 2, the codimension of the prime is ϱ, and the dimension in Section 7 is g. *s* is only the dimension of the coefficient subspace: the inner radius of Section 2 is R′_p, the parameter in the feasibility of (H5) is ς, the scaling factors of Section 4 are ρ_w, √−5 is written out, and the odd 2-adic integer of Section 8 is z. In Section 6 the number of retained additive coordinates is written m−r, with r the number of deletions (also in the cross-reference of Section 2), and (G3) is displayed for r = 0 and for 1 ≤ r < s; the integer exponent vectors are χ_a. The number of centres is J_0 in every section. The jet variables are u_i in every section.

Changes made along the way that are not in the list of ten:
- The date line of the title page reads "6 December 2026, corrected 7 December 2026", because the corrected text cites identifiers issued on 7 December.
- The dimension parameter of Section 2 is t_0, as in the companion paper; the rational test vector of (RS) and of the pairing in Section 6 is ℓ; the element that clears a denominator in Section 4 is ϖ; the slopes in the last paragraph of Section 6 are z_i1, z_i2.
- In Section 6 the rational basis (λ_a) is scaled by a common denominator, so that the entries of a row are integer combinations of it. The manuscript carried the denominator separately. The argument is unchanged.

## 4. What was checked, and how

**Sources.** [1], [2] and [3] were read from stored copies of their PDF files through a fetch tool that returns paraphrases with the notation and formula numbers of the source. No verbatim comparison was possible.
- [2]: Definitions 4.1 and 4.2, Lemmas 4.3 and 4.4, Proposition 4.8 and the seven steps of its proof, formulas (4.3) and (4.4), Section 4.2 and Section 5 (i) to (iv). The frame of step 1 has constant coefficients and commutes for arbitrary complex slopes; steps 2 to 5 and the first half of step 6 use no rationality. Rational slopes first enter in the second half of step 6, through a cleared character, and in the rigidity argument of step 7. With k+1 torus variables and m additive ones, the comparison factor is (d(m+k+2)/σ)^d and step 5 gives ω/v ≤ (k+1)(m+k+2)/σ; the second bound of (G3) is larger for every number of deletions.
- [3]: Lemma 5.4 (the inequality between the products of coordinate weights and frame costs over normal bases, with the constant 2 k! ε^(−k), for a commuting analytic frame, without restriction on the number of variables); Theorem 4.2; Theorem 13.7, which with D = 5 and r = 1/5 gives the real statement of Section 8.
- [1]: Theorem 2, Corollary 4, the map (3), condition (10), and Lemma 3 (one torus variable, attributed there to an OpenAI manuscript).
- For the corrected citations: Theorem 2.2 of Fuchs and Pham (2015), read in the arXiv version; Theorems 1.1 and 2.1 of their 2016 paper; the definition of a K-irrationality measure and Theorems 2.2 and 2.3 of Amoroso and Viola; the bibliographic data and abstract of Baker's Part III.

**By hand.** The identities (H1) and (H6): at every archimedean place the determinant of the scaled matrix differs from the original by exactly the product of the M_iv^(e_i), whatever the sign of log M_iv, and the sum over the infinite places is at most MH(1−γ̄)(1 + O(1/w_min)). The truncation orders and the integrality of Z in (H3). The coefficient identity (H4), for any complex branch. The feasibility of (H5), which holds exactly when ν > n+1, and the contradiction with the product formula. The factorization and the count 2(m+1)(AC)^m of Section 3; at one place an approximation rate and a denominator rate exclude each other. The Minkowski constructions, the covering-radius argument and the classification of Section 4. The minimal subspace, the rational hull, (RS) and the selection of Section 5.1. In Section 6: the frame and its dual coframe, the passage to (G4), the residue argument with a Q-basis, the descent of the polynomial identities from the persistent prime to the evaluation kernel, the confinement to one centre, the deletion step and the final contact bound. The lower bounds, the linear forms L_v and the use of the subspace theorem in Section 7.

**By computation** (programs and logs in `audit/`, written separately from the author's script):
- `witnesses.py`: the 2-adic valuations 17 and 12 and the heights 980 and 492980 at the inert place of Q(√5); the two Gaussian witnesses, with rational enclosures; the norm 47932956009824256 and the nonprincipal coordinate ideal over Q(√−5). All agree with the paper.
- `weighted_slopes.py`: the unweighted 30 by 126 matrix has rank 30 for every slope packet tried, including repeated rational slopes; a weighted 56 by 175 matrix loses rank for the repeated slopes 1 (by 7) and 0 (by 11) and has full rank for every packet satisfying (G1). See item 4 of section 3 and section 7.

The companion script was read and run; its output agrees with every value printed in the paper.

**Prior work.** Web searches on 6 and 7 December 2026, aimed at arXiv, aiXiv and Hexagon listings, found no earlier preprint with the exponents 2 and n+1 in the relative height for logarithms over a number field, adelic or p-adic. Hexagon could not be searched directly.

## 5. The three points put to the audit

1. *The signed archimedean charges in (H1) and (H6) on one fixed column minor, with a nonprincipal coordinate ideal, and the denominator extraction at a place over the same prime as an approximation place.* Confirmed by hand. The scaling identity is exact at each infinite place and no single log M_iv needs a bound; only their weighted sum is used, and (H1) evaluates it. The example (1 + √−5 : 2) is checked in `witnesses.py`. In Section 3 the rates are attached to places, not to primes, and (H6) is charged once.
2. *The comparison of normal bases at the persistent prime, and the descent of identities of functions through the two primes after taking residues.* Confirmed from the statements of [2] (item 3 of section 3 writes out the two steps that the manuscript left implicit). The residue computation is correct in characteristic zero with a coefficient field containing the constants; the resulting identities are polynomial after clearing Laurent monomials, and the persistent prime lies in the evaluation kernel, so they hold on the curve.
3. *That each deletion preserves excess in the same function field, that the volume margin for a single centre is available before the weights are chosen, and that any s selected rows suffice.* Confirmed by hand. Projection does not raise the pole degree and can only raise the contact; the margins of (G3) for 1 ≤ r < s are conditions on the fixed data, and separation of the weights is inherited (item 3 of section 3); after s rows, (G1) forces every order of every torus coordinate to vanish.

## 6. Not checked, or not confirmed

- The proofs inside [1], [2] and [3]. Only their statements, and the paper's use of them, were checked, and the statements were read through paraphrases.
- Any Lean build.
- The version history of [1]. The copy read carries the date 7 October 2026 and the numbering used by the paper; its arXiv version number was not confirmed.
- The date of [3]. Its title page is dated 16 October 2026 and notes an update of 20 October 2026; the arXiv record gives 21 October 2026 for version 1. The reference list keeps 20 October, as in the companion papers.
- The journal version of Fuchs and Pham (2015); the theorem number is that of the arXiv version. Baker's Part III itself; its data come from the publisher's page and a bibliography.
- Reference [16] (the formulation of the subspace theorem used in Section 7) was not opened. The statement used is the standard one over number fields.
- Completeness of the search for prior work. Listings of the last days before release may contain work the searches did not find.
- Effective constants: none are claimed.

## 7. Remarks from the audit that are not in the paper

- The weighted test of `audit/weighted_slopes.py` uses one centre and small weights (ratio 2 between the torus source and jet weights). It is not in the regime of (G3). It shows that the slopes matter once the jet weights differ, in the direction the lemma predicts, and nothing more.
- The small examples in the companion script and in `audit/` are finite. They cannot test the order of limits in the proofs, which is where an error in an argument of this kind would most likely sit.
- The three parameter examples of the companion script show that the parameter inequalities can be met. The proof chooses its weights from a hypothetical sequence of violations, not from these examples.
- Later effective work in the line of Amoroso and Viola, not cited in the paper, includes Marcovecchio and Viola (J. Aust. Math. Soc. 92, 2012) and Hirata-Kohno, Muroi and Washio (arXiv:2406.10820).

## 8. Files

| File | Role |
|---|---|
| `paper.pdf`, `tex/paper.tex` | The corrected paper and its source. |
| `verify_algebraic_coefficients.py` | The author's companion script, as received. |
| `audit/*.py`, `audit/logs/*.log` | The auditor's programs and their output, and the output of the companion script. |
| `SHA256SUMS` | SHA-256 of every file. |
