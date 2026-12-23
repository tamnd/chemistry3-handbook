# Contributing to Chemistry 3.0

Thank you for helping. The repository is public, and the smallest contribution counts: an issue that points out a wrong formula, a wrong unit or an unclear sentence helps every later reader. This file gives the rules in short. The full rules are in `docs/writing.md` (the writing standard), `docs/content-format.md` (the source format), `docs/quality.md` (the checks and the review), `docs/languages.md` (English and Vietnamese), `docs/figures.md` (the figure programs and the chemistry helpers) and `docs/lean.md` (the ties to Lean). The plan behind them is in `docs/plan/`.

## The writing rules in short

### The voice

- Write plain English in the style of ASD-STE100: short sentences (at most 20 words in an instruction, at most 25 in a description), one idea in each sentence, one meaning for each word, and the active voice.
- The reader is "you" and the author is "we". Never write "the reader" in the text.
- Chemistry words keep their chemistry meaning: "pure", "neutral", "organic", "strong", "stable", "mixture", "salt" and "reduce" are never used in an everyday sense. A strong acid is one that gives up its protons fully, not a concentrated one.
- Atoms do not want, like, try or need. Say what pulls, and what the energy does.
- Say why. "Because it is more stable" is half an answer: more stable than what, and by how much?
- "Chemical" is not an insult and "natural" is not praise.
- Say what is measured and what is inferred. State the limits of every model.
- No hype and no false ease: no "beautiful", "elegant", "mysterious", "clearly", "obviously", "simply". If a step is short, show it. If it is long, say so and do it.
- No em dash and no en dash. A range uses "to": "pages 3 to 7". A pause uses a comma, a colon, a full stop or brackets.
- One paragraph is one line in the source. No line break inside a paragraph and no page breaks.
- No words from the banned list in `style/banned.yaml`. `chb check` fails on them.
- No idioms and no word play, so that the text translates well.

### Numbers and units

- Every number has a unit or is marked as a pure number. SI units throughout, with the conversion at first use of any other unit.
- No constant typed by hand: write `\const{R}`, and `chb` takes the value from `constants/`.
- Each displayed equation of a law, a model or a result has a label, and `chb` checks its dimensions from `quantities/`.
- A result has the significant figures that its inputs allow, and from the undergraduate level on, its uncertainty.

### Formulas, equations and structures

- Type a formula or an equation with `\ce{...}`. `chb` checks that atoms and charge balance.
- A structure in a figure comes from its record, not from a drawing by hand.
- A curved arrow starts at electrons and ends where the electrons go.
- Give an energy of reaction with its basis: enthalpy or Gibbs energy, the temperature, and "per mole of reaction as written".

### The three views

Each main idea has one figure with three panels, always in this order: what you see, what the particles do, what the symbols say. The particle panel has the right count of each particle.

### The chapter

Each chapter has the same parts, in this order: the opening (a phenomenon or a puzzle that ends with the question of the chapter), the goals, "Are you ready?", a prediction, the sections, the lab, the simulation, the misconceptions, the summary with the table of symbols, the problems, "Talk about it" and the notes. A section builds one idea: what we see, a model, the formula or the equation, a worked example with numbers and units, the test of the model against data, and the limits of the model.

### Evidence, labs and safety

- Every law comes with its evidence: a lab that you do, or published data that you analyse, with its source and licence.
- Each home lab has a safety box and uses only materials on the allowed list of `docs/plan/41-experiments.md`: things from a kitchen or a pharmacy, in small amounts. Never mix cleaning products. School activities with heat, sharp tools or small parts carry the mark "with an adult".
- An experiment that needs more is a supervised lab, for a teaching laboratory with a trained person, or a data lab.
- The hazard policy (`docs/plan/52-hazard-policy.md`) binds every pull request. The books teach how to recognise and avoid a danger. They give no route, amount or condition for making a weapon, an explosive, a poison or an illegal drug. A pull request that adds one is closed.
- A question about the safety of a lab gets an issue with the label `safety` on the day you find it.

### Problems

Each chapter has at least 15 problems on the ladder ★ to ★★★, of five kinds: estimation, derivation or mechanism, computation, data and context-rich. One problem in three has a picture, and at least two give one of the three views and ask for another. Each problem has an answer, ★ and ★★ problems have full solutions, and ★★★ problems have hints.

### Concepts, quantities and figures

Each concept has one home: the section that defines it, with the term in bold. Other places recall it with a concept reference, as `[[activation-energy]]`. Each quantity has one symbol, from `quantities/`. Each figure is a small program in `figs/<code>/`, each simulation a Go program with a test in `sims/<code>/`, and each data set a folder in `data/<code>/` with its fetch script, checksums, licence and citation.

## The workflow of a pull request

1. Open an issue first for a new chapter that needs discussion, for a doubt about the chemistry, or for a question about safety. A doubt (a sign, an assumption, a value that differs between sources) gets an issue with the label `doubt` on the day you find it.
2. Make a branch from `main`, named `<kind>/<code>-<slug>`, as `chapter/P2-how-fast` or `fix/P2-enthalpy-sign`.
3. Write one or two sections for each pull request. The text comes first and waits for nothing: it teaches all of its ideas without the simulation and without Lean. The simulation, the Lean box and the Vietnamese text follow, each in a pull request of its own. A Lean statement merges first in tamnd/chemistry3-lean, and then the handbook gets the box and the new pin in `EDITION`.
4. Add a change note, a small file `changes/<number or branch>.md` with one line for each change ([changes/README.md](changes/README.md)). Do not edit `CHANGELOG.md`.
5. Run the checks (below) and fill in the pull request template: the changes, the checks with the host and the commit, the measures and the doubts.
6. Give the pull request a short, plain title, as "P2 Chapter 6: How Fast?", the labels that fit (`kind/...`, `vol/...`, `shelf/...`, `lang/vi`) and the milestone of the volume.
7. A second reader reviews the chapter against the checklist of `docs/quality.md`, and does at least one of its labs.
8. The pull request is merged with a squash merge, and the branch is deleted.

A pull request that changes a released label, a concept home, a quantity symbol or a volume code says "Breaking:" in its body and in its change note.

## The checks

Install `chb` from tamnd/chemistry3-agent at the release that `EDITION` names (see `README.md`), then run in the root of the repository:

```sh
chb check
chb build --all --draft
```

`chb check` must report 0 faults. `scripts/ci.sh` does all of it in one go: it installs `chb` at the tag in `EDITION` with `uv`, checks the roadmap and `roadmap.yaml`, reads the change notes, checks that no em or en dash slipped in, runs gofmt, go vet and go test on the Go modules `sims/` (the simulations) and `examples/` (the code of the worked examples), with Go from `sims/go.mod`, and runs `chb check`. In a pull request a fault that main has too, in a volume that you do not change, is printed and does not stop you. Add `--build` for the draft build. To test against a local checkout of chemistry3-agent, run `CHB_SRC=../chemistry3-agent scripts/ci.sh`. CI runs the same script, and a pull request without the result of the checks is not merged.

You do not need Lean to check the handbook: `chb check` reads the copy of the Lean export in `lean/book.json`.

## Licenses of contributions

By opening a pull request, you agree that your text and figures are published under CC BY-NC-SA 4.0 (`LICENSE`), and your figure programs, simulations, code examples and scripts under the MIT license (`LICENSE-CODE`).
