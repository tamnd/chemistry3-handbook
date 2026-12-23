# The writing standard

This file is the standard for the text of Chemistry 3.0. Each writer, human or agent, reads it before a chapter. `chb check` enforces the rules that a program can check. The second reading ([quality.md](quality.md)) checks the rest. The reasons are in the plan: [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/41-experiments.md](plan/41-experiments.md), [plan/42-figures-and-code.md](plan/42-figures-and-code.md), [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) and [plan/52-hazard-policy.md](plan/52-hazard-policy.md). Codes such as D13 name the decisions in [plan/00-README.md](plan/00-README.md). A thing marked "planned" does not exist yet; the milestone after it is from [plan/49-milestones.md](plan/49-milestones.md).

## 1. The voice

- **Plain English in the style of ASD-STE100.** Write short sentences: at most 20 words in an instruction, at most 25 in a description. One idea for each sentence. One meaning for each word. Use the active voice where a person or a thing acts.
- **The reader is "you"; the author is "we".** "We drop a tablet into cold water and into warm water." "You can time the change of colour with a phone." Never write "the reader" in the text.
- **Present tense** for chemistry. "The rate falls as the vitamin C is used up", not "the rate will fall".
- **Chemistry words have one sense.** Pure, neutral, organic, strong, stable, mixture, reduce and salt keep their chemistry meaning. A strong acid is an acid that gives up its proton almost completely in water; a concentrated acid has much acid in each litre. Never use one word for the other.
- **"Chemical" is not an insult and "natural" is not praise.** Water is a chemical. A poison from a plant is natural. Say which substance you mean, how much of it, and what it does.
- **Atoms have no wishes.** "Sodium wants to lose an electron" explains nothing. Give the energy or the count: to take one electron from a free sodium atom costs 496 kJ/mol, and the crystal or the water pays it back.
- **Say what is measured and what is inferred.** "The infrared spectrum has a peak at 1715 cm⁻¹" is a measurement. "The molecule has a carbonyl group" is an inference from it. Keep the two apart.
- **A mechanism is a model.** Data support it or rule it out. Write "the rate law agrees with this mechanism", never "the rate law proves this mechanism".
- **State the limits of every rule.** The octet rule, the principle of Le Chatelier and the ideal solution each have cases where they fail. Name one, and give the size of the error in a typical case.
- **Say why.** A rule to learn by heart comes last, after the picture and the reason.
- **Honest about the open.** When chemists do not know, say so, and say what would settle it.
- **No hype and no false ease.** The wonder comes from the chemistry, not from the adjectives. If a step is short, show it. If it is long, say so and do it.
- **No dashes.** No em dash (U+2014) and no en dash (U+2013). Ranges use "to": "pages 3 to 7", "20 to 25 °C". A pause uses a comma, a colon, a full stop or brackets.
- **No line break inside a paragraph.** One paragraph is one line in the source.

## 2. The banned list

`chb check` fails on the words of `style/banned.yaml` in content/ (case-insensitive, whole words). A word banned only in one sense, marked "(as ...)" below, is a warning for the second reading. Each entry of the file has a reason and a replacement. The file is not in the repository yet; the table below is its content. It is the list of Math 3.0 with two groups for chemistry.

| Group | Words and phrases |
| --- | --- |
| Hype | beautiful, elegant, powerful, remarkable, striking, stunning, profound, deep (as praise), magic, magical, amazing, crucial, vital, pivotal, key (as praise), robust (outside its technical sense), seamless |
| False ease | clearly, obviously, trivially, simply, just (as "only easy"), of course, it is easy to see, it is straightforward, the reader can easily verify, needless to say |
| AI style | delve, dive into, deep dive, unpack, unlock, leverage, harness, journey, landscape, realm, tapestry, navigate (outside graphs), embark, foster, underscore, showcase, intricate, nuanced, multifaceted, holistic, synergy, testament, in today's world, it is worth noting, it is important to note, let us explore, in this section we will explore |
| Filler | basically, essentially, actually, really, very, quite, in order to, due to the fact that, at this point in time, a number of |
| Vague time | currently, recently, nowadays (use a year) |
| Audience | alone, without a teacher, no teacher (the reader learns with others) |
| Chemistry hype | revolutionary, miracle, wonder material, holy grail, mysterious (as praise), mind-blowing |
| Chemistry sense | chemical-free, toxic (with no dose), wants, likes, tries, happy (of an atom, an ion or a molecule), energy stored in the bonds, heat content (use enthalpy), proves (of an experiment or data) |
| Forbidden marks | em dash, en dash, the ellipsis character |

