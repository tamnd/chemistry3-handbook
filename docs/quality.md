# Quality

This file gives how Chemistry 3.0 knows that a chapter and a volume are right, safe and good to learn from. It gives the machine checks, the second reading, the list of common faults in chemistry texts, and the definition of done. A check that a program can do is done by `chb check`, by the Go tests or by Lean. The second reading checks the rest. The reasons are in [plan/48-quality.md](plan/48-quality.md).

## 1. The machine checks

`chb check` runs on each pull request. A fault stops the merge. `chb` keeps the rules of Math 3.0 and Physics 3.0 with their codes, and the chemistry checks come on top. A fault can be allowed in one place with a comment `<!-- chb:allow CODE reason -->`, and `chb check --allowed` lists each one. `chb rules` prints every rule with its code and its level (fault, warning, listed or planned).

### What chb checks today

These checks are in chb 0.1.15.

| Check | Codes | What it finds |
| --- | --- | --- |
| Structure | S001 to S015 | A block, a front matter or a Markdown form that is not in [content-format.md](content-format.md); a chapter without its parts; a math command or a character in math that KaTeX or LaTeX does not take |
| Labels and references | R001 to R011 | A label given twice; a reference or a citation to nothing; a figure before the text refers to it; a dash or two hyphens in a printed field of a record of `refs/` |
| Concepts and notation | C001 to C009 | A bold term without an entry in `concepts/`; a concept with two homes; a symbol with two meanings |
| Units and constants | U001 to U008 | Sides of an equation with different dimensions; exp or ln of a quantity with a unit; a constant typed by hand |
| Computed examples | N001 to N008 | A printed result that differs from the result computed from its inputs; a printed ΔH°, ΔS°, ΔG° or K that is not the one of the thermodynamic table; a fault in a table |
| Lean | L001 to L006 | A Lean box without a tie; an incomplete proof at school or undergraduate level |
| Problems | E001 to E007 | A problem without its answer, solution or hint; a `sim=` that names no simulation; a chapter with fewer than two problems that change the view (E007, a warning) |
| Figures | F001 to F010 | A chapter with fewer figures, moving figures or kinds than its level asks for; a program without a kind; a figure without its program; a picture that its program does not draw now, or whose record only is old (a warning); missing alt text; a label that prints too small; a photograph with no record, or with a record that has a fault |
| Style | W001 to W009 | A dash of the wrong kind, or two hyphens in prose; a word of the banned list; a long sentence; a large number of an English page in another form than 14,400, as "14 400" or "1,300" (W009) |
| Budgets | B001, B002 | A chapter or a volume over its page budget: a warning at 10 percent, a fault at 25 percent |
| Translations | I001 to I008 | A translation whose structure differs from its English file |
| Web reader | P001, P002 | A page that the reader cannot make |
| Listings | X001 | A Go listing that is not a copy of its file |
| Science blocks | K001 to K014 | A reaction that does not balance or that names a species without a record; steps of a mechanism that do not add up to the reaction; a law whose evidence does not exist; an experiment without a source; a simulation without a program and a test file; a misconception that nothing settles |
| Safety | H001 to H008 | A home lab without a safety box, or a box that does not say how to throw things away and whom to call; a children's activity with heat, a sharp tool or small parts and no "with an adult"; a thing from the never list; a material that `style/materials.yaml` does not allow; missing pictograms; a file that touches `style/restricted.yaml` without a safety review; an order to the reader outside a lab with a thing that asks for care, as "Put a piece of aluminium into a solution with copper ions" (H008, a warning, only in English) |
| Formulas and equations | Q001 to Q004 | A formula that does not parse; an equation that does not balance in atoms or in charge; a stated oxidation number that is wrong |
| Substances and elements | D001 to D008 | A formula that does not fit the structure of the record; a wrong check digit in a CAS number or an InChIKey; a hazard statement without its pictogram; a name that is missing in one language; an atomic weight that is not the one of `elements.yaml` |
| Structures and mechanisms | M001, M002 | A structure whose electrons, charges or hands do not agree; arrows that do not give the next state of the mechanism |

Some rules in these groups are only planned, as E001 (15 problems in each chapter) and K008 (the test of each simulation passes). The output of `chb rules` marks them.

### The checks that chemistry adds

