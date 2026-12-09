# The Boundary of Theoretical Measurement (Version 2.0)

A book manuscript on **measurement, symmetry, and the structure of physical theories**. The whole book turns on a single axiom: preservation of slowness. The slowness $\chi$ is an undetermined parameter ranging over $\mathbb{R}$; a group is specified by giving the invariant speed $K$, with $\chi=1/K$ for $K\neq0$, and $\chi=0$ obtained as $|K|\to\infty$, where the group preserves simultaneity. Preservation of slowness concerns speed: a body moving at the invariant speed $K$ has speed $\lvert K\rvert$, the same in every frame. This gives the family of slowness-preserving groups $\{G_\chi\}$. The Lorentz transformation (finite value $K=c$), the Galilean transformation (the $K\to\infty$ limit), and the Carrollian structure (the $K\to0$ limit) then appear as three cases of one and the same family of structures; $K$ never takes $\infty$ as a value, and $\infty$ only marks a limiting direction. The manuscript asks, case by case, which conclusions depend on $K$ and which do not.

- **Author**: Guoliang Yang (Jinan, Shandong)
- **Version**: 2.0 (revision 2026-12-09)
- **Typesetting**: Quarto book + XeLaTeX (`ctexbook`), A4, Chinese text
- **Output**: `_book/理论测量的边界.pdf`
- **Topics**: theoretical-physics, relativity, lorentz-transformation, galilean-relativity, carroll-limit, invariant-speed, spacetime, general-relativity, differential-geometry, twin-paradox, lie-algebra, lie-algebra-contraction, central-extension, maxwell-equations, schwarzschild-metric, quantum-mechanics, quarto-book, xelatex

---

## 1. What the book is about

The book pursues one question throughout: **does a given physical conclusion come from the object under study, or from the coordinates and pairing rules we use to describe it?**

To separate the two, "measurement" is split into layers that can be checked independently:

| Layer | Content | Depends on the frame? |
|-------|---------|----------------------|
| Events and clock readings | the number a given clock shows at a given event | no |
| Pairing (simultaneity) rule | whose event is compared with whose | **yes** |
| Transformation formulas and coordinate quantities | coordinate time, projected time | yes |

The book's stance: **list the conclusions of each layer separately, each with its own premises, and never present a difference at the pairing layer as a difference at the object layer.** The twin analyses of Chapters 13–15 give the fullest demonstration of this method.

---

## 2. Chapter structure