A pull request that changes the list changes `style/banned.yaml` and this table together.

## 3. The chapter

An undergraduate chapter has these parts, in this order. [plan/40-the-chapter.md](plan/40-the-chapter.md) gives each part in full. [plan/roadmap/levels.md](plan/roadmap/levels.md) gives what changes at the other levels.

1. **The opening.** A thing that you can see, smell or measure, with a large picture. It ends with the question that the chapter answers. "How Fast?" of P2 opens with a glass of clear liquid that stays clear and then turns dark blue in a second.
2. **Goals.** Three to six actions with a number where one fits: "predict the time of the change within 15 percent".
3. **Are you ready?** Three to five questions on the prerequisites, each with the section to read again.
4. **Predict.** You write a prediction before the main idea: with twice the vitamin C, does the clock take twice as long? The chapter comes back to it.
5. **The sections.** One idea in each section, in this order: what we see, what the particles do, the word, the formula or equation, a worked example, the test against data, where it fails. Two or three check questions follow each section.
6. **The lab.** One home lab or one data lab (section 6).
7. **The simulation.** One Go program (section 8).
8. **Wrong ideas.** The ideas that learners bring, each with the evidence that settles it. The `misconception` box itself stands earlier, at the place where the wrong idea arises.
9. **Summary.** One page, with one three-views picture of the main idea, the main results with their units and limits, and the table of symbols.
10. **Problems.** The ladder of section 9.
11. **Talk about it.** Two or three questions with no single answer, and one thing to show a friend.
12. **Notes.** History with sources, where the idea is used today, and other books.

A research chapter adds the state of the question with its date, the open problems, the main papers to read next (D20), and a table of what is known, what is claimed and what failed. A chapter longer than its budget by 25 percent fails the check (D17). A chapter that needs more is split.

### The three views

Each main idea appears in three views, side by side in one figure (D7). This is the signature of the series.

| Panel | What it shows | In the vitamin C clock |
| --- | --- | --- |
| 1. What you see | The glass, the flame, the crystal, the instrument | A clear liquid, then dark blue |
| 2. What the particles do | Atoms, ions and molecules, as a crowd | Iodine molecules form, and vitamin C takes each one away until no vitamin C is left |
| 3. What the symbols say | The formula, the equation, the graph | The two equations, and the graph of the concentrations with the switch marked |

- **The order and the frame are the same** in every volume. A thing has the same colour in all three panels, in the text and in the simulation.
- **The particle panel conserves atoms.** Count them before and after: `ch.conserved` of the figure library does it in the program of the figure.
- **Show the crowd.** One pair of molecules does not show a rate or an equilibrium. Draw many, and say that a real drop has far more.
- **Say what the drawing gets wrong:** the scale, the colours, the empty space, the number of particles.
- **At least two problems in each chapter** give one panel and ask for another.

## 4. Laws, models, equations and derivations

- **Every law has its evidence (D9).** Each `law` block links to the experiment or the data that tests it. In a volume of theory the evidence is a data lab.
- **A model lists its assumptions first.** Then its equations, then where it fails. "The reaction is first order" never appears without its condition, such as "at 65 °C, in the gas, at these pressures".
- **A derivation shows every step that a reader at the level needs.** Each step that is not a direct computation names what it uses. A step that you can skip is marked, not removed.
- **Each reaction equation balances in atoms and in charge (D10),** and has its state symbols up to the first year of university. Write it in `\ce{}`: `chb` counts the atoms and the charge. A reaction that the text uses again gets a block `reaction` with a number, its steps get a block `mechanism`, and an important substance gets a card with the block `substance` ([content-format.md](content-format.md), section 12). The command `\sub{}` is planned.
- **A curved arrow starts at electrons:** at a lone pair or a bond, never at a proton. Each step of a mechanism keeps atoms, charge and electrons.
- **An energy has its basis.** Write ΔH° or ΔG° with the temperature, the standard pressure of 1 bar and "per mole of reaction as written". Never use ΔG° for a mixture that is not at standard conditions: there, ΔG and the reaction quotient decide.
- **Names follow IUPAC,** with the common name at first use: ethanoic acid (acetic acid).
- **Mathematics comes from Math 3.0 and physics from Physics 3.0 (D5).** Do not teach again what they teach. Remind in one sentence and name the home by its code, as math3:N1, with no backquotes. The reader gets "Volume N1 of Mathematics 3.0" ([content-format.md](content-format.md), section 8).
- **Mathematical results.** A result that the volume proves itself uses the `theorem` and `proof` blocks of Math 3.0, with hypotheses first.
- **Labels.** Each law, model, definition, derivation and statement has a label, unique in the book. The slug starts with the three letters that the plan of the volume gives to the chapter, as `fas` for "How Fast?" of P2: `der:fas-first-order` (D22). A label never changes after a release.