These are not in `chb` yet. The check of the data folders is a script of this repository, `tools/data_check.py`, and CI runs it. For the others, the last column names the milestone of [plan/49-milestones.md](plan/49-milestones.md) that brings it. Until then the second reader does the check by hand.

| Check | What fails | Milestone |
| --- | --- | --- |
| Species | A species in an equation with no record that is not marked as an intermediate | v0.2.0 |
| Mechanisms | Steps that do not add up to the reaction | v0.2.0 |
| Substances in the text | A name, a formula or a molar mass in the text that does not fit the record of the substance | v0.2.0 |
| Tables | An atomic weight or a thermodynamic value typed by hand | v0.2.0 |
| Atoms in figures | A figure of a reaction that loses atoms | v0.3.0 |
| The figure bar | A chapter or a page under the bar of its level ([writing.md](writing.md), section 10): a warning until the volume is released, then a fault | v0.3.0 |
| Data | A data folder without its script, checksums, licence or citation; an extract over 2 MB; two typings that differ; a `fetch.py --check` that fails | in CI |

GitHub does not check a pull request or a push. The writer runs the checks of the changed volume on a computer before the merge and writes the commit and the result in the pull request. The release of the day runs the full check once.

`scripts/ci.sh` is the script that CI runs: the roadmap checks, the dash check, the Go tests, and `chb check` and `chb check --lang vi --no-web` with the version that `EDITION` pins. In a pull request `chb check` has the option `--changed-since`: a fault that main has too, in a volume that the pull request does not change, is printed as "already on main" and does not make the pull request red. On main and before a release every fault counts. Before a merge, `chb check --merged origin/main` finds what the branch and main break together, as two equal labels. The figures and the books build on a server (D21).

A machine cannot see whether a chapter is clear, whether a picture misleads, or whether a mechanism is the right one. People and careful second readers do that.

### Lean side

chemistry3-lean has its own checks ([lean.md](lean.md)): the build, no `sorry`, the axiom list, the import rules between volumes, and `bookexport`. Its CI runs them on each pull request.

## 2. The second reading

Each chapter has two readings by somebody who did not write it. A reviewer agent can do the first pass. A person reads each first-year chapter, each safety box and each school volume before its minor release.

**As a learner** (one of the readers of [plan/roadmap/levels.md](plan/roadmap/levels.md)):

1. Read the chapter from the start, with no other source. Mark each place where you stop, read twice or lose interest.
2. Look at each picture before its text. Write what you think it says. Compare.
3. Answer the check questions, and do two problems of each kind without looking at the solutions.
4. The next day, tell the main idea in five sentences and draw one picture. If you cannot, the chapter is not done.

**As an expert:**

1. Check each claim of fact against its source, above all mechanisms, history and research.
2. Check each figure as chemistry: geometry, charges, lone pairs, stereochemistry, relative sizes, the counts of particles.
3. Work each example with a pencil. Run the data lab.
4. Read the Lean boxes: do the words say what the statement says?
5. Ask of each rule: where does it fail, and does the text say so?

The expert also checks each lab and each dangerous subject against [writing.md](writing.md), section 6. Each finding is a line in the pull request with the place and a proposal. A finding on the chemistry is fixed before the merge or becomes a `doubt` issue. A finding on safety is fixed before the merge.

## 3. The list of chemistry faults

Both readers look for these faults. Each fault found in a release is added here with its example.