| Part | Ch. | Title | Role |
|------|-----|-------|------|
| Preface | — | Preface | Problem, method, roadmap |
| Guide | — | Reading guide | Structure of the book, two signature demonstrations, chapter summaries, suggested routes |
| **Main line** | 1 | Deriving the Galilean and Lorentz transformations | One four-step elimination of unknowns; the split sits only in the third axiom (is the invariant object time or speed?) |
| | 2 | The slowness-preserving group | Slowness-preserving groups defined through the speed of an increment; the family $\{G_\chi\}$ parametrised by the slowness $\chi$: Lorentz type for $\chi\neq0$, the Galilean group as the member at $\chi=0$, and the Carroll limit outside the family |
| | 3 | The slowness-preserving group bundle | Promoting $\chi$ from a constant to a slowness field $\chi(p)$ ($K(p)=1/\chi(p)$ is the constant-speed field): a group at each point, composition across points fails |
| | 4 | Dynamics of the constant-speed field group | Curvature and the Einstein tensor under the tetrad ansatz $g_{\mu\nu}=K^{2}\eta_{\mu\nu}$ (with term-by-term derivations and the general structure of closed forms); a spherically symmetric example with $G_{00}>0$; the limitation of conformal flatness and a vanishing Weyl tensor |
| | 5 | Wave dynamics on a constant-speed field | The matter-field side under the diagonal ansatz $\mathrm{diag}(K^{2},-\delta_{ij})$: the pointwise Lie algebra in 3+1 dimensions, the variable-coefficient Klein-Gordon equation (characteristic speed $K$ everywhere), a non-relativistic limit that yields the Schrödinger equation exactly when $K$ is constant and $K\to\infty$, while for $K=K_0f(\mathbf{x})$ with fixed $\nabla f\neq0$ the same phase-extraction programme has no limit; the domain of the central extension and the Bargmann representation |
| | 6 | The complete geometry of the constant-speed field | Adding shift $\beta^i$ and spatial metric $h_{ij}$: the full 10 degrees of freedom; the Schwarzschild specialisation |
| | 7 | Algebraic generation of the quantum phase | Lie-algebra contraction, projective representations, mass as a central charge |
| **Calibration cases and side branches** | 8 | Maxwell's equations | The standard case in the $K=c$ branch |
| | 9 | Galilean-covariant field equations | Its counterpart in the $K\to\infty$ branch |
| | 10 | Propagation and two-source fields under the Galilean axiom | Pure mathematical consequences of axioms A1 + A2 |
| | 11 | Symmetric tensor fields on flat spacetime | Equivalence and breakdown of the $(\eta,h)$ and $g$ bookkeepings |
| | 12 | The clock-coupling framework | Rate functions, moduli space, uplift to the operator level |
| **Closing** | 13 | The symmetric-twins experiment and three algorithms | A mirror-symmetric experiment; symmetry, Galilean and Lorentz inputs side by side; covariance does not entail a reading interpretation |
| | 14 | The symmetric twins in non-inertial coordinates | Spacetime diagrams in both branches, the condition for the coordinate map to be injective, and the calibration-line cut: comparing the readings of the two sides segment by segment |
| | 15 | The asymmetric-twins experiment | Reading difference $2t_1(1-1/\gamma)+(\Delta-\varepsilon)$: the turnaround contributes the constant term, the duration and speed of inertial flight set the change; the $K\to\infty$ branch gives $0$; a third world line in the same scenario |
| **Registry** | 16 | The geometric layer and the physical layer | The four physical-layer inputs (P1)-(P4) registered item by item; (P3) split into a weak and a strong form (the strong form not adopted); the five-step chain unifying Chapters 13-16 |
| **Postscript** | 17 | Acceleration as an independent source | A two-source field equation: construction, conservation structure, and cost register; vacuum and black-hole solutions unaffected; a static star generally carries an exterior additional field; the additional sector reads as a boundary flux and ledger decompositions never enter metric readings (the equivalence of the two bookkeepings behind dark matter); horizons close the census channel; independent of the preceding chapters |
| **Postscript** | 18 | Sector metrics and response coefficients | A family of metrics on a shared event set; under uniform response the position-function and mass bookkeepings give identical readings (equivalence as a theorem); with differing responses curvature scales by the coefficient (sector Schwarzschild family, horizons as distinct hypersurfaces $r=2Gq_sM$), and boundary-flux mass readings scale likewise; only ratios are determinable, cross-sector drift being the sole readout; independent of the preceding chapters |
| **Appendix** | — | Notation and conventions | Symbol registry (ambiguous symbols distinguished by chapter), curvature convention, house style; the derivation of the curvature closed forms has moved to Chapter 4 |
| | — | Glossary | The single authoritative definition of each conceptual term (with the chapters where it mainly occurs); chapters no longer carry their own term tables |
| | — | Keyword index | Terms, generated by script |
| | — | References | — |

The division into three parts, and the dependencies among chapters, are described in the in-book reading guide.

---

## 3. Features

1. **Comparable numbers.** The same question ("how much does B's clock advance while A's advances by one second?") is answered three times — using symmetry only, the Lorentz transformation only, and the Galilean transformation only — and the three answers are placed side by side (Chapter 13).
2. **Symbolic computation kept in step with the text.** Every closed-form result (Ricci and Weyl components, central extensions, twin ratios) is produced term by term with sympy in `chapters/images/*.py`; the script output matches the text one-for-one. Changing a formula means changing its script.
3. **Two branches side by side, without adjudication.** Chapter 15 places the asymmetric (Earth-version) twins in both the $K=c$ and the $K\to\infty$ branch, gives the axioms and results of each, and leaves the choice open.
4. **Conclusions stated as checkable criteria.** Every statement in the twins chapters is given as a mathematical criterion — a piecewise cut along calibration lines, the choice of a pairing rule, the condition for the coordinate map to be injective, an explicit formula for the reading difference — with no claim reaching beyond what the derivation yields.

---

## 4. Building

### Requirements

