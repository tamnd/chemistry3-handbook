# Lean in a chemistry handbook

This file gives the place of Lean in Chemistry 3.0: what it checks, what it does not, the libraries, the layout, and the targets. The rule of D13 holds everywhere: the book never says that Lean checked chemistry. Lean checks mathematics: that a solution solves its equation, that a formula follows from its assumptions, that a table is orthogonal. Whether the assumptions fit a flask is a question for the flask.

## Why a chemistry book has Lean at all

Three reasons, and the front matter of each volume says them to the reader in plain words.

1. **Derivations in chemistry books often hide their assumptions.** The Langmuir equation, the Michaelis-Menten equation and the Nernst equation are each a short chain of steps from a list of assumptions. Written in Lean, no assumption can hide. A published example: when Bobbin and co-workers wrote the Langmuir and BET theories in Lean, the prover asked for mathematical conditions that the original derivations never stated (*Digital Discovery*, 2024).
2. **Some parts of chemistry are mathematics.** Balancing equations is linear algebra over the integers. Symmetry is group theory. Reaction networks are a theory with theorems. Counting isomers is combinatorics.
3. **The books are written with the help of machines.** A checked statement is one thing that a reader does not need to take on trust.

## What Lean checks

| Kind | Example | Where it shows |
| --- | --- | --- |
| A solution of an equation | [A] = [A]₀ e^(−kt) solves the first-order rate law, and no other function does | A Lean box after the derivation |
| A step of a derivation | From the Gibbs energy of mixing to the osmotic pressure of a dilute solution | A Lean box |
| A property of a model | Le Chatelier's rule for an ideal gas reaction as a theorem with its conditions; the half-life of a first-order reaction does not depend on the start | A Lean box |
| Counting and algebra | The conservation laws of a network are a kernel; the character table of C₃ᵥ is orthogonal; benzene has exactly three isomers with two substituents of one kind | A Lean box or a problem |
| A bound on an error | The steady-state approximation differs from the exact solution by less than a stated amount, under stated conditions | A Lean box, where Mathlib has the tools |
| Units | The dimensions of the main formulas | The units check of `chb` for each equation; Lean for the main ones |

## What Lean does not check

1. That a mechanism is right, that a molecule exists, or that a reaction runs. Spectra, rates and crystals show that.
2. Approximations, unless they are written as inequalities with bounds. "Use the approximation when the acid is weak" becomes a statement with a number.
3. Numerical results of simulations and quantum chemistry codes. Tests against exact and published values do that.
4. The names, the formulas and the structures. Programs of `chb` compare them with the records.

## A box, as the reader sees it

> **A computer checked this.** If the rate of A is −k[A] at each time, and [A] is [A]₀ at the start, then [A] = [A]₀ e^(−kt). Lean checked the calculation, and that no other solution exists. Lean did not check that your reaction is first order. Your data say that: look at the straight line in the figure.

The Lean statement follows in a fold, with a link to the source. From the graduate level the statement is in the open.

The text does not wait for Lean. A section gives each step of a derivation with its reason, so it stands without the box. The box comes later in a pull request of its own.

## The libraries

**Mathlib** gives analysis, linear algebra, group representations, combinatorics and probability. chemistry3-lean pins the version that physics3-lean pins, so that a name means the same in the three projects, and the projects change it together. **Physlib** gives units, statistical mechanics and quantum mechanics. It is a Lake package at a fixed commit. A statement that Physlib has is cited, not proved again. Its thermodynamics is still a start, with no laws and no potentials, and it has no amount of substance ready to use, so the mole is the first thing that `Core` adds.

chemistry3-lean depends on these two and on nothing else. A lemma from another library is copied with credit where the licence allows it. "Proved in Lean" is said after a build of every file on a clean machine (the CI of GitHub or a server) at the commit of the release, with the look at the axioms.

**Chemistry in Lean before this project.** 01-research-2026.md gives the state with sources: adsorption and gas laws (Bobbin and co-workers, 2024), LeanLJ for the Lennard-Jones potential (2025), LeanBET for the analysis of adsorption data (2026), the Ripple framework for reaction networks (2026) and the FormalChem repository. chemistry3-lean does not copy from a repository without a licence that allows it, it cites what it uses, and it reads a statement before it trusts a count of theorems: a theorem that only gives a name to a number proves nothing about chemistry.

