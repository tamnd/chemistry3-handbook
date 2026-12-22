# The chapter

This file is the writing standard of Chemistry 3.0. Its base is the standard of the two sister series: the voice, the banned words, the forms of definitions, statements and problems, the bold terms and the index. It adds what chemistry needs: the three views of each idea, mechanisms, substances with checked records, hazards, and an answer to the question that every learner has, "why does it do that?". roadmap/levels.md says what changes at each level.

## The test of a chapter

A chapter is good when a person who read it once, without a teacher, can do three things the next day: tell a friend what it was about with one story and one picture, say why the main thing happens and not only that it happens, and solve a problem that is not a copy of an example. The rest of this file serves that test.

## The parts of a chapter

A chapter of an undergraduate volume has these parts, in this order. Lower levels use fewer parts, and research volumes add the state of the field.

1. **The opening.** A substance, a change or a measurement that the reader can see, with a large picture: a blue solution that waits thirty seconds and then turns black, two bottles that look the same and smell of caraway and of mint, a steel bridge that rusts from the inside. It ends with the question that the chapter answers.
2. **Goals.** Three to six actions: "predict which of two reactions is faster and say why", "find the order of a reaction from a table of concentrations".
3. **Are you ready?** Three to five short questions on what the chapter uses, with the place to read again if an answer is wrong.
4. **Predict.** The reader writes what they think will happen. The chapter comes back to it.
5. **The sections.** Each section has one idea and goes from the thing to the symbols: what we see, what the particles do, the word for it, the formula or equation, a worked example with numbers, the test against data, and where the idea fails. Two or three check questions follow.
6. **The lab.** One home lab or one data lab (41-experiments.md).
7. **The simulation.** One Go program (42-figures-and-code.md): what it computes, what to change, and what shows that it is right. It joins the chapter after the text. The chapter is complete without it: a reader of the paper book loses no idea.
8. **Wrong ideas.** The misconceptions that learners bring to this subject, each with what settles it. They come from chemistry education research (01-research-2026.md) and from reports of readers. The `misconception` box itself stands earlier, at the place where the wrong idea arises, because a plain warning at that place works best. The sentence "breaking a bond costs energy" is in S17, in P2 and in B1, where "the high-energy bonds of ATP" would undo it.
9. **Summary on one page.** The main ideas as one picture with the three views, the equations with their limits, the reactions of the chapter, the table of symbols.
10. **Problems.** At least 15 on a ladder of ★ to ★★★. Answers to all, full solutions to ★ and ★★, hints to ★★★. One in three has a picture.
11. **Talk about it.** Two or three questions with no single answer, and one thing to show a friend.
12. **Notes.** Who found it, what went wrong first, where the idea works in the world today, and where to read more.

## The three views

This is the signature of the series (D7). For each main idea one figure has three panels, always in this order and always with the same frame:

| Panel | Name | What it shows | Example: salt dissolves |
| --- | --- | --- | --- |
| 1 | What you see | A drawing or a photograph of the thing at the size of the hand, or a measured graph | A spoon of salt in a glass; the crystals get smaller; the water stays clear |
| 2 | What the particles do | A drawing at the scale of atoms, with the count of each particle right and a scale bar or the words "not to scale" | Water molecules turn their oxygen to Na⁺ and their hydrogen to Cl⁻ and carry them off |
| 3 | What the symbols say | The formula, equation, graph or structure | NaCl(s) → Na⁺(aq) + Cl⁻(aq) |

Rules:

1. The same thing has the same colour in the three panels, the text and the simulation.
2. The particle panel conserves atoms: what is there before is there after. `chb` counts the particles that the figure program draws and compares them with the equation.
3. The particle panel shows the crowd, not two neat molecules, when the idea is about a crowd (rate, equilibrium, solution, temperature).
4. The text says what the drawing gets wrong: atoms have no colour, no hard edge, and are never still.
5. The reader does the step between panels too. In each chapter at least two problems give one panel and ask for another.

## The forms

The source format of the sister series (fenced blocks with a kind and a label) gains these kinds. `chb` numbers, checks and renders each one.