- [Quarto](https://quarto.org) (≥ 1.4)
- A TeX distribution (TinyTeX or TeX Live) providing `xelatex` and the `ctex` bundle
- Python 3.13 (figures and index only) with `sympy`, `matplotlib`, `numpy`, `pypdf`

### Commands

```bash
# Build the PDF (output to _book/)
quarto render --to pdf

# Build the HTML version
quarto render --to html
```

### Figures and index

Figure scripts live in `chapters/images/`; each script writes a PNG of the same name:

```bash
cd chapters/images
python twins-calibration-cut-ends.py    # writes twins-calibration-cut-ends.png
```

Every script begins with a sympy verification block and prints the key identities to stdout.

The keyword index is extracted from the end-of-book Glossary:

```bash
quarto render --to pdf          # render first
python tools/build_index.py     # refresh entries in chapters/term-index.qmd
quarto render --to pdf          # render again to include the index
```

### Layout

```
_quarto.yml              book configuration (chapter order, theorem labels, formats)
preamble.tex             LaTeX preamble (book name, layout, headers)
before-body.tex          custom title page (with version number)
chapters/*.qmd           the chapters
chapters/images/*.py     figure and symbolic-computation scripts (each with verification)
chapters/references.bib  bibliography
tools/build_index.py     keyword-index generator (run after render)
tools/dynref_chapters.py one-shot script: hard-coded chapter numbers → dynamic cross-references
tools/neutralize_terms.py  one-shot script: neutral-wording replacements
_deliver/                standalone single-chapter versions
```

---

## 5. House style

- Theorem-like environments are numbered per chapter: axiom, definition, proposition, theorem, lemma, corollary.
- Equations are numbered per chapter; all cross-references are dynamic (`@sec-*`, `@eq-*`, …), never hand-written numbers.
- No end-of-proof symbol is used.
- Symbol clashes and multiple meanings are registered in the "Notation and conventions" chapter (in particular the roles of $K$, $h$, $c$, and $a$).

---

## 6. Version history

Chapter numbers in the version history are those of the release in question; from 1.6 onwards the former Chapters 5-17 became Chapters 6-18, and the current numbering is given in "Chapter structure" above.

| Version | Notes |
|---------|-------|
| 1.0 | First release: 14 chapters plus the notation appendix; conclusions in the twins chapters stated as mathematical criteria; quotation marks unified; version number on the title page |
| 1.0 revision (2026-10-28) | Structure: the former Chapter 1 (a formula-free opening) is retired, its content merged into the symmetric-twins chapter; a new Chapter 14 (the asymmetric-twins experiment) consolidates the former §13.13 and §14.9; chapter numbers renumbered throughout. Typesetting: 97 hard-coded chapter numbers converted to dynamic cross-references; the ambiguous symbol $a$ properly registered |
| 1.0 typesetting revision (2026-11-03) | Table column widths now allocated by `tools/table-widths.lua` according to content width (previously equal division by pandoc; all 97 tables re-laid-out); fixed a one-page offset in the list-of-figures / list-of-tables TOCs and PDF bookmarks; added `\headheight` (eliminating 259 fancyhdr warnings); removed half-width colons from captions; leader dots added to chapter-level TOC entries; `\clubpenalty`/`\widowpenalty` added to suppress club and widow lines; tightened vertical spacing around equations; `\CTEXsetup` replaced by `\ctexset`. |
| 1.0 content revision (2026-11-05) | New Chapter 15 "The geometric layer and the physical layer" as the unifying capstone: the four physical-layer inputs (P1)-(P4) registered, (P3) split into a weak and a strong form (worldline length decoupled from clock readings; the strong form is not adopted anywhere in the book), and a five-step chain unifying Chapters 12-15; the twins chapters' rate conclusions rewritten as ratios of worldline-length increments. Content additions: a Newton-Cartan section in Chapter 2 (the geometry of the $K\to\infty$ limit); a "units, dimensions, and gauge identity" section in Chapter 3; the $G_{00}$ reading in Chapter 4 qualified by the matter-side assumption; Chapter 6 conclusions qualified ("the core skeleton of quantum mechanics" restated as "the algebraic structure of non-relativistic quantum mechanics"). Terminology unified: axiom/postulate/assumption all rendered as "axioms" (including unifying the axiom blocks of Chapter 1 and moving the formal conditions into the remarks after them); neutralised wording throughout. Typesetting details: Table 11.3 reduced to four columns; index entry leading; DOI line-breaking in the bibliography fixed; whitespace trimmed around Figure 12.3. |
| 1.1 (2026-11-09) | New Chapter 16 "Acceleration as an independent source": the construction, conservation structure, and cost register of the two-source field equation $G_{\mu\nu}=\kappa_0(T_{\mu\nu}+A_{\mu\nu})$, with a section on vacuum solutions and black holes (Schwarzschild and Kerr are exact solutions; the exterior of a static black hole carries no additional field, while that of a static star generally does). Chapter 11 gains §11.9 on the measurable form of the criterion and the pairing and alignment of readings; Chapter 12 gains Proposition 12.2 (increments of readings and of coordinate time do not coincide); event-coordinate tuples unified as $(t,x)$ throughout. House style upgraded: colons, commas, and parenthetical glosses removed from section headings (pure enumerations with the enumeration comma retained); colloquial wording cleaned up; title page and reading guide updated accordingly. |
| 1.2 (2026-11-11) | Chapter 16 gains §16.6 "Boundary readings and two bookkeepings": the additional sector reads as a boundary flux (Eq. 16.14; the exterior coefficient C₂ of a static star is fixed by an interior integral); Proposition 16.6 (ledger decompositions never enter metric readings); the equivalence of the two bookkeepings behind dark matter (add a column, or do not); horizons close the census channel, and all readings of a static black hole live on the boundary. New Chapter 17 "Sector metrics and response coefficients": a reading-side construction — a family of metrics $g^{(s)}=(1+2q_s\Phi)\mathrm{d}t^2-\delta_{ij}\mathrm{d}x^i\mathrm{d}x^j$ on a shared event set. Under uniform response the family reduces to a single member and the position-function and mass bookkeepings are related by a bijection, with all four reading channels (world lines, tidal, frequency, boundary flux) giving identical values — equivalence as a theorem; with differing response coefficients, sector curvature scales by $q_s$ (the exact sector Schwarzschild family has horizons as distinct hypersurfaces $r=2Gq_sM$ of the shared chart) and boundary-flux mass readings scale likewise; absolute responses are not fixed by any reading (rescaling equivalence), the cross-sector drift field being the sole readout of classification. No measurements involved.
| 1.3 (2026-11-15) | Style: the per-chapter term tables (7 chapters, 55 entries) are consolidated into a new end-of-book appendix "Glossary" (a single authoritative definition per term, duplicated entries unified; the keyword-index script now sources its entries there); headings lose their full-width spaces and structured labels now use a single colon ("label: description"). Fixes: 20 PDF bookmarks leaking raw TeX commands; text-mode ⟹/✓/→ glyphs missing from the body font and rendering as blanks (43 places, moved into math mode); circled digits ①②③ missing glyphs (replaced by named references); an unclosed definition environment in the "constant-speed group bundle" chapter (Div unclosed warning); 14 cross-references in the new Glossary. Content: wording polish in the "constant-speed group bundle" chapter (motivation for the connection computation, "a nonvanishing connection is necessary but not sufficient for nonzero curvature", central-extension bracket sign unified book-wide); the Hertz comparison paragraph now states the fully-dragged-ether interpretation explicitly while noting that this construction never needs an ether; sympy outputs removed from the prose of the "quantum phase" chapter. Tooling: new check_div.py (fence pairing) and check_xref.py (three classes of cross-reference problems). |
| 1.3 content revision (2026-11-18) | Chapter 4 derivations completed, following the item-by-item style of Chapter 3: the Ricci tensor computed term by term from the Christoffel symbols (trace of the connection, a nine-product classification table, a four-part derivation chain); the Ricci-scalar contraction made step-by-step; the substitution into the $u=\ln K$ form of the Einstein tensor written out; the Lie-algebra brackets $[B_i,H]=P_i$ derived as vector fields; and the nonrelativistic-limit $\nabla K\neq0$ expansion rewritten from "only the final result" into a step-by-step substitution (time part / space part / first-order terms / mass part, with the phase-derivative identities and the mass-term cancellation made explicit). |
| 1.4 (2026-11-20) | The "derivation of curvature closed forms" section in the "Notation and Conventions" appendix, verified term by term, moves into the main text: the full conformal-metric derivation had already landed in Chapter 4 with the 1.3 content revision, and this version rewrites the section's unique general argument as the new Chapter 4 section "the structure of the closed-form derivations" (the algebraic structure of the definition chain — the connection as a rational function of $g$ and $\partial g$, curvature closed forms as finite identity deformations with no truncation and no remainder; the scope for the shear-and-drag metric families; the constant-$K$ flat limit). The appendix keeps only the curvature conventions with a pointer. Three stale pointers from Chapters 4 and 5 to the appendix fixed. Title page and version number updated to 1.4. |
| 1.4 content revision (2026-12-02) | Fixed a metric-convention slip in Chapter 4 §10.2 (variable-coefficient wave equation): the derivation step of the local equation had used the tetrad-convention operator $\Box_g=K^{-2}(\partial_t^2-\nabla^2)$, which is incompatible with the equation it claims to derive (the $\nabla^2$ term carries $K^2$); the correct operator is the diagonal-convention $\Box_g=K^{-2}\partial_t^2-\nabla^2$ (Chapter 6's invariant operator $\Box_K$). The variable-coefficient equation (Eq. isd-kg) is rederived on the diagonal convention ($\sqrt{-g}=K$, not $K^4$): $\partial_t^2\psi-K^2\nabla^2\psi-K^{-1}(\partial_tK)\partial_t\psi-K(\partial_iK)\partial_i\psi+\frac{m^2K^4}{\hbar^2}\psi=0$, with characteristic speed $K$ everywhere. The $\nabla K\neq0$ nonrelativistic-limit analysis is redone from the new starting point (divergent terms now three $\propto K_0^2$ and a final $\propto K_0^4$; the conclusion unchanged and stronger); the residual term quoted in Chapter 5 updated accordingly. The curvature sections of Chapter 4 and Chapter 6's original equations are unaffected. |
| 1.5 (2026-12-02) | Completed the domain-specific unification of metric conventions and checked its consequences: Chapter 4 retains the tetrad convention for curvature and the Einstein tensor, while wave dynamics explicitly uses the diagonal convention $\mathrm{diag}(K^2,-\delta_{ij})$, with no mixing of the two. Corrected the scope of three inferences: the local Lie algebra is defined at every point, while the adopted non-relativistic limit procedure is restricted by $\nabla K\neq0$; the Bargmann representation requires $K\to\infty$ and spatial uniformity, not the absence of a pointwise group; and the reading guide no longer infers failure of unitarity or probability conservation merely from formal residual terms, retaining only the verifiable divergence conclusion. The Chapter 5 condition table, bilingual READMEs, title page, and version number are synchronized. Chapter 6 keeps its separate $K_0^2$ scaling for $K=K_0+k(\mathbf{x})$ with fixed gradient; it is not conflated with Chapter 4's three $K_0^2$ terms and final $K_0^4$ term for $K=K_0f(\mathbf{x})$ |
| 1.6 (2026-12-04) | Structural revision: the former Chapter 4 section on wave dynamics is split off as a standalone Chapter 5, *Wave dynamics on a constant-speed field*. That section used the diagonal ansatz $\mathrm{diag}(K^2,-\delta_{ij})$ while the rest of Chapter 4 used the tetrad ansatz $g_{\mu\nu}=K^2\eta_{\mu\nu}$, so the chapter switched metric conventions mid-way; v1.5 only added a note and left the jump in place. Chapter 4 is now purely tetrad geometry (curvature, the Einstein tensor, conformal flatness and the vanishing Weyl tensor), and the new Chapter 5 is purely diagonal wave dynamics (the pointwise Lie algebra in 3+1 dimensions, the variable-coefficient Klein-Gordon equation, the non-relativistic limit and the central extension). The new chapter follows Chapter 4 directly, so the reading order and every forward reference are unchanged; the former Chapter 5 (now Chapter 6) wording "the preceding chapter proved" is replaced by an explicit cross-reference to the new chapter; former Chapters 5-17 become Chapters 6-18, with the reading guide, bilingual READMEs, glossary, keyword index, title page and version number synchronized. No mathematical content changed: the variable-coefficient equation, the divergence orders and the scope of the conclusions are those verified in 1.5. |
| 1.6 content review (2026-12-04) | Full review after the split: corrected a wrong chapter deixis in Chapter 4 ('the preceding chapter proved the Weyl tensor non-zero' now names the chapter explicitly), removed an over-general claim about the division between the two conventions from the Chapter 5 opening and unified the d'Alembertian notation; Chapter 6's restated residual term now points explicitly to @eq-isd-nr-field and @tbl-isd-nr-limit; the reading guide's Chapter 7 summary drops the 'destroys unitarity' assertion that conflicted with the 1.5 revision and now distinguishes the two limit programmes and their divergence orders; repeated in-chapter formulas in Chapters 4, 13 and 10 are replaced by labels and cross-references (@eq-tc-line-element, @eq-quadratic, @eq-isd-box-diag), and distant restatements in the Chapter 4 and 5 closings use explicit labels; four leftover 'degenerate' wordings neutralised; the notation appendix now says eighteen chapters; a duplicate 'central charge' index entry removed; the 1.6 entries and the chapter-number convention note in both READMEs corrected. No mathematical content or chapter structure changed. |
| 1.6 read-through revision (2026-12-04, Chapters 1–8) | Corrections from a chapter-by-chapter read of Chapters 1–8 with every formula checked; Chapters 9–18 were not touched in this round. Mathematics: in Chapter 6 the Weyl tensor definition gets its $\tfrac12$ factor back, a spurious term in $R_{00}$ and the missing $s^{2}$ factor in $R_{03}$ and $G_{03}$ are fixed, and the 12 Weyl components of the general family with frame dragging are recomputed from the corrected definition (checked with sympy), with the long formulas re-wrapped to the text width; in Chapter 7 the residual term A is not anti-Hermitian (its formal adjoint is $A+2B$, and A and B together are Hermitian), so the third-layer conclusion now reads that the limiting operator does not exist, and the horizon paragraph states that the limiting procedure does not apply where $K\to0$. Concepts and wording: in Chapter 2 the $K\to\infty$ versus $K\to0$ contrast is restated as whether a reparametrization is needed (both are Inönü–Wigner contractions), the invariance of $\lvert\Delta x\rvert$ is restricted to simultaneous events, and the composition law is kept in one place; Chapter 5 no longer re-copies the piecewise formula; in Chapter 7 two wrong cross-references (to (M1)–(M4) and to the constant-speed group chapter) are fixed, and notation, deixis and colloquial wording are corrected; the guide's 'three remarks' are four. Cover version unchanged. |
| 1.7 (2026-12-06) | Terminology: English nouns with standard Chinese translations are given their Chinese names throughout the text (Ricci, Weyl, Einstein, Christoffel, Killing, Levi-Civita, Minkowski, Schwarzschild, Poincaré, Galilei, Carroll, Bargmann, Inönü–Wigner contraction, Newton–Cartan, de Sitter, tetrad, boost, lapse, shift, POVM, etc.; 19 chapter files); abbreviations without a standard full form (ADM), equation labels, cross-reference keys, citation keys and figure paths are untouched; two missed translations fixed (the tetrad convention in a Chapter 4 heading and definition title; the Cauchy–Schwarz inequality in Chapter 7). Cross-references: ten distant restatements of numbered equations replaced by displayed cross-references (@eq-w-transform, @eq-def-g, @eq-transverse, @eq-source-conservation; Chapters 9, 10 and 11); within a chapter a repeated equation is kept once and replaced by a cross-reference elsewhere (the opening preview of the gauge transformation in Chapter 11 merged into @eq-linear-gauge), boxed conclusions excepted; the Christoffel-symbol definition in Chapter 3 gets the label @eq-ifg-christoffel-def. Chapter 3 revised on its own: §3.7 retitled "the interface where the metric is not invertible", with the interface set-up stated once at the head of the section; the metric itself has no limit at the interface — what has a limit is the inverse metric $\mathrm{diag}(0,-\delta^{ij})$, and "the rank drops from $n+1$ to 1" refers to the limit $\mathrm{d}t^{2}$ of the metric rescaled by $K^{-2}$. Imprecise statements corrected: "three properties" are two; smoothness added to the definition of $K$ and $K\to0$ marked as a limiting case; the metric quadratic form acts on coordinate differentials, not on position vectors; the relation between connection components and $\partial_\mu K/K$ stated component by component; the missing terms in the combined $R_{00}$ restored; the sign convention for the Riemann tensor given explicitly; the curvature criterion changed from "$K$ nonlinear in space" to a test on $\Delta K$ ($K$ with an $xy$ term is nonlinear yet $R=0$); the energy density expressed through $T_{\mu\nu}u^{\mu}u^{\nu}$, the conclusion restricted to frames along $t$; the $n=1$ vacuum case added; a remark that for $K$ depending on $t$ alone the metric is flat. Redundancy between subsections removed (the component list repeated after the generators, the tutorial passage on dummy indices, the $x,y,z$ expansion in the conventions block, the sentence restating the matrices), and a row "the metric is not invertible at the endpoint interface" added to the summary table. Tooling and house rules: the supplementary term list in `tools/build_index.py` is now Chinese with a mapping to the former English names, and the keyword index regenerated; three rules conflicting with classical theoretical physics removed from the book's style guide (the ban on "proper time", "time dilation factor", "observer" and "postulate", together with the corresponding check); page counts and page numbers removed from both READMEs, chapter table and terminology synchronised; the version number on the title page, in the preface and in the configuration synchronised to 1.7. No mathematical content or chapter structure outside Chapter 3 changed. |
| 1.8 (2026-12-07) | Limit-based reconstruction: the parameter space of $K$ is fixed as $(0,\infty)$, with $\infty$ marking a limiting direction rather than a value; the notation for the Galilean case is unified as $K\to\infty$, and all "endpoint value" wording is removed. The Galilean transformation is presented as the $K\to\infty$ limit of the finite-$K$ family, and the Carrollian structure as the $K\to0$ limit (requiring rescaling); the notation conventions, glossary, reading guide, invariant-speed group chapter, twins chapters and both READMEs are updated in step. Limit values of specific quantities are written as $\lim_{K\to\infty}X=L$ and $\lim_{K\to0}X=L$ in the standard mathematical form, while branch labels retain $K\to\infty$; asymptotic display formulae and derivation arrows are kept where appropriate. Not rendered in this revision; the intermediate file 理论测量的边界.tex lies outside the book and was left untouched. |
| 1.9 (2026-12-08) | Slowness-based reconstruction: the undetermined parameter at the definitional level is the slowness $\chi\in\mathbb{R}$, with $K=1/\chi$ called the invariant speed; axiom (A4) becomes preservation of slowness. Groups are written $G_\chi$ and group bundles $G_{\chi(p)}$; $\chi=0$ is a member of the family (the Galilean group, obtained as the $|K|\to\infty$ limit), while $\chi\to\infty$ ($K\to0$) is the external Carroll limit. Physical applications take $\chi\in(0,\infty)$ without narrowing the definition. Formulas and field equations are still written in $K$; preface, reading guide, notation, glossary and both READMEs are synchronised. |
| 2.0 (2026-12-09) | The slowness-preserving group is defined through the speed of an increment: the condition is written $(\mathrm{d}t)^{2}=\chi^{2}\lVert\mathrm{d}\mathbf{x}\rVert^{2}\ \Longrightarrow\ (\mathrm{d}t')^{2}=\chi^{2}\lVert\mathrm{d}\mathbf{x}'\rVert^{2}$, where $\lVert\mathbf{h}\rVert$ is the Euclidean length of the spatial part of the increment, so that a body moving at the invariant speed $K$ has speed magnitude $\lvert K\rvert$. The "$\chi$-preserving group" is removed; the slowness-preserving group and group bundle are defined directly, with the notation shortened to $(G,\chi)$ and $(M,\chi)$. Chapter 2 closes the gap between the definition and the derivation: the derivation is stated to cover motion along $x$ only, (A4) and the definition share the squared form (both directions), the invariant is given in $n$ dimensions as $K^{2}t^{2}-\lVert\mathbf{x}\rVert^{2}$, and the dilations excluded from the derived group are noted; the proposition moves after the axioms. The invariant statement in the constant-$K$ section of Chapter 6 is aligned. "Speed" is added to the Glossary. Preface, main-line figure, notation and both READMEs are synchronised. |

---
