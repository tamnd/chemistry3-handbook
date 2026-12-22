# How a statement ties to Lean

This page tells a writer what Lean means for the Markdown of Chemistry 3.0. The Lean source is in [tamnd/chemistry3-lean](https://github.com/tamnd/chemistry3-lean), on Mathlib and Physlib. The reasons are in [plan/43-lean.md](plan/43-lean.md).

**Today:** chemistry3-lean has the pins, the attribute `book`, the programs that write `book.json` and check the axioms, and their tests. It has no statement of chemistry yet. The first Lean boxes come with v0.3.0. The statements on this page are therefore the plan, not a list of what is proved.

## 1. What Lean checks and what it does not

Lean checks mathematics. It never checks that a model describes nature: experiments and data do that (D13). The book never says that Lean checked chemistry. It says which mathematical step Lean checked.

| Lean checks | Example |
| --- | --- |
| A solution of an equation | $[\mathrm{A}] = [\mathrm{A}]_0 e^{-kt}$ solves the first-order rate law, and no other function does |
| A step of a derivation | From the Gibbs energy of mixing to the osmotic pressure of a dilute solution |
| A property of a model | The half-life of a first-order reaction does not depend on the start |
| Counting and algebra | The balanced equations of a reaction are the kernel of its composition matrix |
| A bound on an error | The steady-state approximation differs from the exact solution by less than a stated amount, under stated conditions |
| Units | The dimensions of the main formulas; the units check of `chb` reads each equation |

Lean does not check:

1. that a mechanism is right, that a molecule exists or that a reaction runs. Spectra, rates and crystals show that;
2. an approximation, unless the text writes it as an inequality with a bound. "Use this when the acid is weak" becomes a statement with a number;
3. the numbers of simulations and of quantum chemistry codes. Tests against exact and published values do that;
4. names, formulas and structures. The planned checks of `chb` compare them with the records of the substances.

## 2. The two ends of a tie

The tie is the label of the block. In the handbook the writer gives the block its label and nothing more:

```markdown
::: derivation der:fas-first-order (How a first-order reaction runs down)
...
:::
```

In chemistry3-lean the declaration carries the same label:

```lean
@[book "der:fas-first-order"]
theorem firstOrder_unique ... := ...
```

The Markdown never names the Lean declaration. A rename in Lean changes nothing in the text. A label never changes after a release. The first three letters of the slug belong to the chapter, as `fas` for "How Fast?", so that two writers never make the same label ([content-format.md](content-format.md), section 5).

A block kind with a tie is one of these: law, model, definition, derivation, theorem, proposition, lemma, corollary, algorithm and exercise.

## 3. The libraries

- **Mathlib** gives analysis, linear algebra, group representations, combinatorics and probability. chemistry3-lean pins the Mathlib that physics3-lean pins, so that a name means the same in the sister projects.
- **Physlib** is the community library of physics in Lean 4, at github.com/leanprover-community/physlib, pinned at one commit. It gives units, statistical mechanics and quantum mechanics. A statement that Physlib has is cited, not proved again. Its thermodynamics is still a start, with no laws and no potentials. It has no amount of substance ready to use, so the mole is the first thing that `Core` has to add.
- **Nothing else.** A lemma of another library is copied only where its licence allows it, with credit. A person reads a statement before the project trusts it: a theorem that only gives a name to a number proves nothing about chemistry.
- **Upstream.** A statement that fits Mathlib or Physlib is offered there, with the approval of the author for each one.

"Proved in Lean" is said only after our own build on a server and a look at the axioms. Lean runs on server3 or server4 and never on a laptop.

## 4. Which statements to choose

The research for the plan gives 55 candidate statements by volume: 32 easy, 21 medium and 2 hard. The easy ones come first. The list is in the research file of the plan, `01-research-2026.md`; the first ones are in [plan/43-lean.md](plan/43-lean.md). A few of them:

| Volume | Statement | Difficulty |
| --- | --- | --- |
| P2 | The first-order rate law has the one solution $[\mathrm{A}]_0 e^{-kt}$, and its half-life is $\ln 2 / k$ | easy |
| P2 | The second-order rate law has the one solution $[\mathrm{A}]_0 / (1 + k[\mathrm{A}]_0 t)$ while it exists | easy |
| P2, first told in S15 | The balanced equations of a reaction are the kernel of the composition matrix | easy |
| P2 | The concentration of $\mathrm{H^+}$ of a weak acid is the one positive root of its cubic equation | medium |
| P3 | For a reaction of ideal gases, the equilibrium moves with pressure in the direction of fewer molecules | medium |
| P4 | A to B to C: the exact solution, the time of the maximum of B, and a bound on the steady-state error | medium |
| P17 | The deficiency zero theorem for reaction networks | hard |

**The assumption gate.** A statement gets a tie only when it passes these four questions. The author answers them in the pull request, and the second reader checks the answers.

1. **Does it say something that a chemist would want to know?** A renamed definition, or an identity that holds by unfolding, is not counted.
2. **Does it list each chemical assumption?** Constant temperature, constant volume, an ideal gas, a well-stirred vessel and a first-order rate law are assumptions. They stand in the statement as hypotheses with names that a chemist can read.
3. **Is the conclusion different from every assumption?** A theorem that assumes the exponential law and concludes the exponential law proves nothing. The conclusion is never one of the assumptions.
4. **Do the words of the box match the statement?** The box says what is assumed, what is concluded and what Lean did not look at.

## 5. Statements without a proof, and none at all

- **At school and undergraduate level,** each tie has a complete proof and only the three standard axioms by release time.
- **At graduate and research level,** a statement can be a `def` of type `Prop` before anyone proves it. Never an `axiom`, never a `sorry`.
- **A block with no Lean form** carries the reason: `{lean="none: Mathlib has no theory of stiff solvers"}`. The reason names what is missing.
- **An empirical law** has no Lean form. Its reason says so, and its evidence is the experiment: `{evidence=lab:fas-vitamin-c lean="none: an empirical law; the evidence is the lab"}`.
- **A problem marked `lean=true`** has its statement in the library `Exercises` with a `sorry` stub, and its solution in `Solutions`.

## 6. Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. The build checks equations and numbers |
| high | At most one box in a chapter, for the curious reader |
| undergraduate | The main derivations of each chapter that has one; the units of the main formulas |
| graduate | The results that the volume states as theorems; the derivations where the libraries have the tools |
| research | What the libraries can state; the rest with a written reason. The formal gaps of the field are open problems |

Many chapters of chemistry have no derivation. A chapter with nothing to prove has no Lean box, and the text makes no excuse for it: the evidence is data. The plan of the volume gives the reason once. Never add a small theorem only to have a box.

## 7. The Lean box

```markdown
::: lean der:fas-first-order
:::
```

The reader sees plain words first:

> **A computer checked this.** If the rate of A is $-k[\mathrm{A}]$ at each time, and $[\mathrm{A}]$ is $[\mathrm{A}]_0$ at the start, then $[\mathrm{A}] = [\mathrm{A}]_0 e^{-kt}$. Lean checked the calculation, and that no other solution exists. Lean did not check that your reaction is first order. Your data say that: look at the straight line in the figure.

The plan puts the Lean statement in a fold below these words, with a link to the source. From the graduate level the statement is in the open.

- **The box is generated from `book.json`.** Nobody copies a Lean statement into the text by hand.
- **The words say what is checked and what is assumed.** The second reader checks them against the Lean statement.
- **A box names its Physlib or Mathlib source** when it uses one.
- **No `sorry` and no new axiom in a released box.**
- **At most one box in each section** at undergraduate level. The other ties show as a small mark and in the appendix "Formal statements".

## 8. book.json and the pin

`lake exe bookexport` in chemistry3-lean writes `book.json`: one entry for each tied declaration, with its label, kind, Lean name, file, lines, statement, axioms and status.

The handbook does not build Lean. `EDITION` pins one commit of chemistry3-lean with its Lean, Mathlib and Physlib versions. `lean/book.json` is the copy of `book.json` at that commit; it joins the handbook with the first ties. Moving the pin is its own pull request: it changes `EDITION`, copies the new `book.json`, and passes `chb check`. A change of the Mathlib or Physlib pin runs the full build first. A box that breaks is fixed in the same pull request, or gets an issue that the release waits for.

## 9. What chb check looks at

| Code | Check |
| --- | --- |
| L001 | Each statement of a kind with a tie expected has a tie in `book.json` or a reason `lean="none: ..."` (a warning when it has neither; a fault for an empty reason, or for a tie and a reason together) |
| L002 | Each tie names a label of a matching kind in its volume (a warning when the label does not exist, a fault for the wrong kind or volume) |
| L003 | At school and undergraduate level, each tie has a complete proof and only the three standard axioms |
| L004 | At graduate and research level, a statement-only tie is a warning |
| L005 | `lean/book.json` comes from the commit that `EDITION` pins |
| L006 | Each Lean box names a tied label; a section with tied statements has a box (a warning) |

`chb` cannot see whether a statement is worth proving. The assumption gate of section 4 is the work of people. The other checks are in [quality.md](quality.md).