## 5. Units, numbers and constants

[plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) gives the reasons and the sources.

- **No constant typed by hand.** Write `\const{N_A}`, `\const{R}` or `\const{F}`. `chb` puts in the value, the unit and the uncertainty from `constants/`.
- **No atomic weight and no thermodynamic value typed by hand** when a record has them. An atomic weight is in `elements.yaml` and a molar mass is in the record of the substance in `substances/`. The thermodynamic tables are files in `thermo/`, each from one source, and `chb` compares each printed ΔH°, ΔS°, ΔG° and K of an example with them ([content-format.md](content-format.md), section 12). P2 uses `thermo/nbs270.yaml`. Give a value that no table has its source and year in the text.
- **Every number has a unit or is marked as a pure number.** Write a number with its unit as `\qty{0.10}{mol/L}`. Never type the space by hand.
- **Large numbers follow the language.** English text and figures write a comma from 10,000 on: "14,400", and in mathematics `14{,}400`. A number of four digits has no sign: "1997", "1000", "2300". Vietnamese text writes a narrow space, "14 400", because its comma is the decimal mark. A record number, as PubChem 5702198, is a name and has no sign.
- **Long constants keep groups of three digits with a narrow space** in every language, before and after the decimal mark: 6.022 140 76 × 10²³ and 299 792 458 m/s. The same holds for a measured value with more than four digits after the decimal mark, as 5.431 020 511.
- **SI units, and the units that chemists use beside them:** litre, mol/L, bar, ångström, electronvolt, cm⁻¹ and dalton. Give the conversion at first use. Energies are in kJ/mol; give kcal/mol once, with the factor, where the field uses it. Say what a ppm counts: mass, volume or amount.
- **A logarithm takes a pure number.** Divide by the unit first: $\ln(k / \mathrm{s^{-1}})$, and pH from an activity, or from a concentration divided by 1 mol/L.
- **Units are roman, quantities are italic,** as in ISO 80000 and the Green Book of IUPAC. The symbols of elements are roman.
- **Each symbol is in `quantities/`** with its dimension. A volume that uses another symbol says so in its table of symbols.
- **Each displayed law, model or result has a label.** The check reads its dimensions.
- **Significant figures follow the level.** At undergraduate level and above, a measured result is a value with its standard uncertainty, as 24.79(5) kJ/mol.
- **Worked examples keep full precision and round only at the end.** The example block holds the inputs and the formula, and `chb` computes the result again (D11).
- **An estimate gives round inputs with their source,** a result to one significant figure, and a check against a known value.
- **Every quoted measured value names its source and year.** Every computed value names the method, the basis set, the program with its version, and the expected error. Never print a computed number as a measured one.

## 6. Experiments and safety

[plan/41-experiments.md](plan/41-experiments.md) gives the kinds of experiment, the kits and the examples. [plan/52-hazard-policy.md](plan/52-hazard-policy.md) binds every volume, figure, data set, simulation, issue and answer (D15). Read it before you write a line about a dangerous substance.

### The page of a lab

1. A picture of everything on the table before the start, with labels.
2. The question, and a line for the prediction.
3. The safety box.
4. The steps, one action each.
5. A table to fill in, and a photograph of a real run when there is one.
6. What you see, what the particles do, what the symbols say.
7. The analysis: a table, a graph and a sentence in middle school; a spread and a straight line in high school; error propagation, a weighted fit and its residuals at undergraduate level.
8. "It did not work?": the three most frequent causes.
9. "Change one thing": two or three ideas for an experiment of your own.

A result far from the accepted value is not a failed lab. Explain how to find the cause, and ask for it in a problem.

### Home labs

- **Only the materials of the kits,** and only the kit of the volume or of a lower level. The kits are Kitchen, Pharmacy, Measuring, Light, Electric and Models. The allowed list, `style/materials.yaml`, has the largest amount and the strongest concentration for each level. The lab gives its materials, and `chb` compares them with the list (H004).
- **Glasses on,** from middle school in every lab.
- **Never mix cleaning products.** Bleach is in no kit. Say why, because this accident hurts people each year.
- **No strong acids or bases, no drain cleaner, no organic solvents** apart from small amounts of rubbing alcohol with no flame in the room.
- **No mains electricity, no closed vessel with gas in it, no electrolysis of salt water, no fire** beyond a candle with an adult.
- **Food and lab things stay apart.** A cup from an experiment does not go back to the kitchen. Nobody tastes an experiment unless the page says that this one is food.
- **Mark "with an adult"** on each school activity with heat, glass, sharp tools or small parts, or with water near electricity.
- **Each lab says how to throw things away.** Nothing in a home lab needs more than the sink with water or the waste bin.
- **The safety box ends with what to do if something goes wrong,** and says to call the local poison centre or the emergency number.
- **Ask what happens when a child of twelve does the steps in the wrong order.** A lab that is safe only when everything goes right does not go in.
- **Mark each home lab** "tested", when a person did it with the listed kit, or "not yet tested by a person". A reading that a program made carries the word "simulated" in the text, the caption and the file (D14).

