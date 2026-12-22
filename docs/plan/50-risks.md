# Risks

This file lists the risks to Chemistry 3.0, the sign that shows each one, and the response. The list is read at the end of each phase.

| # | Risk | Likely | Harm | The sign | The response |
| --- | --- | --- | --- | --- | --- |
| R1 | The size: 248 volumes and about 99,200 pages | High | High | The pilot takes more than twice its planned time | The most used volumes come first, so the handbook is useful long before it is complete. The plan is cut by paths and by merging research volumes, never by quality |
| R2 | The books read as made by a machine: correct, flat, all alike | High | High | Readers stop; every chapter opens in the same way; three examples where one good one would do | The test of a chapter (40-the-chapter.md), the reading by five people of the sample chapter, one named editor for the voice of each volume, a different story for each chapter, and the right of the second reader to send a correct chapter back because it is dull |
| R3 | A picture that is wrong | High | High | A structure with a lost charge or a wrong wedge is found after release | Structures from records; atoms counted; mechanisms checked; each figure looked at by an eye |
| R4 | Too few pictures because each takes hours | Medium | High | Chapters wait for figures; the bar is missed | The figure library before the first chapter; figure writers beside text writers; figures from data |
| R5 | Somebody is hurt in a home lab | Low | Very high | A report; a near miss of a test reader | The allowed list, the safety review, tests by people, the question "what if the steps are in the wrong order" |
| R6 | The handbook helps somebody do harm | Low | Very high | A text that gives more than a general textbook does | 52-hazard-policy.md, the restricted list, the review, and the rule that doubt means out |
| R7 | Chemistry that is wrong and looks right | Medium | High | Faults of the list in 48-quality.md after release | Checks of equations, substances, numbers; sources for mechanisms; the expert reading; the growing fault list |
| R8 | Research volumes out of date | High | Medium | A claim fails within a year | The `state` month; the yearly review; claims with date and source; disputed results named as disputed |
| R9 | Lean gives little in much of chemistry | High | Low | Most chapters of O, B and E have no box | Lean only where mathematics is; no excuses in the text; evidence is data (43-lean.md) |
| R10 | Data that may not be copied | High | Medium | A source forbids reuse, as the terms of some spectral and crystal databases do | The licence is read first; open sources first; links in place of copies; values typed from the original papers |
| R11 | Too hard for a self-learner | Medium | High | The site or the readers show where people stop | "Are you ready?", placement questions, paths, hard parts marked, the school track |
| R12 | Vietnamese falls behind, or mixes two styles of names | Medium | Medium | Volumes in English only; natri and sodium in one chapter | A volume is not complete without its Vietnamese text; both names in each record; a check for the style |
| R13 | Writers get in each other's way | Medium | Medium | Merge conflicts each day; chapters wait | D22: split registries, change note files, label prefixes, the volume plan first |
| R14 | Small faults eat the time of new chapters | High | High | A week with many fixes and no new chapter; no release for days | Small faults are gathered and fixed once a week; releases go out each day with what is ready |
| R15 | Home labs are never tested by a person | High | Medium | Volumes full of "not yet tested" | The mark is honest; readers are asked to test, with a simple form; a minor release needs the tests |
| R16 | Server capacity shared by three projects | High | Medium | Builds wait for each other | The projects take turns on server3; only changed books are built; small jobs on server1 |
| R17 | The Mac has little disk | High | Low | A clone or a build fails | No builds or caches on the Mac; one checkout with worktrees |
| R18 | The three toolchains drift apart | Medium | Medium | A fix in `phb` that `chb` needs is not ported for a month | `docs/ports.md`; a port is its own pull request |
| R19 | Overlap with Physics 3.0 and Math 3.0 | Medium | Medium | Thermodynamics or quantum mechanics is taught twice with other symbols | D5; the fields `math3` and `phys3`; a table of symbols that differ (work done on the system, U and E, A and F) in P3 and Q1 |
| R20 | A field left out | Low | Medium | A reader asks for a field with no volume | roadmap/coverage.md and its check; the rules for growing the map |

## Risks that the project accepts

1. Research volumes will be a little out of date on the day they come out. The date on them says how much.
2. Smell, touch and the skill of the hand cannot be learned from a page. The books say so.
3. Most of the text is written with AI agents under one author. The books say so in the front matter, with what was checked by a program, what was read by a person, and what was not.