## The layout of chemistry3-lean

```
chemistry3-lean/
  lakefile.toml        # Mathlib and Physlib at fixed tags
  lake-manifest.json   # the exact commits
  lean-toolchain
  volumes.json         # the prerequisites of each volume, from the roadmap
  Chemistry3/
    Core/              # the attribute book, and what two or more volumes need
      Species.lean     # species, complexes, stoichiometric matrices over the integers
      Rate.lean        # rate laws as differential equations
      Thermo.lean      # state functions, on Physlib
      Symmetry.lean    # point groups as matrix groups, characters
    P2/                # one folder for each volume, namespace Chemistry3.P2
      Ch06HowFast.lean # one file for each chapter with Lean boxes
    Exercises/         # problems in Lean, with stubs
    Solutions/         # a complete proof for each
  scripts/             # bookexport (writes book.json), checkaxioms, checkimports, ci.sh
```

Each tied declaration has the attribute `@[book "label"]`. `lake exe bookexport` writes `book.json` with the label, the name, the kind and the axioms. The handbook keeps a copy at the commit that `EDITION` pins, and `chb check` compares it with the boxes of the text.

## The first statements

| Volume | Statement | Difficulty |
| --- | --- | --- |
| P2 | The first-order rate law has the one solution [A]₀ e^(−kt); its half-life is ln 2 / k | easy |
| P2 | The second-order rate law has the one solution [A]₀ / (1 + k[A]₀t) while it exists | easy |
| P2 (first told in S15) | Balancing: the balanced equations of a reaction are the kernel of the composition matrix; for one reaction the kernel has rank 1 | easy |
| P2 | The concentration of H⁺ of a weak acid is the one positive root of its cubic equation | medium |
| P1 | The energy levels of a particle in a box; the count of nodes | easy, with Physlib |
| P3 | For an ideal gas reaction, the equilibrium extent moves with pressure in the direction of fewer molecules | medium |
| P4 | A to B to C: the exact solution, the time of the maximum of B, and the bound on the steady-state error | medium |
| F7 | The orthogonality of the character tables of the common point groups | medium |
| B6 | Michaelis-Menten from the steady state, with the assumptions listed | easy |
| P17 | The deficiency zero theorem for reaction networks | hard, the target of the shelf; crnt-lean (MIT) has a proof to port after a person has read its statements |
| O6 | The count of stereoisomers and of substituted benzenes by Burnside's lemma | medium |

01-research-2026.md has 55 candidate statements by volume: 32 easy, 21 medium and 2 hard. The easy ones are the first goal.

## Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. The build checks equations and numbers |
| high | At most one box in a chapter, "a computer checked this", for the curious reader |
| undergraduate | The main derivations of each chapter that has one; units of the main formulas |
| graduate | The results that the volume states as theorems; the derivations where the libraries have the tools |
| research | What the libraries can state; the rest with a written reason. The formal gaps of the field are listed as open problems |

Shelves O, I, B, A and E have many chapters with no derivation. A chapter with nothing to prove has no Lean box, and it does not need an excuse in the text: the evidence is data. The volume plan gives the reason once.

## Where Lean runs

Lean never runs on the Mac. Each Lean command runs on server3 or server4, in `~/chemistry3/chemistry3-lean`, apart from the workspaces of the other projects, with a limit on jobs on server4. The Mathlib cache is shared by link where the pin is the same, because the disks are small.

## Rules

1. A box says what is checked and what is assumed, in words that match the statement. The second reader compares them.
2. No `sorry` and no new axiom in a released box.
3. A statement says something that a chemist would want to know. A renamed definition or an identity that holds by unfolding is not counted. Each theorem lists its chemical assumptions, and its conclusion is never one of them.
4. A box names its source in Physlib or Mathlib when it uses one.
5. A change of a pin runs the full build first.
6. A statement that fits Physlib or Mathlib is offered upstream, with the author's approval for each pull request.