`chb` checks part of this today: a home lab has a safety box (H001), an activity for children has its "with an adult" (H002), and a lab uses nothing from the never list (H003).

### What the handbook teaches about danger, and what it never prints

The handbook teaches hazard and risk, dose, storage, the pictograms of the GHS, why things burn and poison at the level of a general textbook, history and law, detection, protection, treatment, and accidents as lessons.

It never prints:

1. a procedure, a route, conditions, quantities, equipment or a source of materials for explosives, chemical weapons or their precursors, toxins or controlled drugs, and no way to make one of them worse;
2. a method that makes a pathogen or a toxin more dangerous;
3. a detail of enrichment, separation or weapon design beyond open textbooks on nuclear energy;
4. a home lab with a material outside the allowed list;
5. a way round the law or a safety system.

**The pieces count together.** A hint in a problem, a row of a table, a figure, a data set and a reference with a page number can add up to an answer. The policy judges the whole.

### The safety review

A text, figure, data set or simulation on such a subject gets the label `safety` and a review with two questions. `style/restricted.yaml` has the classes and their trigger words. `chb` stops a file that has one of them until `style/reviews.yaml` has a review of its present version (H007). The list reads words only. So the writer asks for the review when the subject is there and the word is not.

1. Would a person who wants to do harm learn a step here that a general textbook does not give? If yes, the detail goes out, whatever the answer to the second question is.
2. Does the learner need this detail to understand the idea?

When you are not sure, the detail stays out, and the author decides. Do not keep a draft that breaks the policy in a branch, an issue or a log. A safety report on a released text comes before all other work.

## 7. Data

- **Use real published data (D14).** Each data set has a folder `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md` and an `extract/` under 2 MB. P2 uses the switching times of Kerr, Thomson and Smith (2019) and the rate constants of Daniels and Johnston (1921).
- **Use a data set only when its licence allows the use in an open book.** When the licence is not clear, link to the data and do not copy them.
- **A data lab says what the data are and how they were taken.** It says what you compute and gives the accepted value.
- **No data value typed by hand** when a fetch script can give it. A table that exists only on the paper of an old article is typed twice, by two people or agents, and compared.

## 8. Simulations and code

[plan/42-figures-and-code.md](plan/42-figures-and-code.md) gives the reasons.

- **Simulations are Go programs (D12)** in `sims/<code>/<name>/`. Each has a test against a known result: a conserved quantity, an exact solution, a limit or a published number. The test of `vitamin-c-clock` is the published formula for the switching time.
- **Name the numerical method** (Euler, Runge-Kutta, an implicit step for stiff rates, velocity Verlet, Monte Carlo, Gillespie and others), say why it was chosen, and show its error in one problem.
- **Name two or three things to change,** such as a concentration, a temperature or a step size, and what you should see.
- **A simulation of a dangerous reaction uses made-up substances A and B** and made-up numbers, and says so.
- **Listings come from `examples/`.** `chb` includes them. Hand-written code in the text is a fault. Show a listing longer than 40 lines in part, with a link.

## 9. Problems

| Mark | Meaning | In the book |
| --- | --- | --- |
| ★ | Applies the section | Answer and full solution |
| ★★ | Joins two ideas or needs a choice | Answer and full solution |
| ★★★ | Needs a new idea or a long computation | Answer and a hint |

