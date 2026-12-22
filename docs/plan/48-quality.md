# Quality

This file gives how Chemistry 3.0 makes sure that each volume is right, safe and good to learn from: the checks that a machine runs, the second reading, the list of chemistry faults, and the definition of done.

## The checks that a machine runs

`chb check` runs on each pull request. A failed check stops the merge, apart from the budget and the figure bar, which warn until the release of the volume.

| Check | What fails |
| --- | --- |
| Format | A block, label, reference or citation that is not in the content format; a label with the prefix of another chapter |
| Concepts | A bold term without a record; a concept or a substance with two homes |
| Equations | A reaction that does not balance in atoms or charge; a species with no record that is not marked as an intermediate |
| Mechanisms | A step that loses atoms, charge or electrons; arrows that do not give the drawn product; steps that do not add up to the reaction |
| Substances | A name, formula, structure, InChIKey or molar mass that does not fit the record |
| Units | An equation whose sides have different dimensions; a logarithm of a quantity with a unit |
| Constants and tables | A constant, an atomic weight or a thermodynamic value typed by hand |
| Examples | A printed result that differs from the computed one |
| Figures | A figure without a program or a photograph record; a reaction figure that loses atoms; missing alt text; a label below the smallest size |
| Figure bar | A chapter or a page under the bar of its level (roadmap/levels.md) |
| Data | A folder without script, checksums, licence or citation; an extract over 2 MB |
| Simulations | A simulation without a passing test |
| Lean | A box without a tie; `sorry` or a new axiom in a tied statement |
| Safety | A lab without a safety box; a home lab with a material that `materials.yaml` does not allow; a school activity with heat without "with an adult"; a restricted substance or a trigger word without the safety review |
| Style | A dash of the wrong kind; a banned word; a paragraph that is not one line; a sentence over the limit of the level; a word that the level has not met |
| Budget | Over the page budget by 25 percent (a warning at 10) |
| Languages | A translation with another structure |
| Roadmap | The checks of roadmap/README.md |

The machine cannot see whether a chapter is clear, whether a picture misleads, or whether a mechanism is the right one. People and careful second readers do that.

## The second reading

Each chapter has two readings by somebody who did not write it. In the first phases a reviewer agent can do the first pass. A person reads each first-year chapter, each safety box and each school volume before its minor release.

**As a learner** (one of the three readers of roadmap/levels.md):

1. Read the chapter from the start, with no other source. Mark each place where you stop, read twice, or lose interest.
2. Look at each picture before its text. Write what you think it says. Compare.
3. Answer the check questions, and do two problems of each kind without looking.
4. The next day, tell the main idea in five sentences and draw one picture. If you cannot, the chapter is not done.

**As an expert:**

1. Check each claim of fact against its source, above all mechanisms, history and research.
2. Check each figure as chemistry: geometry, charges, lone pairs, stereochemistry, relative sizes, the counts of particles.
3. Work each example with a pencil. Run the data lab.
4. Read the Lean boxes: do the words say what the statement says?
5. Ask of each rule: where does it fail, and does the text say so?

The second reader writes marks in the pull request. Each mark is fixed or answered.

## The list of chemistry faults

Both readers look for these. Each fault found in a release is added with its example.

| Fault | Example |
| --- | --- |
| Bond energy backwards | "Energy is stored in the bonds and comes out when they break". Breaking a bond always costs energy |
| Atoms with wishes | "Sodium wants to lose an electron", with no energy that says why; the ionization of a free sodium atom costs 496 kJ/mol |
| The octet rule as the cause | Bonds explained by full shells and not by the energy of electrons and nuclei |
| Hybridization as an event | "Carbon hybridizes, then it bonds", or hybridization used as proof of a shape |
| d orbitals in main group bonding | SF₆ explained by sp³d² as a fact |
| Le Chatelier as magic | The principle used where the reaction quotient gives the answer, or for a case where it fails |
| Equilibrium as standstill or as equal amounts | "The reaction stops"; "half and half" |
| Rate and equilibrium mixed | "A catalyst gives more product at equilibrium"; "a large K means fast" |
| Standard and actual conditions mixed | The sign of ΔG° used to say which way a real mixture goes |
| Entropy as disorder only | A messy room as the explanation |
| Strong and concentrated mixed | A dilute strong acid called weak |
| pH without its limits | Activity ignored in sea water; "pH is between 0 and 14" |
| Electrons as planets | The Bohr picture as the true atom |
| Resonance as switching | "The molecule jumps between the two forms" |
| Arrow from the proton | A curved arrow that starts at H⁺ |
| Wrong stereochemistry | A wedge lost between two steps; R and S from the wrong order; D and L mixed with d and l |
| A wrong picture of a liquid | Molecules far apart in a liquid; the same few molecules in a glass |
| A pure substance with impossible properties | Gold atoms that are golden, hot atoms that are larger |
| "Chemical-free", "natural is safe" | An advertisement taken over as chemistry |
| Dose left out | "X is toxic" with no amount |
| A historic myth | Kekulé's dream told as a proved event; Lavoisier alone; the discoverers left out |
| A claim out of date | A retracted superconductor, a yield nobody could reproduce |
| Computed numbers as measured ones | A calculated barrier with no method and no error |
| A list with no idea | Ten reactions of alcohols with nothing that joins them |
| An unsafe experiment | Any lab outside the allowed list; "add water to acid" |

## Definition of done

**A chapter is done when:**

1. all machine checks pass, and the figure bar of the level is met;
2. each figure was looked at, in both languages, at print size and on a phone;
3. both readings are done and each mark is fixed or answered;
4. each home lab has its mark, "tested" or "not yet tested by a person" (41-experiments.md), and each data lab runs from the extract on a clean checkout on a server;
5. the Vietnamese text is in the same pull request and passes the checks;
6. no `doubt` or `safety` issue on the chapter is open.

**A volume is done when:**

1. all its chapters are done;
2. it has its front matter (why read it, how to use it, are you ready, the kit, the constants and tables with their versions, how the book was made and who read it, `state` where needed), its index, glossary, solutions and "where to go next";
3. a person read it as a learner from the first page to the last, and a chemist read it as an expert;
4. every home lab is tested by a person;
5. PDF, EPUB and web pages build from one commit in both languages;
6. the pages are in budget, or the plan gives the new budget and the reason.

A patch release does not wait for this. It gives readers the finished chapters of volumes in progress, and says what has not been read yet by a person.

## Measures

`chb stats` prints for each chapter and volume: pages, words, figures by kind, moving figures, problems by kind and stars, labs tested, data labs, simulations, Lean boxes, mean sentence length, open doubts, and how many people have read it.

## The yearly review and corrections

Once a year the graduate and research volumes are read for their recent research, and `state` moves. Constants, atomic weights and hazard statements are compared with their sources. A report of an error is an issue with the volume, the page and the version. A safety report comes before all other work: the fix and a new release go out the same day, and the release notes say what was wrong.
