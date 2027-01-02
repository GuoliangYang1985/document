# The Boundary of Theoretical Measurement (Version 2.3)

A book manuscript on **measurement, symmetry, and the structure of physical theories**. The whole book turns on a single axiom: preservation of slowness. The slowness $\chi$ is an undetermined parameter ranging over $\mathbb{R}$; a member of the family is specified by giving the invariant speed $K$, with $\chi=1/K$ for $K\neq0$, and $\chi=0$ obtained as $|K|\to\infty$, where simultaneity is preserved. Preservation of slowness concerns speed: a body moving at the invariant speed $K$ has speed $\lvert K\rvert$, the same in every frame. This gives the family of slowness-preserving groups $\{G_\chi\}$. The Lorentz transformation (finite value $K=c$), the Galilean transformation (the $K\to\infty$ limit), and the Carrollian structure (the $K\to0$ limit) then appear as three cases of one and the same family of structures; $K$ never takes $\infty$ as a value, and $\infty$ only marks a limiting direction. The manuscript asks, case by case, which conclusions depend on $K$ and which do not.

- **Author**: Guoliang Yang (Jinan, Shandong)
- **Version**: 2.3 (revision 2027-01-02)
- **Version history**: see [CHANGELOG.md](CHANGELOG.md)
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

The book's stance: **list the conclusions of each layer separately, each with its own premises, and never present a difference at the pairing layer as a difference at the object layer.** The twin analyses of Chapters 12–15 give the fullest demonstration of this method.

---

## 2. Chapter structure

| Part | Ch. | Title | Role |
|------|-----|-------|------|
| Preface | — | Preface | Problem, method, roadmap |
| **Main line** | 1 | Deriving the Galilean and Lorentz transformations | One four-step elimination of unknowns; the split sits only in the third axiom (is the invariant object time or speed?) |
| | 2 | The slowness-preserving group family | The slowness-preserving condition (group structure + preservation of slowness); the family $\{G_\chi\}$ parametrised by the slowness $\chi$: Lorentz type for $\chi\neq0$, the Galilean group as the member at $\chi=0$, and the Carroll limit outside the family |
| | 3 | The slowness-preserving group bundle | Promoting $\chi$ from a constant to a slowness field $\chi(p)$ ($K(p)=1/\chi(p)$ is the constant-speed field): a group at each point, composition across points fails |
| | 4 | Dynamics of the constant-speed field group | Curvature and the Einstein tensor under the tetrad ansatz $g_{\mu\nu}=K^{2}\eta_{\mu\nu}$ (with term-by-term derivations and the general structure of closed forms); a spherically symmetric example with $G_{00}>0$; the limitation of conformal flatness and a vanishing Weyl tensor |
| | 5 | Wave dynamics on a constant-speed field | The matter-field side under the diagonal ansatz $\mathrm{diag}(K^{2},-\delta_{ij})$: the pointwise Lie algebra in 3+1 dimensions, the variable-coefficient Klein-Gordon equation (characteristic speed $K$ everywhere), a non-relativistic limit that yields the Schrödinger equation exactly when $K$ is constant and $K\to\infty$, while for $K=K_0f(\mathbf{x})$ with fixed $\nabla f\neq0$ the same phase-extraction programme has no limit; the domain of the central extension and the Bargmann representation |
| | 6 | The complete geometry of the constant-speed field | Adding shift $\beta^i$ and spatial metric $h_{ij}$: the full 10 degrees of freedom; the Schwarzschild specialisation |
| | 7 | Algebraic generation of the quantum phase | Lie-algebra contraction, projective representations, mass as a central charge |
| **Calibration cases and side branches** | 8 | Maxwell's equations | The standard case in the $K=c$ branch |
| | 9 | Galilean-covariant field equations | Its counterpart in the $K\to\infty$ branch |
| | 10 | Propagation and two-source fields under the Galilean axiom | Pure mathematical consequences of axioms A1 + A2 |
| | 11 | Symmetric tensor fields on flat spacetime | Equivalence and breakdown of the $(\eta,h)$ and $g$ bookkeepings |
| **Twin experiments and layered registry** | 12 | The symmetric-twins experiment | A mirror-symmetric experiment; symmetry, Galilean and Lorentz inputs side by side; covariance does not entail a reading interpretation |
| | 13 | Changing coordinates to draw the diagram | Spacetime diagrams in both branches, the condition for the coordinate map to be injective, and the calibration-line cut: comparing the readings of the two sides segment by segment |
| | 14 | The asymmetric-twins experiment | Reading difference $2t_1(1-1/\gamma)+(\Delta-\varepsilon)$: the turnaround contributes the constant term, the duration and speed of inertial flight set the change; the $K\to\infty$ branch gives $0$; a third world line in the same scenario |
| | 15 | The geometric layer and the physical layer | The four physical-layer inputs (P1)-(P4) registered item by item; (P3) split into a weak and a strong form (the strong form not adopted); the five-step chain unifying Chapters 12-15 |
| **Framework constructions and postscripts** | 16 | The clock-coupling framework | Rate functions, moduli space, uplift to the operator level; independent of the preceding chapters, contains no measurement results |
| | 17 | Acceleration as an independent source | A two-source field equation: construction, conservation structure, and cost register; vacuum and black-hole solutions unaffected; a static star generally carries an exterior additional field; the additional sector reads as a boundary flux and ledger decompositions never enter metric readings (the equivalence of the two bookkeepings behind dark matter); horizons close the census channel; independent of the preceding chapters |
| **Postscript** | 18 | Sector metrics and response coefficients | A family of metrics on a shared event set; under uniform response the position-function and mass bookkeepings give identical readings (equivalence as a theorem); with differing responses curvature scales by the coefficient (sector Schwarzschild family, horizons as distinct hypersurfaces $r=2Gq_sM$), and boundary-flux mass readings scale likewise; only ratios are determinable, cross-sector drift being the sole readout; independent of the preceding chapters |
| **Appendix** | — | Notation and conventions | Symbol registry (ambiguous symbols distinguished by chapter), curvature convention, house style; the derivation of the curvature closed forms has moved to Chapter 4 |
| | — | Glossary | The single authoritative definition of each conceptual term (with the chapters where it mainly occurs); chapters no longer carry their own term tables |
| | — | Keyword index | Terms, generated by script |
| | — | References | — |
| | — | Supplementary derivations for Chapter 6 | Full step-by-step expansions of the heavier Chapter 6 derivations (A.1 derives the Weyl component $C_{0101}$); the main text keeps only the results and pointers |

The body is divided into four parts, each preceded by a part title page in the PDF; the printed label reads 第一篇 ("Part One"), since Chapter 7 already uses 第N部分 for its own four sections. Chapter dependencies are described in the preface.

---

## 3. Features

1. **Comparable numbers.** The same question ("how much does B's clock advance while A's advances by one second?") is answered three times — using symmetry only, the Lorentz transformation only, and the Galilean transformation only — and the three answers are placed side by side (Chapter 12).
2. **Symbolic computation kept in step with the text.** Every closed-form result (Ricci and Weyl components, central extensions, twin ratios) is produced term by term with sympy in `chapters/images/*.py`; the script output matches the text one-for-one. Changing a formula means changing its script.
3. **Two branches side by side, without adjudication.** Chapter 14 places the asymmetric (Earth-version) twins in both the $K=c$ and the $K\to\infty$ branch, gives the axioms and results of each, and leaves the choice open.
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