- **Each chapter has at least 15 problems** and problems of all five kinds that `chb` knows: `estimation`, `derivation`, `computation`, `data`, and `context` for problems from the world.
- **Each chapter also has at least five of the seven chemistry forms:** draw it, explain it, compute it, read the data, judge three drawings, find the mistake, from the world. The form is in the text of the problem; it is not an attribute.
- **At least two problems of each chapter change the view.** They give what you see, the particles or the symbols, and ask for another of the three. For example, the reader sees a picture of the particles before and after, and writes the equation. Mark such a problem with `views=true` beside its kind ([content-format.md](content-format.md#problems)). `chb check` counts the marks (E007). It does not read the problem, so the second reader looks if the view really changes.
- **A computation problem changes or writes a Go program.** A data problem analyses a real data set.
- **A research volume sets projects:** reproduce a figure of a paper from open data, compare two methods, or estimate what a coming experiment will measure.
- **No answer in the text of a problem.**

## 10. Figures

Most of chemistry happens where no eye can see it, so the pictures come first (D8). The bar below is a minimum, from [plan/roadmap/levels.md](plan/roadmap/levels.md). `chb figs --count` prints the count of each chapter, and `chb check` gives F004 for a chapter under the bar: a warning in a draft, a fault in a complete volume. The program takes the mean over the pages of the opening, the sections and the labs. The pages of the notes, the summary, the problems and the answers do not count. The second reader counts what a program cannot see: a figure for each main idea, each main result and each experiment. When in doubt, add a figure.

| Level | Figures |
| --- | --- |
| elementary | At least one on every page, and most pages are more picture than text. A picture for each step. An opening picture with a zoom into it. One animation in each chapter |
| middle | At least one on every page, and two on most pages. A three-views figure for each main idea. A drawing of each experiment |
| high | At least one on every page, about one for each 300 words. The three views, an energy or concentration graph, and the apparatus |
| undergraduate | At least one on every page, about one for each 350 words. The three views for each main idea. Each mechanism with its arrows and its energy profile |
| graduate | At least one for each 450 words, and one for each main result. A map of the ideas. The important data drawn again |
| research | At least one for each 600 words, and one for each main result and each data set. A map of the field, and a table of what is known and what is open |

At every level:

- **Each chapter opens with a large figure.**
- **When a picture can explain an idea, the picture comes first.**
- **Each main idea, worked example and derivation has a picture.**
- **Each experiment has a drawing of its apparatus.**
- **Each data set has a plot with its uncertainties.**
- **At least one problem in three has a figure.**
- **From the high level up, each chapter has at least three moving or 3D figures,** and at undergraduate level each named molecule can be seen in 3D. The moving figures of [figures.md](figures.md) can show a molecule in 3D.

The rules for each figure ([figures.md](figures.md) has the steps):

- **Every figure is a program** in `figs/<code>/`, computed from the same numbers as the text, or a photograph with its record. A figure never types a number that the text also states.
- **A caption says what to see,** not only what the figure is.
- **Each figure is referenced in the text before it appears.**
- **Each figure reads in grey** and has alt text that says what it shows. Colour is never the only carrier of meaning.
- **A plot of data shows the uncertainty of the data.** A fit shows its residuals when the fit is the point.
- **A particle drawing has a scale** or the words "not to scale".
- **Three pictures are always wrong:** electrons as planets shown as the true atom, molecules that grow when they are hot, and lone molecules with empty space between them in a liquid.
- **No picture from an image generator stands for a real thing,** such as apparatus, a crystal, a cell, a person or data.

## 11. The Lean box

A Lean box shows the Lean statement of a main result. The writer writes only the label: `::: lean der:fas-first-order` and `:::`. [lean.md](lean.md) gives the rules.

- **The words of the box say what Lean checks and what is assumed.** Never write that Lean checked chemistry (D13).
- **The box is optional.** The text never depends on it.
- **A chapter with nothing to prove has no box** and needs no excuse. Its evidence is data.

## 12. Cross references, history and names

- **A reference uses a label.** `chb` prints the number. A reference to another volume prints its code, as "P2, Section 6.2".
- **A code that mixes the projects** is `chemistry3:O1`, `physics3:Q2` or `math3:N4`. In a chapter write math3: and physics3: codes with no backquotes: `chb` prints them in words.
- **A name and a date only where the source is certain.** Otherwise describe the result without a name.
- **No history myths.** The dream of Kekulé and the lone genius of Lavoisier are told only with their sources and the doubt about them.
- **Each name of a person in the notes has a year and a source.**

## 13. Writing for translation and for the learner who shares

- **English is the source of the Vietnamese text** ([languages.md](languages.md)). No idioms, no word play, no meaning carried by English sentence shape.
- **Fixed words such as "Law" come from the toolchain,** never typed in templates or figures.
- **Give a reason first.** The opening asks a question that you want answered, and the chapter answers it.
- **One new idea in each section.** Each definition comes after the thing that needs it.
- **Mark the hard parts.** Say what a first reading can skip and where to come back.
- **Remind, do not assume.** When a chapter uses an idea from far back, recall it in one sentence with a reference to its home.
- **Invite sharing.** "Talk about it" gives prompts for a partner or a group, and one measurement, picture or demonstration to show others.