| Kind | What it holds | Checks |
| --- | --- | --- |
| `reaction` | A reaction equation, with state symbols and conditions where they matter | Atoms and charge balance; each species has a record or is marked as an intermediate |
| `mechanism` | The steps of a mechanism with curved arrows, and the evidence for it | Atoms, charge and electrons balance in each step; the steps add up to the reaction; at least one reference to evidence |
| `substance` | A box about one substance: what it looks like, its structure, where it is met, its hazards | The record in `substances/` |
| `law` | A law with its domain of validity | Units of each side; a link to the measurement that tests it |
| `model` | A model: its assumptions, what it predicts, where it fails | Assumptions listed; a section that tests it |
| `definition` | A quantity or a term: symbol, unit, meaning | The symbol and unit match `quantities/` (IUPAC Green Book) |
| `derivation` | A derivation, step by step, with what each step uses | Dimensions of each step; the Lean tie where one exists |
| `example` | A worked example with numbers | Each number computed again by the build |
| `experiment` | A historic or modern experiment: who, when, the setup, the result with its uncertainty | Source cited |
| `lab` | A home lab, a supervised lab or a data lab | Safety box; materials on the allowed list of its kind; data file and licence |
| `simulation` | A Go program and what it shows | The program exists and its test passes |
| `estimate` | An order-of-magnitude estimate | Within a factor of 3 of the stated value |
| `misconception` | A wrong idea and what settles it | A link to a section, a lab or a source |
| `safety` | The safety box with the hazard pictograms and what to do if something goes wrong | Required in each lab |
| `state` | In research volumes: the state of a question at a date | A date and sources |
| `theorem`, `proof` | The mathematical results that a volume proves itself | As in Math 3.0 |

## The voice

- Plain English in ASD-STE100 style: short sentences, the active voice, one meaning for each word, no em dash, no en dash, one paragraph on one line. The reader is "you".
- **Talk like a good teacher at a table.** Ask, let the reader think, answer. Use a story where a story is true. A joke is allowed when it helps and hurts nobody.
- **Say why.** "Because the oxygen pulls the shared electrons" is an answer. "Because it is more stable" is half an answer: more stable than what, and by how much?
- **Do not give atoms wishes.** Atoms do not want, like, try or need. Energy goes down or the number of ways goes up. A picture with wishes can appear once, named as a picture, with the true reason beside it.
- **Chemistry words have one meaning.** "Pure", "neutral", "organic", "strong", "stable", "mixture" keep their chemistry meaning. A strong acid is one that gives up its protons fully, not a concentrated one, and not a dangerous one.
- **"Chemical" is not an insult and "natural" is not praise.** Water is a chemical. The dose and the use decide.
- **Say what is measured and what is inferred.** A peak at 1715 cm⁻¹ is measured. A carbonyl group is inferred from it.
- **Mechanisms are models.** "The evidence fits this path and rules out that one", never "the molecule does this" without the evidence near.
- **Names and dates only where they are certain.** Credit goes to teams, and to people whom the old books left out, when a source supports it.
- **No hype.** The wonder comes from the chemistry, not from the adjectives.
- **Hard parts are marked as hard**, with the reason and a way round for a first reading.
- **Rules to learn by heart come last.** First the pattern, then the reason, then a short table that the reader could have made. A list of reactions with no idea that joins them is a fault.

## Equations, formulas and structures

- Formulas and reactions are typed with `\ce{...}`, so that the PDF, the web and the check read the same text. State symbols are given up to year 1 and where they matter later.
- A structure in a figure comes from its record. Skeletal formulas are taught in F4, Chapter 5, and O1 gives the practice; before F4, the school volumes show all atoms or balls and sticks, and a figure in S21 shows the step.
- Curved arrows start at electrons (a bond or a lone pair) and end where the electrons go. The check compares the arrows with the bonds that change.
- Energies of reaction are given with their basis: ΔH° or ΔG°, the temperature, and "per mole of reaction as written". Standard pressure is 1 bar.
- Names follow the IUPAC recommendations. A common name (acetic acid, acetone) is given beside the systematic one at first use, and the volume then uses one of them.

## Problems

| Kind | What the reader does | Example |
| --- | --- | --- |
| Draw it | Draws the particles, the structure or the mechanism | Draw what is in the beaker after the acid is added, with ten molecules of water left out |
| Explain it | Says why, in words, to a named person | Explain to a twelve-year-old why sugar water does not conduct |
| Compute it | Calculates with units and uncertainty, or changes a Go program | How much vitamin C is in the juice, with its uncertainty? |
| Read the data | Analyses real data or a real spectrum | Find the order of the reaction from this table of 1889 |
| Judge three drawings | Says which of three particle drawings fits the experiment, and what is wrong with the others | Three pictures of a gas after it is cooled; in one the molecules shrank |
| Find the mistake | Finds the fault in a wrong solution or a wrong picture | This student heated the ice and the molecules grew. What would you tell them? |
| From the world | Solves a problem with information missing or extra | Is this lake safe for trout after the rain? |

Each chapter has problems of at least five of these kinds, and each part of a volume ends with mixed problems that do not say which chapter they need.

## Research volumes

A research volume adds to each chapter the state of the question with its date, the open problems with the experiments that may settle them, a table "what is known, what is claimed, what failed", and the key papers with one sentence on each. Its problems are projects: draw a published figure again from open data, compare two methods, find the weak control in a paper, or estimate what a planned experiment will see.
