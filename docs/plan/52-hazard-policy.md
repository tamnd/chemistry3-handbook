# The hazard policy

Chemistry can hurt people, by accident and by intent. A handbook of all of chemistry must teach about danger, because people who understand it are safer, and because laws, medicine and history cannot be understood without it. It must not become a manual for harm. This file sets the line. It binds all volumes, all repositories, the website, the simulations, the issues and the answers to readers. A change to it needs the author's approval, in its own pull request.

## The aim

A reader of Chemistry 3.0 can recognise a hazard, judge a risk, keep themselves and others safe, and take part in the public debate on dangerous substances. A reader who looks for a way to hurt people finds nothing here that helps.

## What the handbook teaches

- **Hazard and risk:** the pictograms and statements of the GHS, exposure and dose, storage, what must not be mixed and why, first steps in an emergency.
- **Why things explode, burn and poison,** at the level of general textbooks: oxygen balance as an idea, runaway reactions, radical chains, the enzyme that a poison blocks and the medicine that helps.
- **History and law:** the gas war of 1915 to 1918, Bhopal, Seveso, Tokyo in 1995, Beirut in 2020; the Chemical Weapons Convention and the OPCW; the Montreal and Stockholm conventions; the control of medicines.
- **Detection, protection, treatment and destruction,** at the level of published overviews.
- **Accidents as lessons,** from the public reports, with the mistakes and the rules that came from them.

## What the handbook never prints

1. A procedure, a route, conditions, quantities, equipment or a source of materials for **explosives, chemical weapons or their precursors, toxins, or controlled drugs**; and no "improvement" of one: not stability, spread, or a way round detection.
2. A method that makes a **pathogen or a toxin** more dangerous, or that helps somebody to make one. Mirror life and similar questions appear as the public debate.
3. A detail of **enrichment, separation or weapon design** beyond open textbooks on nuclear energy.
4. A **home lab** with a material outside the allowed list.
5. A **way round** the law or a safety system: how to get a controlled precursor, how to avoid a scanner, how to switch off a protection.

The pieces count too. If parts of the answer stand in several places, a hint in a problem, a row in a table, a figure, a data set, a reference with a page number, then the whole is what the reader gets, and the whole is what this policy judges.

Section 50 of Chemical Abstracts, propellants and explosives, has a graduate home in the volumes on safety and on thermochemistry as hazard science, and has no research volume. roadmap/coverage.md gives the exception.

## How the difficult subjects are written

| Subject | What the text does | What it leaves out |
| --- | --- | --- |
| Nerve agents | Acetylcholinesterase, symptoms, atropine and oximes as medicines, the convention, detection | Structures of agents with routes; precursors by name with their use; stability and spread |
| Explosives | Why nitrogen gas as a product gives energy; the history of dynamite and of the fertiliser accidents; how scanners work | Mixtures, sensitivities as a guide, preparation, initiation |
| Opioids, stimulants | Receptor pharmacology, medicine, dependence, treatment, the history of the synthesis of morphine as strategy | Working routes, reagents that replace controlled ones, new analogues |
| Toxins from life | What the target is, how doctors treat it, how it became a medicine or a tool | Production, purification, delivery |
| Total synthesis | The strategy and its logic, with the key steps from the literature | A working procedure; for a target on a control list, the route |
| Machine learning for molecules | The published warning that a model can be turned to harmful targets (Urbina and co-workers, *Nature Machine Intelligence*, 2022) and the debate that followed | Settings, data sets or outputs that would repeat it |
| Reactive hazards in the laboratory | Classes that need care (azides, peroxides, perchlorates, organolithiums), with accident reports | Recipes that use the hazard on purpose |

## The review

1. `style/restricted.yaml` in the handbook has the list of substance classes and trigger words. The list names classes, not a guide of what is dangerous and why. A text, figure, data set or simulation that touches it fails the check until the pull request has the label `safety` and the review below.
2. The review has two questions. Would a person who wants to do harm learn a step here that a general textbook does not give? Does the learner need this detail to understand the idea? If the first answer is yes, the detail goes out, whatever the second one is.
3. When the reviewer is not sure, the detail stays out, and the author decides.
4. Writers, agents too, follow this policy from the first draft. A draft that breaks it is not kept in a branch, an issue or a log.
5. An issue or a message that asks for forbidden detail gets a short, polite no, and is closed.

## Home labs

41-experiments.md has the kits and the rules. In short: only materials of the kits, glasses on, no flame beyond a candle with an adult, no closed vessels with gas, no strong acids or bases, never two cleaning products together, and a plan for the waste. A lab that is safe only when everything goes right is not safe enough. The question is what happens when a twelve-year-old does the steps in the wrong order.

## When something is wrong

A safety report is an issue with the label `safety` or a private report as `SECURITY.md` describes. It comes before all other work. The text is changed the same day, a new release goes out, and the old files of the release are replaced or removed when they could hurt somebody.