| Fault | Example |
| --- | --- |
| Bond energy backwards | "Energy is stored in the bonds and comes out when they break." Breaking a bond always costs energy |
| Atoms with wishes | "Sodium wants to lose an electron", with no energy that says why; the ionization of a free sodium atom costs 496 kJ/mol |
| The octet rule as the cause | Bonds explained by full shells and not by the energy of electrons and nuclei |
| Hybridization as an event | "Carbon hybridizes, then it bonds", or hybridization used as proof of a shape |
| d orbitals in main group bonding | SF₆ explained by sp³d² as a fact |
| Le Chatelier as magic | The principle used where the reaction quotient gives the answer, or in a case where it fails |
| Equilibrium as a standstill or as equal amounts | "The reaction stops"; "half and half" |
| Rate and equilibrium mixed | "A catalyst gives more product at equilibrium"; "a large K means fast" |
| Standard and actual conditions mixed | The sign of ΔG° used to say which way a real mixture goes |
| Entropy as disorder only | A messy room as the explanation |
| Strong and concentrated mixed | A dilute strong acid called weak |
| pH without its limits | Activity ignored in sea water; "pH is between 0 and 14" |
| Electrons as planets | The Bohr picture as the true atom |
| Resonance as switching | "The molecule jumps between the two forms" |
| An arrow from the proton | A curved arrow that starts at H⁺ |
| Wrong stereochemistry | A wedge lost between two steps; R and S from the wrong order; D and L mixed with d and l |
| A wrong picture of a liquid | Molecules far apart in a liquid; the same few molecules shown as a whole glass |
| A pure substance with impossible properties | One molecule with a colour, a melting point or a boiling point |
| "Chemical-free" | A food or a soap called free of chemicals; "natural" used as "safe" |
| The dose left out | "Toxic" with no amount, no way of exposure and no time |
| A history myth | The dream of Kekulé told as a fact; Lavoisier alone against a world of fools |
| A claim out of date | A retracted or refuted result cited as fact |
| A computed number as a measured one | An energy from a calculation with no method and no error |
| A list with no idea | Ten properties of a group of elements with no reason that joins them |
| An unsafe experiment | A home lab with a material outside the kits, or with a step that is safe only when nothing goes wrong |

Faults that any science text can have also count: a law without evidence, a model used outside its range, two sign conventions in one chapter, a result with six figures from inputs with two, and a simulation that looks right and loses mass.

## 4. Definition of done

**The text of a chapter is done when** the points 1 to 4 and 6 below hold. The writer computes each printed number again, and gets the main result of each section in a second way: a limit, a known case or a published value. The second reader does the same from the printed page. The text does not wait for the simulation, for Lean or for the Vietnamese text.

**A chapter is done when:**

1. all machine checks pass;
2. both readings of section 2 are done, and each mark is fixed or answered in the pull request;
3. each home lab carries its mark, "tested" or "not yet tested by a person", and each reading made by a program carries the word "simulated";
4. each data lab runs from the extract on a clean checkout on a server;
5. the Vietnamese text exists and passes `chb check --lang vi`;
6. the figure bar of its level is met, each figure was looked at as a picture, and no `doubt` or `safety` issue on the chapter is open;
7. its simulation is on main with a green test, and its Lean box is there when the plan has one.

**A volume is done when:**

1. all its chapters are done;
2. every home lab was tested by a person with the listed kit, or was changed to a data lab;
3. it has its front matter (prerequisites, kit list with prices, data sets, constants version, and `state` for graduate and research volumes), its index, its glossary and its solutions appendix;
4. the PDF, the EPUB and the web pages build from one commit on a server;
5. its page count is within budget, or its plan records the new budget and the reason;
6. the release notes list the open questions that the volume leaves and the changes to the roadmap.

## 5. Measures

A command that prints these measures for each chapter and volume is planned. `chb` has no such command today, so the second reader takes them from the text.

| Measure | Target |
| --- | --- |
| Figures | the bar of [writing.md](writing.md), section 10, for the level of the volume |
| Main ideas with a three-views figure | 100 percent up to undergraduate level |
| Problems with a figure | at least one in three |
| Problems that give one view and ask for another | at least two in each chapter |
| Laws with evidence | 100 percent |
| Reactions that balance | 100 percent |
| Home labs tested by a person | 100 percent before a minor release |
| Data labs that run from the extract | 100 percent |
| Simulations with a passing test | 100 percent |
| Problems of each of the five kinds | at least one each, in each chapter |
| Constants from `constants/` | 100 percent |

## 6. The yearly review and errata

- **Once a year,** the graduate and research volumes are read for their "Recent research" parts. Each claim is checked against the literature of the year, and the `state` month moves (D20).
- **Once a year,** the constants of CODATA, the atomic weights of IUPAC and the thermodynamic tables are checked against their latest editions.
- **Once a year,** the safety boxes and the restricted subjects are read again against [plan/52-hazard-policy.md](plan/52-hazard-policy.md).
- **An error report** is an issue with the label `kind/fix`, with the volume, the page and the version. A safety report uses the label `safety` or the private way of `SECURITY.md`, and comes before other work.
- **An erratum on the chemistry** gets a fix in the next patch release and a line in the errata list of the volume.
