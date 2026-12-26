# 01. Research: chemistry texts, tools and the state of chemistry in December 2026

This file is the factual base of the Chemistry 3.0 spec. It records what exists in December 2026, so that the plan stands on facts and not on memory. A writer reads the sections that touch the volume, and checks a dated fact again before print.

| Sections | Subject | Who needs it |
| --- | --- | --- |
| 1 to 6 | Open texts, how people learn chemistry, curricula, taxonomies, Vietnamese names, images | Writers of every chapter, the school shelf, the translators |
| 7 to 10 | Proof assistants, data and their licences, drawing tools, accessible notation | Lean writers, the makers of `chb`, figures and simulations |
| 11 to 20 | What chemistry found, decided and got wrong from 2020 to December 2026 | Writers of graduate and research volumes, and of every "In the world" page |
| 21 | What all this changes in the plan | The maintainers |

Research date: 22 December 2026. The web search tool reached its limit during the work, so most checks used direct reading of official pages and of the interfaces of GitHub, arXiv and Crossref. Papers were checked through their DOI records, and through abstracts where one was open, not through the full text, unless the text says so. A secondary source, such as an encyclopedia page or a trade site, is named as one. A claim that we could not check is in the list "Not confirmed in this section" at the end of its section. Such a claim does not enter a book until somebody finds a primary source.

## 1. Existing open chemistry texts and sites

### What exists

| Text or site | Level and size | Licence | What it does well |
|---|---|---|---|
| OpenStax, *Chemistry 2e* (2019, with later corrections) | First-year university, two semesters | CC BY-NC-SA 4.0 | Standard order of topics, worked examples with a "check your learning" step, many exercises with public answers to the odd numbers |
| OpenStax, *Chemistry: Atoms First 2e* (2019) | The same content, atoms and bonding first | CC BY-NC-SA 4.0 | A tested second order for the same material |
| OpenStax, *Chemistry* (2015) and *Atoms First* (2016), first editions, retired | First-year university | CC BY 4.0 | Older, but with the freer licence |
| McMurry, *Organic Chemistry: A Tenth Edition* (OpenStax, 2023) | Two semesters of organic chemistry | CC BY-NC-SA 4.0 | A long-used commercial text made free, mechanism problems grouped at chapter ends, summaries of reactions, an open student solutions manual |
| OpenStax, *Química 2ed* and *Química: Comenzando con los átomos 2ed* (2022) | The first-year books in Spanish | not stated in the catalogue record | Shows that a full translation of an open text is possible |
| LibreTexts Chemistry | School to graduate; 17 libraries and more than 2,000 textbooks over all subjects | differs by book and by page | The widest collection; Jupyter notebooks, 3D structures and a homework system |
| Harvey, *Analytical Chemistry 2.1* | Undergraduate | CC BY-NC-SA 4.0 | The standard open analytical text, with data and figures |
| Soderberg, *Organic Chemistry with a Biological Emphasis* I and II (2016) | Undergraduate | CC BY-NC-SA | Organic mechanisms taught with enzymes |
| *Organic Chemistry Laboratory Techniques* (2016) | Undergraduate laboratory | CC BY-NC-ND | Photographs of each step of the common techniques |
| *Chemistry of Cooking* (2016) | Vocational and general | CC BY-NC-SA | Close to our volume E3 at a lower level |
| MIT OpenCourseWare, for example 5.111SC (2014) | Undergraduate | CC BY-NC-SA 4.0 | Full lecture videos, notes and examinations |
| Chemguide (Jim Clark) | UK A level | Free to use with credit when nobody gains money; not a Creative Commons licence | Patient explanations of mechanisms and of examination questions |
| CK-12 FlexBooks | School | its own licence | School texts that a teacher can rearrange |
| Khan Academy | School and first year | not confirmed | Video and practice |
| PhET simulations | School and first year | not confirmed | Interactive models with a research record |
| Pearson Channels (the former Clutch Prep) | First and second year | commercial | Thousands of short videos by textbook chapter |

LibreTexts began in 2008 at the University of California, Davis, as the ChemWiki of Delmar Larsen. The licence is a property of the page, and some index pages say that they are "shared under a not declared license". A script must therefore read the licence of each page before we take a line or a figure from it.

McMurry gave the tenth edition of his book free of charge in memory of his son Peter, who died of cystic fibrosis. The OpenStax name, logo and covers are not part of the licence, and a copy must carry the notice "Access for free at" with the address of the book.

### Vietnamese texts

The three textbook series for the programme of 2018 (*Kết nối tri thức với cuộc sống*, *Chân trời sáng tạo*, *Cánh Diều*) are commercial books with all rights reserved. Decision 3588/QĐ-BGDĐT of 26 December 2025 chose *Kết nối tri thức với cuộc sống* as the one national set from the school year 2026 to 2027, with free textbooks for all pupils as the aim for 2030. Free to read is not open to reuse. We found no Vietnamese chemistry series with an open licence, at school or at university level. In English our books join a crowded shelf; in Vietnamese the shelf is empty.

### Gaps that the open texts leave

1. **Before age 14 and after the third year there is little.** The open books crowd into the first two university years. No open series runs from the first school years to research.
2. **Still pictures.** The reader cannot turn a molecule or change a rate constant inside the text.
3. **Experiments are apart from the text,** in a manual that needs a laboratory.
4. **The evidence is thin.** The books state results and seldom show the data behind them.
5. **No tests.** Equations, structures and numbers have errata pages instead of a build that checks them.

### What we may reuse

Our text has the licence CC BY-NC-SA 4.0. The rules of Creative Commons then give this table.

| Licence of the source | May we adapt it into our text? | May we show it unchanged, with its own licence beside it? |
|---|---|---|
| Public domain, CC0 | yes | yes |
| CC BY, CC BY-NC | yes, with credit | yes |
| CC BY-NC-SA 4.0 | yes, with credit; the result stays BY-NC-SA | yes |
| CC BY-SA (Wikipedia, many Commons photographs) | **no**: an adaptation must stay BY-SA, and BY-NC-SA is not compatible | yes, as a separate item in a collection |
| CC BY-ND, CC BY-NC-ND | no | yes, unchanged |
| All rights reserved, or not stated | no | link only |

A Commons photograph under CC BY-SA can stand in a chapter as a separate picture with its own credit and licence. Once we label or redraw it, the new picture is an adaptation and must go out under CC BY-SA as a file of its own.

### What this means for our books

- Do not use a book of OpenStax as a source: the publisher does not allow its books to be put into AI systems (rule of December 2026). Harvey can be a source of exercises, data tables and figures at the undergraduate level, with credit. Do not copy their order of topics; our order comes from the prerequisites.
- Keep `licence`, `source`, `changed` and `date read` as fields for each borrowed item, and let the check fail when one is missing or when a CC BY-SA item is marked as changed without its own licence file.
- Link to MIT OCW, Khan Academy, PhET and Chemguide at the end of a chapter; do not embed them.

### Sources

- OpenStax catalogue (titles, dates, licences, states): https://openstax.org/apps/cms/api/v2/pages/?type=books.Book
- *Chemistry 2e*, preface: https://openstax.org/books/chemistry-2e/pages/preface
- *Organic Chemistry*, preface: https://openstax.org/books/organic-chemistry/pages/dedication-and-preface
- LibreTexts: https://www.libretexts.org/ , https://chem.libretexts.org/ , https://en.wikipedia.org/wiki/LibreTexts
- Open Textbook Library, chemistry: https://open.umn.edu/opentextbooks/subjects/chemistry
- MIT OCW terms: https://ocw.mit.edu/pages/privacy-and-terms-of-use/ ; course 5.111SC: https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/
- Chemguide, "Copying from this site": https://www.chemguide.co.uk/about.html
- CK-12 (history of its licence): https://en.wikipedia.org/wiki/CK-12_Foundation
- Pearson Channels: https://www.pearson.com/channels/general-chemistry
- National textbook set of Vietnam: https://baochinhphu.vn/ket-noi-tri-thuc-voi-cuoc-song-la-sach-giao-khoa-thong-nhat-toan-quoc-tu-nam-hoc-20262027-10225122622052997.htm
- Creative Commons rules for adaptations and collections: https://creativecommons.org/faq/

### Not confirmed in this section

- The licences of CK-12, Khan Academy and the PhET simulations. Their pages block automated reading or load by script. Treat all three as "link only" until a person reads the terms.
- That Pearson Channels is the former Clutch Prep: the page of Pearson does not say so.
- The licence of the two Spanish OpenStax books: the field is empty in the catalogue.
- The preface of *Organic Chemistry* gives CC BY-NC-SA 4.0 as the licence, but one attribution line in it says CC BY 4.0. Follow the stricter one.
- The column "What it does well" and the list of gaps are our judgement, not measured results.
- The absence of an open Vietnamese series rests on a limited search.

## 2. Chemistry education research that must shape the design

An effect size (d or g) of 0.5 means that the average learner in the new course scores half a standard deviation above the average learner in the old one. Most studies here compare courses, not books, so each number shows a direction for a book and not a promise.

### The triangle and the many ways to draw a thing

In 1991 Alex Johnstone described why chemistry is hard: the expert moves between what we see, what we picture at the scale of particles and what we write in symbols, often inside one sentence, and the learner has to hold all three at once. This is the root of decision D7. Two later papers warn about careless use. Talanquer (2010) shows that the triplet has been read in several ways that conflict. Taber (2013) adds that the symbols are not a third world beside the other two: a formula such as H₂O can stand for the substance or for the molecule, and the text must say which.

Kozma and Russell (1997) gave experts and students sets of videos, graphs, animations and equations to sort. Experts grouped them by the concept, across media. Students grouped them by what they looked like. So this skill must be taught, not assumed.

Particle drawings also test understanding better than calculations do. Nurrenbern and Pickering (1987) found that students who can solve gas and stoichiometry problems often cannot pick the right particle picture for the same situation. Gabel, Samuel and Hunn (1987) found the same weakness in future teachers. Sanger, Phelps and Fienhold (2000) showed an animation of a can that is crushed by the air. Students who saw it gave fewer answers built on a remembered formula and more about particles and condensation.

Making a picture teaches more than looking at one, on one condition. Chang, Quintana and Krajcik (2009 online) assigned eight classes with 271 seventh-grade pupils at random to three ways of using a flipbook tool. The pupils who designed animations, interpreted them and judged those of others learned most. Designing without judging had no sure advantage over watching. Wu, Krajcik and Soloway (2001) report a gain of 2.68 standard deviations over six weeks with a tool that shows linked representations, but this is a before and after comparison with 71 pupils and no control group.

### Misconceptions

Learners do not arrive empty. Nakhleh (1992) reviewed why students fail to learn chemistry and put the particle model at the centre. Mulford and Robinson (2002) built the Chemical Concepts Inventory for first-year students and found only modest gains after a semester of ordinary teaching: many wrong ideas survived. Later inventories (2017, 2020, 2021) find such ideas still in place. Arjoon, Xu and Lewis (2013) warn that many published tests in chemistry education report incomplete evidence that they measure what they claim.

| Idea to meet in the text | Evidence | Where |
|---|---|---|
| "Bonds store energy, and breaking them releases it" | Boo (1998), 48 pupils in grade 12; Galley (2004), over 80% of a class named bond breaking as the source of the heat of combustion, and many traced it to biology lessons | S17, P2, B1, B2 |
| "Atoms want a full shell" | Taber's work on the octet as an explanation | S14, P1 |
| "At equilibrium the reaction has stopped" | among the usual ideas in the reviews; the NGSS core idea calls equilibrium "dynamic" | S18, P2, P3 |
| "Matter is continuous, and particles share the properties of the substance" (soft wax has soft molecules) | Gabel (1987), Nakhleh (1992), Barke (2009) | S2, S7, S8 |
| "A gas weighs nothing; burned things vanish" | Mulford and Robinson (2002), Barke (2009) | S4, S9 |
| "Salt consists of NaCl molecules" | Barke (2009), Taber | S14, S20 |

Galley's paper holds good news for authors: when the confusion was named early and in plain words, the errors dropped sharply. So the warning belongs where the idea comes up. The phrase "ATP has high-energy bonds" in B1 can undo the work of S17.

### Active learning and POGIL

| Study | What was compared | Result |
|---|---|---|
| Freeman and others (2014) | Active learning against lectures, 225 studies in science, engineering and mathematics | examinations +0.47 SD; odds ratio of failing under lectures 1.95 |
| Rahman and Lewis (2020) | Evidence-based teaching in chemistry, 99 studies | weighted effect between 0.29 and 0.62 by the measure used; no firm ranking of the methods |
| Warfa (2016) | Cooperative learning in chemistry, 25 studies, 3,985 learners | mean 0.68; 0.38 for studies in the United States |
| Apugliese and Lewis (2017) | The same field, by study design | robust, but no evidence of a gain on cumulative examinations |
| Walker and Warfa (2017) | POGIL against lectures, 21 studies, 7,876 learners | g = 0.29 (95% interval 0.15 to 0.43); chemistry alone 0.22 (−0.02 to 0.41); odds ratio of passing 2.02 |

POGIL (Process Oriented Guided Inquiry Learning) gives a group a "model", which is a table, a graph or a set of drawings, and a chain of questions that lead from what they see to the concept and then to its use. POGIL helps more learners pass, while its effect on chemistry scores alone could still be zero. For a book the useful part is the order: data first, then questions, then the name of the idea.

### Molecules in three dimensions

The result that should change our plan most is that of Casselman, Eichler and Atit (2021). Students learned stereochemistry with physical models, with virtual models on a screen, or without either. The physical models won. The virtual ones were no better than no training. The gain carried over to reaction mechanisms, and the spatial skill of the student made no difference to it. One study does not close the question, but we must not count on a 3D viewer alone. Harle and Towns (2011) review the wider link between spatial ability and chemistry.

### Worked examples and cognitive load

The physics research (../2148-physics/01-research-2026.md) gives the general findings with sources: worked examples beat unaided problems for novices, the advantage turns round for experts, and spaced tests keep knowledge alive. McLaren and others (2016) compared the efficiency of worked examples, erroneous examples, tutored problems and plain problems on a computer. Evans, Yaron and Leinhardt (2008) assigned new university students at random to a multimedia course or a plain text on stoichiometry. The multimedia course won by a small margin, and the amount of work in its virtual laboratory predicted the score better than earlier knowledge did.

### Curved arrows in organic chemistry

Organic chemists draw mechanisms with arrows for electron pairs. Bhattacharyya and Bodner (2005) asked graduate students to propose mechanisms. The title quotes one of them: "It Gets Me to the Product". Grove, Cooper and Rush (2012) found that many students skip mechanisms when they may, or draw the arrows after they know the product, as decoration. Grove, Cooper and Cox (2012) found that using a mechanism helps, but on transfer problems only: on familiar ones memory does as well. Cooper, Kouyoumdjian and Underwood (2016) found that students who explain *why* an acid-base reaction happens also draw better arrows, and that the wording of the question decides whether they explain at all. Cooper and others (2010) found that even the step before, the Lewis structure, is hard, and that many students do not see what the skill is for.

The University of Ottawa turned the order of the course round (Flynn and Ogilvie, 2015): first the language of arrows with no reactions to learn, then reactions in the order of their mechanisms. Galloway, Stoyanovich and Flynn (2017) interviewed 29 of these students on how they read the symbols.

### Laboratories at home

Home experiments are older than the pandemic. Reeves and Kimbrough (2004) ran a course with materials from the grocery and the hardware shop. Casanova and others (2006) report that students of a kitchen laboratory course did better in the common final examination and in a practical test than students on campus. Those students chose the course themselves, so the comparison is weak, but it speaks against the fear that home work ruins practical skill.

In the pandemic Chans and others (2022) collected first-year experiments with materials of daily use, and at least 68% of the students reached the highest level of the course scale. In Thailand, Yeerum and others (2022) posted a set for the colour analysis of iron with harmless reagents; the aims were met, and students who worked alone scored higher than groups. Nadi and Oğuz Ünver (2026) describe seven weeks of kitchen chemistry with 24 pupils in grades 5 to 7. None of the three has a control group. Agustian and Seery (2017) and Seery, Agustian and Zhang (2018) give design rules: each new challenge rests on earlier practice, background comes before the laboratory, and step instructions come at the moment of use.

### What this means for our books

- **Say which corner you are in.** Each symbol at first use has a caption that says "this drawing shows molecules" or "this formula names the substance".
- **Ask for a particle drawing before the calculation** in S7 to S18 and P1 and P2, and have the reader judge two or three given drawings, one of them wrong. The study of Chang supports the judging, not the drawing alone.
- **The `misconception` box stands where the idea arises,** not only at the end. The table above is a start; F14 owns the full list, and B1 must repeat the point about bonds and energy.
- **Data first.** Open a concept with a table, a graph or a picture and three questions, then name the idea. This fits POGIL and works for one reader or a group.
- **Give each stereochemistry lesson a "build it" step** with clay and toothpicks or a model kit, before the viewer on the screen. Put this into the figure bar of O1, O6 and I2 and into S21.
- **Keep the arrow chapter before the reactions,** as S21 and O1 already plan it, with proton transfers as practice. Ask "why" in the exercises, and include problems where memory fails.
- **Home labs are a full part of the course**, with one measured number, a prediction and one choice that the reader makes.

### Sources

- Johnstone 1991, "Why is science difficult to learn? Things are seldom what they seem": https://doi.org/10.1111/j.1365-2729.1991.tb00230.x
- Talanquer, "Macro, Submicro, and Symbolic": https://doi.org/10.1080/09500690903386435 ; Taber 2013, "Revisiting the chemistry triplet": https://doi.org/10.1039/c3rp00012e
- Kozma and Russell 1997: https://doi.org/10.1002/(SICI)1098-2736(199711)34:9%3C949::AID-TEA7%3E3.0.CO;2-U ; Wu, Krajcik and Soloway 2001: https://doi.org/10.1002/tea.1033
- Nurrenbern and Pickering 1987: https://doi.org/10.1021/ed064p508 ; Gabel, Samuel and Hunn 1987: https://doi.org/10.1021/ed064p695
- Sanger, Phelps and Fienhold 2000: https://doi.org/10.1021/ed077p1517 ; Chang, Quintana and Krajcik: https://doi.org/10.1002/sce.20352
- Nakhleh 1992: https://doi.org/10.1021/ed069p191 ; Mulford and Robinson 2002: https://doi.org/10.1021/ed079p739 ; Barke, Hazari and Yitbarek, *Misconceptions in Chemistry*: https://doi.org/10.1007/978-3-540-70989-3
- Inventories: https://doi.org/10.31129/lumat.5.1.115 ; https://doi.org/10.5617/nordina.7014 ; https://doi.org/10.29333/iji.2021.14346a ; test quality, Arjoon, Xu and Lewis 2013: https://doi.org/10.1021/ed3002013
- Boo 1998: https://doi.org/10.1002/(sici)1098-2736(199805)35:5%3C569::aid-tea6%3E3.0.co;2-n ; Galley 2004: https://doi.org/10.1021/ed081p523
- Freeman and others 2014: https://doi.org/10.1073/pnas.1319030111 ; Rahman and Lewis: https://doi.org/10.1002/tea.21610 ; Warfa: https://doi.org/10.1021/acs.jchemed.5b00608 ; Apugliese and Lewis: https://doi.org/10.1039/c6rp00195e
- Walker and Warfa 2017 (full text read): https://pmc.ncbi.nlm.nih.gov/articles/PMC5638339/
- Casselman, Eichler and Atit 2021: https://doi.org/10.1002/sce.21675 ; Harle and Towns: https://doi.org/10.1021/ed900003n
- McLaren and others 2016: https://doi.org/10.1016/j.chb.2015.08.038 ; Evans, Yaron and Leinhardt 2008: https://doi.org/10.1039/b812409b
- Arrows: https://doi.org/10.1021/ed082p1402 ; https://doi.org/10.1021/ed2003934 ; https://doi.org/10.1021/ed200394d ; https://doi.org/10.1021/ed500284d ; https://doi.org/10.1039/c6rp00231e ; https://doi.org/10.1021/acs.jchemed.6b00417 ; https://doi.org/10.1021/ed900004y
- Home laboratories: https://doi.org/10.24059/olj.v8i3.1820 ; https://doi.org/10.1021/ed083p501 ; https://doi.org/10.3390/su14052539 ; https://doi.org/10.3390/su14063314 ; https://doi.org/10.1021/acs.jchemed.6c00088
- Laboratory learning: https://doi.org/10.1002/ijch.201800093 ; https://doi.org/10.1039/c7rp00140a

### Not confirmed in this section

- McLaren and others: the record has no abstract. The usual report, that worked examples gave equal learning in much less time, needs the paper.
- Taber, *Chemical Misconceptions: Prevention, Diagnosis and Cure* (Royal Society of Chemistry, 2002), was not opened. The octet and the "NaCl molecule" rows rest on general knowledge of this work and on the title of Barke's book, whose chapters were not read.
- The exact items behind the rows "a gas weighs nothing" and "at equilibrium the reaction has stopped". Check each against the inventory before F14 prints it.
- The home laboratory studies give no effect sizes with a control group. We found no such number.

## 3. Curricula and degree guidelines

### School

| System | Structure | What it asks for |
|---|---|---|
| NGSS, United States (2013) | High school chemistry inside physical science, HS-PS1 | Few topics, each a performance: explain reactions by outer electrons, model bond energies, reason about rates, shift an equilibrium, conserve atoms with numbers |
| GDPT 2018, Vietnam | Grades 6 to 9 inside Khoa học tự nhiên; grades 10 to 12 Hoá học as an elective, 70 periods a year and 35 more for special topics | Three competences: chemical knowledge, inquiry, use in life |
| GCSE, England (AQA 8462) | Ten subject areas from atomic structure to using resources, plus key ideas | Particle model, quantitative chemistry, analysis, atmosphere and resources |
| A level, England (AQA 7405) | Physical, inorganic, organic; twelve required practicals | At least 15% of the marks on practical skills, and a separate practical pass |
| IB Diploma (first teaching 2023, first examinations 2025) | Two halves, Structure 1 to 3 and Reactivity 1 to 3 | Reactions sorted by what moves: protons, electrons, single electrons, electron pairs |
| AP, United States | Nine units | Largest weights: properties of substances and mixtures 18 to 22%, acids and bases 11 to 15%, each other unit 7 to 9% |
| IChO | A practical examination of 5 hours (40 points) and a theory one of 5 hours (60 points) | Two syllabuses with three levels of difficulty; level 3 topics must appear in the preparatory problems |

Three remarks matter for the S shelf. First, the NGSS core idea says that a stable molecule has less energy than its separated atoms and that "one must provide at least this energy in order to take the molecule apart". This sentence answers the bond energy misconception of section 2. Second, the IB sorts reactions by mechanism from the age of 16, which agrees with the Ottawa order. Third, NGSS leaves out much that the others require, such as organic families, so the union of the systems sets the size of the shelf.

### The Vietnamese programme in detail

| Grade | Core | Special topics (chuyên đề) |
|---|---|---|
| 10 | Atomic structure, periodic table, bonding, redox, energy, rate, group VIIA | Foundations of chemistry; prevention of fire and explosion; practice with computers |
| 11 | Equilibrium, nitrogen and sulfur, general organic chemistry, hydrocarbons, halogen compounds, alcohols and phenols, carbonyl compounds and acids | Fertilisers; practical organic chemistry; petroleum and refining |
| 12 | Esters and lipids, carbohydrates, nitrogen compounds, polymers, cells and electrolysis, metals, groups IA and IIA, first transition series and complexes | Organic mechanisms; practical inorganic chemistry; coordination compounds |

Petroleum (S21), mechanisms (S21) and complexes (S20, S24) have a place already. Three special topics do not: fire and explosion prevention fits S23, fertilisers fit chapter 7 of S20, and molecules on a computer fit S14.

### University

- **ACS (United States).** The latest edition of the *Guidelines for Bachelor's Degree Programs* was approved in January 2023. It asks for five foundation areas (analytical, biochemistry, inorganic, organic, physical), at least four in-depth courses, one of which research may replace, and 350 laboratory hours beyond general chemistry instead of the earlier 400. At most 130 of the hours may come from research and neighbouring courses.
- **Chemistry Eurobachelor (Europe).** The European Chemistry Thematic Network wrote the framework in the Tuning project, and it was approved in October 2003. It is built for 180 credits and also fits 240. The Euromaster asks for 90 to 120 credits. The label sets outcomes (knowledge, laboratory skill, safety, ethics), not a list of courses, and lasts five years at first.
- **RSC (United Kingdom).** Its accreditation pages were closed to us.

Our undergraduate volumes cover the five foundation areas. The weak point is hours at the bench: home labs and data labs cannot replace 350 supervised hours. The books must say so in F2 and on the path "Chemistry degree".

### What this means for our books

- S13 to S23 can cover GDPT, GCSE, A level, IB and AP together. Make one table per system that maps each unit to a chapter, and let `chb check` test that no unit is empty.
- S24 and S25 follow the IChO levels: mark each section 1, 2 or 3. Practical skills stay in a supervised laboratory.
- Give each university path a line: "This path teaches the ideas of an accredited degree. It does not replace the laboratory hours."

### Sources

- NGSS: https://www.nextgenscience.org/topic-arrangement/hschemical-reactions
- GDPT 2018, guide of the Hanoi National University of Education to the chemistry programme (Circular 32/2018/TT-BGDĐT): https://dtbdtx.hnue.edu.vn/Portals/0/Tai%20lieu%20tim%20hieu%20chuong%20trinh%20mon%20Hoa%20hoc.pdf
- AQA GCSE: https://www.aqa.org.uk/subjects/chemistry/gcse/chemistry-8462/specification/subject-content ; A level: https://www.aqa.org.uk/subjects/chemistry/a-level/chemistry-7405/specification/subject-content and https://www.aqa.org.uk/subjects/chemistry/a-level/chemistry-7405/specification/practical-assessment
- IB: https://en.wikipedia.org/wiki/IB_Group_4_subjects
- AP: https://apcentral.collegeboard.org/courses/ap-chemistry
- IChO: https://icho.sk/syllabus/ (both syllabus files), https://icho.sk/theoretical-part-of-icho/ , https://en.wikipedia.org/wiki/International_Chemistry_Olympiad
- ACS: https://www.acs.org/content/dam/acsorg/education/standards-guidelines/approval-program/1-guidelines-approved-jan2023v3.pdf ; https://www.acs.org/education/policies/acs-approval-program/guidelines/laboratory.html ; https://cen.acs.org/acs-news/comment/Comment-ACS-Approval-Program-revised/101/i14
- Eurobachelor: https://ectn.eu/committees/label/introduction/ and https://ectn.eu/committees/label/labels/

### Not confirmed in this section

- The ACS numbers come from search excerpts of the ACS pages; the PDF did not open. C&EN confirms only the approval in January 2023.
- RSC accreditation rules (site closed to automated reading). The IB facts come from Wikipedia, since ibo.org is closed too.
- The original annex of Circular 32/2018 was not opened, only the guide that quotes it. Later amendments were not checked.
- The IChO files carry no date, and the rules of the 2026 Olympiad may differ.

## 4. Taxonomies

**Chemical Abstracts** has 80 sections under five headings: biochemistry (1 to 20), organic (21 to 34), macromolecular (35 to 46), applied chemistry and chemical engineering (47 to 64), and physical, inorganic and analytical (65 to 80). Each abstract sits in one section, chosen by what is new in it. **IUPAC** (founded 1919) has eight divisions: physical and biophysical, inorganic, organic and biomolecular, polymer, analytical, environment, human health, and nomenclature with structure representation. **The ACS** lists 32 technical divisions, which follow professions as much as subjects.

The twelve shelves hold all three systems at the level of whole fields. IUPAC gives a whole division to names and structures; we give it F4 and F9, which is enough. The gaps are smaller and lie in the applied parts.

| Topic | Who names it | State in our plan | Proposal |
|---|---|---|---|
| Law and patents | ACS division "Chemistry and the Law" | T3 has a chapter on rules (REACH); patents appear only in history | A section on patents in F13 |
| Business and small firms | two ACS divisions | none found | One chapter in T18: from flask to firm, with costs |
| Leather, fats and waxes | CA 45 | 45 is mapped to T4, T12 and T18, but no plan names leather | A section on tanning in E12 (parchment and leather) and on fats in T12 |
| Photographic and reprographic processes | CA 74, CA 41 | 74 is mapped to photochemistry only | A section in P9, with a sun print on bought paper |
| Animal nutrition | CA 18 | only B15 and E19, no undergraduate home | A section in E3 or E7 |
| Industrial hygiene | CA 59 | F15 in part | Name exposure limits in F15 |
| Toxicology | CA 4, an ACS division | half of B11, and F15 | Keep; check that B11 gives it whole chapters |
| Pharmaceutical analysis | CA 64 | B12, T23 | Add a section to A4 or A11 |
| Explosives | CA 50 | F15 only, as safety | No change; this is policy |

### What this means for our books

No new shelf is needed. Add chapters or sections, and record each in coverage.md.

### Sources

- CA sections: https://www.cas.org/training/documentation/references/ca-sections
- IUPAC divisions: https://en.wikipedia.org/wiki/International_Union_of_Pure_and_Applied_Chemistry
- ACS divisions: https://en.wikipedia.org/wiki/American_Chemical_Society

### Not confirmed in this section

- The lists of IUPAC and ACS were read on Wikipedia, since both sites refuse automated reading. The ACS list there dates from 2016.
- The state of our plan was read from the catalogue and by a word search in the shelf files that existed on 22 December 2026; some files were still being written.

## 5. Vietnamese chemistry terms and element names

The programme of 2018 states four principles for terms: scientific, uniform, integrated with the world, and practical. For integration it follows the names recommended by IUPAC, with reference to the Vietnamese standards TCVN 5529:2010 and 5530:2010 (Decision 2950-QĐ/BKHCN). For practice it keeps **thirteen element names** in Vietnamese: vàng, bạc, đồng, chì, sắt, nhôm, kẽm, lưu huỳnh, thiếc, nitơ, natri, kali and thuỷ ngân, each with the English term in a note. **Compounds of these thirteen take the IUPAC name.**

| Substance | Before | Programme of 2018 |
|---|---|---|
| Na, the element | natri | natri (sodium) |
| O₂ | oxi | oxygen |
| NaCl | natri clorua | sodium chloride |
| Fe₂O₃ | sắt(III) oxit | iron(III) oxide |
| SO₂ | lưu huỳnh đioxit | sulfur dioxide |
| P₂O₅ | điphotpho pentaoxit | diphosphorus pentoxide |
| HCl in water | axit clohiđric | hydrochloric acid |
| CuSO₄·5H₂O | đồng sunfat ngậm năm nước | copper(II) sulfate pentahydrate |
| terms | obitan, nơtron, bazơ | orbital, neutron, base |

A paper from the University of Da Nang (2020) recalls Hoàng Xuân Hãn's *Danh từ khoa học* (1942) as the start of modern terms, and later lists for north and south that did not agree. The Vietnam Chemical Society ran a naming project from 2005 to 2008 and published *Danh pháp và thuật ngữ Hoá học Việt Nam* in 2010. In 2022 the newspaper Thanh Niên reported confusion in class: pupils meet "natri" and "sodium" for one element, and other subjects still transcribe foreign names. The article also shows books with "nitrogen" and "copper", which are on the list of thirteen, so textbooks and programme do not always agree.

### What this means for our books

- **The rule for names at first use has two directions, and 47-languages.md follows it.** For elements outside the list the English name comes first, such as "magnesium (magie)". For the thirteen the programme wants the reverse: "natri (sodium)", "kali (potassium)". For their compounds it wants "sodium chloride (natri clorua)".
- `elements.yaml` needs the fields `name_vi_element`, `name_vi_compound`, `name_vi_old` and `name_en`, since the element and its compounds differ.
- Volumes for adults (E1, E3, B11) keep the old name beside the new one more often, because labels in the market and the pharmacy use it.

### Sources

- Programme text on terms, in the HNUE guide: https://dtbdtx.hnue.edu.vn/Portals/0/Tai%20lieu%20tim%20hieu%20chuong%20trinh%20mon%20Hoa%20hoc.pdf
- Bùi Ngọc Phương Châu and others 2020, a guide to inorganic names in the new programme: https://jst-ud.vn/jst-ud/article/download/3466/3466/5573
- Thanh Niên 2022, with the explanation of Đặng Thị Oanh: https://thanhnien.vn/roi-voi-cho-bo-cho-giu-phien-am-trong-sach-giao-khoa-moi-1851513671.htm

### Not confirmed in this section

- The texts of TCVN 5529:2010 and 5530:2010, of Decision 2950 and of the book of 2010 were not opened. Buy or borrow the two standards before the glossary is fixed.
- We found no official list of Vietnamese names for all 118 elements. The names of a current textbook must fill the table.

## 6. Images

| Source | What it has | Conditions |
|---|---|---|
| Wikimedia Commons | Photographs of elements, minerals, apparatus, reactions; many molecular pictures | Each file has its own licence; none is non-commercial only; name the author, link the licence, share changed files alike; no warranty |
| images-of-elements.com | Photographs of most elements | CC BY 3.0 unless noted; credit by a link to the page of the element |
| RCSB PDB, Molecule of the Month | Drawings of proteins by David Goodsell | Illustrations CC BY 4.0 with author, RCSB PDB and DOI; the article text needs permission |
| PDB archive | Coordinates, from which we draw our own pictures | Data files CC0; cite the entry, the paper and the program |
| NASA | Earth, atmosphere, planets | In general no copyright in the United States; credit NASA; no hint of endorsement; logos and third-party images excluded |
| Science History Institute | Old apparatus, portraits, advertisements, books | Filter "Copyright Free Only"; the Institute gives no licence, so the user must decide the status |
| OpenStax and other CC BY-NC-SA texts | Diagrams, some photographs | As in section 1; some figures carry another licence in the caption |

### What this means for our books

- Draw molecules ourselves from coordinates or SMILES. The law is simple and the build can check the picture.
- Use photographs for what a drawing cannot give: colour, crystal form, flame, apparatus, scale. Copy the licence of the file, not of the site.
- Photograph the home labs ourselves, with a scale bar. No source has them.
- Micrographs with a scale bar and settings are the weakest area. Ask a university.

### Sources

- Commons: https://commons.wikimedia.org/wiki/Commons:Licensing and https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
- https://images-of-elements.com/silicon.php (licence line)
- RCSB PDB: https://www.rcsb.org/pages/policies ; wwPDB: https://www.wwpdb.org/about/usage-policies
- NASA: https://www.nasa.gov/nasa-brand-center/images-and-media/
- Science History Institute: https://digital.sciencehistory.org/faq

### Not confirmed in this section

- Element photographs by the Commons user Alchemist-hp: some may forbid changes.
- We found no single open collection of chemistry micrographs.

## 7. Chemistry in proof assistants

One rule holds for the whole part. Lean checks mathematics, never chemistry. A proof of the Langmuir equation shows that the equation follows from the site balance. Data support or rule out the site balance.

### Versions on 22 December 2026

| Project | State |
|---|---|
| Lean 4 | v4.37.1 (17 December 2026) is stable, v4.38.0-rc2 (19 December 2026) is the release candidate |
| Mathlib | tags v4.37.1 and v4.38.0-rc2; the statistics page gives 146,910 definitions, 300,174 theorems and 772 contributors |
| Physlib | Apache 2.0, moved to Lean v4.37.1 on 21 December 2026, has the tag v4.37.1 |
| FormalChem | Lean and Mathlib v4.36.0 |
| crnt-lean | Lean and Mathlib v4.34.0 |

The physics plan of 17 December recorded Physlib on v4.36.0. That is out of date after four days, so a pin must be a tag and a date.

### Projects that matter

| Project | What it holds | Size, licence, Lean | Value for the series |
|---|---|---|---|
| Bobbin and others, *Digital Discovery* 2024 | Langmuir and BET adsorption, gas laws, kinematics | paper with code | the model for how to state a chemical derivation with all assumptions named |
| LeanLJ (Josephson group, 2025) | Lennard-Jones energy with periodic boundaries, checked against NIST values | 11 files, Apache 2.0, v4.16.0-rc2 | pattern for a proved algorithm that also runs |
| LeanBET (same group, May 2026) | BET surface area, proof over ℝ and computation in Float | 17 files, **no licence file**, v4.27.0-rc1 | cite, do not copy |
| LeanSMILES (same group) | SMILES parser and writer, canonical form with proof, Morgan fingerprints, 2D drawing | 132 files, Apache 2.0, v4.30.0-rc1 | the best base for F9 |
| Ripple (Chen and Huang, July 2026) | computing with reaction networks, three forms of Kurtz's mean-field theorem, Turing completeness | 2,418 files, Apache 2.0, v4.33.0 | X4 and P17; written mostly by AI agents, with a list of errata |
| crnt-lean (Arpaia, June 2026) | reaction network theory with deficiency zero | 1,280 files, MIT, v4.34.0 | the main base for P17 |
| FormalChem with chemlib (December 2026) | textbook chemistry from many fields | 366 and 227 files, Apache 2.0, v4.36.0 | a source of ideas and lemmas, see below |
| fqchem | Rayleigh-Ritz, Coleman's N-representability, conditional Hohenberg-Kohn, variational quantum eigensolver | 292 files, Apache 2.0, v4.36.0-rc2 | Q1, Q4, Q11 |
| PhotoLean (Gong, Qiu, Tang, September 2026) | 17 photochemical theories and the relations between all 136 pairs | paper | P9; Stern-Volmer intensity data cannot separate static from dynamic quenching |

The LeanBET paper reports that 18 of 19 published isotherms agree with the usual software to machine precision; UiO-66 differs by 0.03%. Its later README says 19 of 19.

Work outside Lean exists too. Bohrer (2022) and Feyzishendi and others (2025) verify batch reactors in KeYmaera X. The second paper found no useful invariant for the stirred tank. Lathrop and others (2019) prove facts about reaction networks at populations that simulation cannot reach. In Isabelle, the Archive of Formal Proofs has the full Perron-Frobenius theorem (2016).

### Deficiency zero: done, with care

The theorem of Horn, Jackson and Feinberg has a proof in Lean 4. crnt-lean covers existence and uniqueness of the equilibrium in each class, complex balance, and local asymptotic stability by a relative entropy and LaSalle argument. The repository states that it has no `sorry` and no extra axiom, and its continuous integration checks this. Its own semantic audit of 99 areas marks 44 as an exact match, 30 as qualified, 20 as partial and 5 as a mismatch, with later corrections. The global attractor conjecture remains open. A list of open network problems in Lean calls it a "proposed proof" and says that no expert has reviewed any statement.

One trap: the Rocq repository `crndefzero-verified` promises the same theorem, but its file contains only a header comment.

In November 2026 Peng and others announced a proof that weakly reversible stochastic mass-action systems are positive recurrent, a conjecture of Anderson and Kim. Two of its steps are checked in Lean, not the whole paper.

### FormalChem and ChemPaperLib

ChemPaperLib was the earlier name of the core library of FormalChem. The public repository dates from 9 December 2026. Together with `chemlib` it reports 544 catalogue entries and 11,060 theorems, no `sorry`, and only the three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). Almost all commits come from one account. The "semantic audits" were made by AI models: 256 entries are "verified faithful" and 288 are "verified with caveats". A sister repository, FormalChem-Research, makes much stronger claims (for example, global optimality of the cluster of 8 Lennard-Jones atoms). This work found no peer review of them.

I read six modules. The result is mixed:

| Module | Verdict |
|---|---|
| Character tables | meaningful: orthogonality of rows and a basis of class functions, from Mathlib |
| Reaction balancing | meaningful: balanced means kernel of the element matrix; a positive balancing exists or a dual certificate forbids it |
| VSEPR | meaningful but partial: it finds the minimum of a 1/r energy for points on a sphere, global for 2, 3 and 4 points, and only inside symmetric families for 5 and 6 |
| Jahn-Teller | the title is larger than the content: only the linear E⊗e model, not the general theorem |
| SN2 inversion | weak: the energy profile (1 - t²)² is an input and the geometry is defined to invert, so the proof checks a sign |
| HSAB hardness | algebra of a quadratic energy in the electron number |

Use FormalChem as a catalogue and as a quarry with credit. Do not make it a dependency while it is weeks old, has one main author and moves its names.

### Physlib folders of use

- *Thermodynamics*: five files. The index file calls itself a placeholder. It has temperature, β = 1/(k_B T), the entropy of an ideal gas and its adiabatic relations. No laws, no potentials, no phase rule.
- *Statistical mechanics*: ten files. The canonical ensemble is strong (partition function, probability, mean energy, Helmholtz energy, entropy), with a two-state system and a paramagnet. The microcanonical folder derives the ideal gas law.
- *Quantum mechanics*: 86 files. The harmonic oscillator is complete, with completeness of the eigenfunctions. Angular momentum in three dimensions has its commutators and ladder operators. The hydrogen file proves the Rydberg formula by algebra from assumed levels, and says so: the point spectrum of the Hamiltonian is still to do. The infinite square well has basic definitions only.
- *Units*: 26 files, with dimensions, SI choices, pressure units (pascal, bar, atmosphere, torr) and two exact constants (c and k_B). It has no amount of substance unit in ready use; the basis is length, time, mass, charge and temperature. Chemistry must add the mole.

### Mathlib results we need

| Result | State in Mathlib |
|---|---|
| Picard-Lindelöf, Gronwall | yes, with local flow and uniqueness; no Lyapunov or LaSalle theorem found (crnt-lean has one) |
| Matrix kernels over ℤ | yes in parts: Smith normal form for submodules over a principal ideal domain, rank, Siegel's lemma |
| Characters of finite groups | first orthogonality, `char_orthonormal`; the undergraduate list still marks the orthonormal basis as missing |
| Perron-Frobenius | definitions of irreducible and primitive matrices only; the theorem is on the list of 1000 theorems without a proof |
| Pólya enumeration | no; Burnside's lemma is there; chemlib has a Pólya module |
| Gershgorin | yes, `eigenvalue_mem_ball` |
| Spectral theorem | yes, for Hermitian matrices and compact self-adjoint operators, with Rayleigh quotients |
| Markov chains | stochastic matrices and kernels, no convergence theorem for finite chains found |
| Matrix-tree theorem | graph Laplacian only; the theorem is on the 1000 list without a proof |
| Special functions | Hermite and Legendre polynomials, Gaussian integrals; no Laguerre or spherical harmonics file found |

### Candidate statements for chemistry3-lean

"Easy" means up to about 200 lines, "medium" up to about 1,000, and "hard" more than that or a missing library. These are estimates, not measurements.

| No. | Code | Statement | Level | Rests on |
|---|---|---|---|---|
| 1 | S15 | A reaction is balanced if and only if its coefficient vector is in the kernel of the element matrix | easy | matrix product |
| 2 | S15 | If the kernel has dimension 1, the smallest positive integer balancing is unique | easy | kernels over ℚ, gcd |
| 3 | S15 | A positive balancing exists or a dual vector forbids it | medium | Farkas or Gordan lemma |
| 4 | F1 | A first-order equation with a Lipschitz right side has one solution | easy | Mathlib ODE files |
| 5 | F3 | Linear error propagation is exact for affine functions of independent variables | easy | variance |
| 6 | F3 | The least squares line minimises the sum of squares | easy | inner product spaces |
| 7 | F7 | Characters of irreducible representations are orthonormal | easy | `char_orthonormal` |
| 8 | F7 | The number of irreducible representations equals the number of conjugacy classes | medium | class functions |
| 9 | F7 | A crystal rotation in two or three dimensions has order 1, 2, 3, 4 or 6 | medium | integer trace |
| 10 | F9 | Morgan refinement gives the same classes for isomorphic molecular graphs | medium | graph isomorphism |
| 11 | F4 | Pólya count of substituted benzenes C₆H₄X₂ gives 3 isomers | easy | Burnside, finite check |
| 12 | P3 | Maxwell relations follow from a twice differentiable potential | easy | symmetry of second derivatives |
| 13 | P3 | For an ideal gas mixture the reaction Gibbs energy has one minimum in the extent | medium | strict convexity of x log x |
| 14 | P3 | Van 't Hoff equation from the Gibbs-Helmholtz equation | easy | derivatives |
| 15 | P4 | Integrated laws of order 0, 1 and 2, with half-lives | easy | uniqueness of solutions |
| 16 | P4 | Consecutive reactions A → B → C: the exact solution and the time of maximum B | easy | exponentials |
| 17 | P4 | Error bound for the steady-state approximation of an intermediate | medium | Gronwall |
| 18 | P5 | Selection rule Δv = 1 for the harmonic oscillator with a linear dipole | medium | Physlib ladder operators |
| 19 | P6 | Mean energy equals minus the β derivative of log Z | easy | Physlib canonical ensemble |
| 20 | P6 | The harmonic oscillator partition function and its high temperature limit | easy | geometric series |
| 21 | P7 | Nernst equation from equality of electrochemical potentials | easy | logarithm |
| 22 | P8 | Langmuir isotherm from the site balance; it is increasing and bounded | easy | field algebra |
| 23 | P8 | BET isotherm from the layer sum | medium | geometric series |
| 24 | P10 | Bateman equations for a chain with distinct constants | medium | induction, linear ODE |
| 25 | P11 | Debye-Hückel potential solves the linearised equation outside a sphere | medium | radial Laplacian |
| 26 | P12 | Marcus barrier (λ + ΔG)²/(4λ) from two equal parabolas, with the inverted region | easy | algebra |
| 27 | P12 | Butler-Volmer reduces to the linear law at low overpotential and Tafel at high | easy | limits |
| 28 | P17 | Deficiency is a non-negative integer | medium | rank, graph components |
| 29 | P17 | Deficiency zero theorem | hard | crnt-lean, or LaSalle |
| 30 | P17 | A product of Poisson distributions is stationary for a complex balanced network | medium | sums over ℕⁿ |
| 31 | P17 | Lotka's cycle has a conserved quantity | easy | derivatives |
| 32 | P18 | Gibbs phase rule F = C - P + 2 as a dimension count, with the rank condition stated | medium | rank |
| 33 | P18 | Lever rule | easy | field algebra |
| 34 | Q1 | Variational principle for a finite Hermitian matrix | easy | Rayleigh quotient |
| 35 | Q1 | Hückel levels of a ring of n atoms are α + 2β cos(2πk/n) | medium | circulant matrices |
| 36 | Q1 | Coulson-Rushbrooke pairing for alternant molecules | easy | bipartite graph spectrum |
| 37 | Q2 | A Slater determinant changes sign when two electrons exchange | easy | `Matrix.det` |
| 38 | Q3 | Eigenvalues lie in Gershgorin discs of the Fock matrix | easy | `eigenvalue_mem_ball` |
| 39 | Q4 | Hohenberg-Kohn density uniqueness for a finite model, with the ground state non-degenerate | medium | variational principle |
| 40 | Q5 | The velocity Verlet map is symplectic and reversible | medium | determinant, composition |
| 41 | Q5 | Detailed balance makes the Boltzmann distribution stationary under Metropolis | easy | finite sums |
| 42 | Q7 | The Lennard-Jones potential has one minimum at 2^(1/6) σ with depth ε | easy | derivatives |
| 43 | Q12 | Gibbs-Bogoliubov inequality and Jensen's bound in the Zwanzig formula | medium | Jensen |
| 44 | A1 | Beer-Lambert law from a linear absorption equation; two components separate if the matrix is invertible | easy | ODE, matrices |
| 45 | A1 | The pH equation of a weak acid has one positive root | easy | monotone functions |
| 46 | A4 | Plate model of chromatography gives a binomial distribution | medium | Mathlib binomial |
| 47 | A6 | Bragg's law is the same as the Laue condition | easy | inner products |
| 48 | I6 | The d shell splits as E plus T₂ in an octahedral field | medium | characters of O |
| 49 | O3 | Curtin-Hammett: the product ratio depends only on the difference of transition state energies when exchange is fast | medium | singular limit of an ODE |
| 50 | O6 | A tetrahedral centre with four different groups differs from its mirror image | easy | A₄ in S₄, finite check |
| 51 | B6 | Michaelis-Menten rate from the steady-state condition, with K_M and k_cat | easy | field algebra |
| 52 | M1 | Flory distribution, with dispersity 1 + p, and gel point p = 1/(f - 1) as a branching result | medium | series, branching |
| 53 | M4 | Mean square end-to-end distance of a freely jointed chain is N b² | easy | independence |
| 54 | T6 | For a first-order reaction a plug flow reactor needs no more volume than a stirred tank | easy | log inequality |
| 55 | X4 | Kurtz's limit for a finite network | hard | Ripple, martingales |

Thirty-two statements are easy, twenty-one are medium and two are hard. The two hard ones have proofs elsewhere, so the first task there is to port or to cite. Assumptions such as "fast exchange" or "distinct constants" must be written as hypotheses. A gate should reject a theorem whose conclusion is one of its own inputs, as in the SN2 module above.

### Sources

- https://github.com/leanprover/lean4/releases
- https://github.com/leanprover-community/mathlib4/tags
- https://leanprover-community.github.io/mathlib_stats.html
- https://github.com/leanprover-community/mathlib4/blob/master/docs/1000.yaml
- https://github.com/leanprover-community/mathlib4/blob/master/docs/undergrad.yaml
- https://github.com/leanprover-community/mathlib4/tree/master/Mathlib/Analysis/ODE
- https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/LinearAlgebra/Matrix/Gershgorin.lean
- https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/RepresentationTheory/Character.lean
- https://github.com/leanprover-community/physlib
- https://github.com/leanprover-community/physlib/blob/master/Physlib/QuantumMechanics/Hydrogen/Rydberg.lean
- https://arxiv.org/abs/2210.12150 (Bobbin and others)
- https://arxiv.org/abs/2505.09095 and https://github.com/ATOMSLab/LeanLJ
- https://arxiv.org/abs/2605.16169 and https://github.com/ATOMSLab/LeanBET
- https://github.com/ATOMSLab/LeanSMILES
- https://arxiv.org/abs/2607.13531 and https://github.com/zinan-huang/Ripple
- https://github.com/marpaia/crnt-lean
- https://github.com/elie-baaklini/crnt-open-problems
- https://github.com/CharlesCNorton/crndefzero-verified
- https://arxiv.org/abs/2611.36789 (Peng and others)
- https://github.com/FormalChem and https://formalchem.github.io
- https://github.com/the-matter-lab/fqchem
- https://arxiv.org/abs/2609.32251 (PhotoLean)
- https://arxiv.org/abs/2205.08270, https://arxiv.org/abs/2509.01130, https://arxiv.org/abs/1909.05390
- https://devel.isa-afp.org/entries/Perron_Frobenius.html

### Not confirmed in this section

- The axiom claims of FormalChem, Ripple and crnt-lean. A build on a Linux server with `#print axioms` must check them.
- "Not found in Mathlib" rests on file names and code search, not on a full reading.
- The strong claims of FormalChem-Research were not examined.
- The PhotoLean code was not located.

## 8. Data and constants

### NIST: read the terms first

NIST has two kinds of data. Ordinary data by NIST employees has no copyright in the United States, and NIST grants a royalty-free worldwide right to use it. **Standard Reference Data (SRD) is different.** The NIST page on the law says: "None of our SRD may be reproduced, stored in a retrieval system or transmitted, in any form or by any means ... without prior permission."

This corrects the physics research file, which applies the free grant to SRD. The WebBook (SRD 69), JANAF (SRD 13), CCCBDB (SRD 101), the kinetics database and the constants site (SRD 121) are all SRD. The series can cite single values with their source. It must not copy tables, spectra or files from them.

### Constants, atomic weights, thermochemistry

| Source | State on 22 December 2026 | Terms | Use |
|---|---|---|---|
| CODATA 2022 | still the current set; the site was last updated in May 2024; the next adjustment closes its data on 31 December 2026 | the paper on arXiv (2409.03787) is CC BY 4.0 | take the values from the paper, not from the site |
| IUPAC atomic weights (CIAAW) | the table "Standard Atomic Weights 2024": the 2021 report with new values for Gd, Lu and Zr | © CIAAW, no open licence seen | keep numbers with source and year |
| ¹³C/¹²C ratio of VPDB | new value 0.011113 ± 0.000022 (December 2024) | same | isotope volumes must not use the value of 2010 |
| CODATA key values | Cox, Wagman and Medvedev, 1989 | web page free to read, no licence seen | single values with citation |
| NIST-JANAF | fourth edition, content last changed in 1998 | SRD | link and cite |
| NIST WebBook | last update March 2025 | SRD, "covered by copyright" | link and cite |
| Active Thermochemical Tables | version 1.220 has 3,444 species; the home page names 1.228 | not confirmed (site refused the fetch) | first choice for ΔfH°, cite the version |
| CRC Handbook | 107th edition, by subscription | not open | never copy |
| CCCBDB | release 22, May 2022 | SRD, "All rights reserved" | link; compute our own values with PySCF |
| Lennard-Jones reference values | sample configurations, three truncation schemes | NIST page; SRD status not confirmed | test targets for the Go code, cited |

The carbon atomic weight is the interval [12.0096, 12.0116], with 12.011 ± 0.002 as the abridged value. The record of an element needs both forms.

### Substances, structures, spectra, reactions

| Source | Size or release | Licence | Use |
|---|---|---|---|
| PubChem | one compound page (ethanol) has 123 sources, 89 with their own licence link | per source: CAS Common Chemistry CC BY-NC 4.0, DrugBank CC BY-NC 4.0, ECHA non-commercial | identifiers and checks only; never copy a whole record |
| ChEBI | monthly releases | CC BY 4.0 | best source for names, roles and ontology |
| ChEMBL | release 37 (May 2026) | CC BY-SA 3.0, with release number in the credit | small extracts, licence kept apart |
| Wikidata | structured data | CC0 | names in English and Vietnamese, cross-identifiers, checked by hand |
| COD | 535,110 entries | CC0 | default source of crystal structures |
| CSD (CCDC) | large | no systematic download, no redistribution, no programmatic access to the free service | link by refcode only |
| PDB | archive | CC0 1.0 | free use, credit the authors |
| EMDB | 65,822 entries (16 December 2026) | not confirmed | link until checked |
| Materials Project | about page refused the fetch | "Materials Project Terms of Use"; CC BY 4.0 not confirmed | OQMD first |
| OQMD | 1,407,395 materials | CC BY 4.0 | formation energies for M2 and M3 |
| NOMAD | more than 19 million entries | CC BY 4.0 as the licence field of an upload | single entries with DOI |
| QM9 | 133,885 molecules | CC0 on Figshare | the main teaching set for F9 and F10 |
| OMol25 | more than 100 million calculations | data CC BY 4.0; models under a restricted licence with a personal form | cite; do not make a reader's exercise depend on it |
| Open Reaction Database | data v0.2.0 (August 2026) | CC BY-SA 4.0; the schema is Apache 2.0 | extracts, under the hazard policy |
| MassBank | release 2026.11 | per record: samples show CC BY-SA, CC BY-NC and CC BY-NC-SA | filter on the licence line of each record |
| NMRShiftDB2 | 271,819 structures, 70,040 measured spectra | "open content license", exact name not confirmed | link until checked |

### Kinetics

| Source | State | Terms |
|---|---|---|
| NIST Chemical Kinetics Database | site refused the fetch | SRD rules |
| IUPAC atmospheric kinetics (AERIS) | live; volumes 1 to 9 in *Atmospheric Chemistry and Physics* | the site allows only private reproduction |
| JPL evaluation | the server did not answer; latest number not confirmed | not confirmed |

The IUPAC values in *Atmospheric Chemistry and Physics* articles are the better way in, because each article states its own licence. Check it article by article.

### Hazard data and terms

The ECHA legal notice, as PubChem quotes it, allows reproduction "for non-commercial purposes" with the source named. A book under an open licence that permits sale cannot copy the C&L inventory. The harmonised classifications stand in Regulation (EC) No 1272/2008, whose text on EUR-Lex is under CC BY 4.0. Use it for `ghs:` fields. The regulation exists in EU languages only, so it does not solve the Vietnamese text.

The IUPAC Gold Book is in version 5.0.0 (2025). Its term pages permit reuse of individual terms under CC BY-SA 4.0. Commercial use of the collection needs an agreement with IUPAC. The series should write its own definitions and cite the term by DOI.

### Vietnamese equivalents

- The naming standards are TCVN 5529:2010 and TCVN 5530:2010. The school programme of 2018 follows IUPAC and refers to both standards.
- The programme keeps 13 element names already usual in Vietnamese, with the English name beside them: vàng, bạc, đồng, chì, sắt, nhôm, kẽm, lưu huỳnh, thiếc, nitơ, **natri, kali** and thuỷ ngân. Compounds take IUPAC names.
- This touches the plan. File 47 puts "sodium (natri)" as the rule. By the reported programme text the element is natri (sodium), and the compound is sodium chloride. Vietnamese Wikipedia reports that the three textbook series differ from the programme and from each other. The example `axit ascorbic` in file 44 is in the old style too.
- The Chemicals Agency (Cục Hóa chất) publishes the legal texts. The site of the national chemical database gave only its title.

### Sources

- https://www.nist.gov/srd/public-law
- https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications
- https://physics.nist.gov/cuu/Constants/index.html and https://arxiv.org/abs/2409.03787
- https://www.ciaaw.org/atomic-weights.htm, https://www.ciaaw.org/abridged-atomic-weights.htm, https://www.ciaaw.org/news.htm
- https://www.codata.info/resources/databases/key1.html
- https://janaf.nist.gov/
- https://webbook.nist.gov/chemistry/
- https://cccbdb.nist.gov/
- https://atct.anl.gov/ and https://www.osti.gov/biblio/2568691 (read through search results)
- https://hbcp.chemnetbase.com/
- https://www.nist.gov/mml/csd/chemical-informatics-group/lennard-jones-fluid-reference-calculations-cuboid-cell
- https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/702/JSON (licence notes, with the ECHA notice)
- https://www.ebi.ac.uk/chebi/about
- https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/latest/README
- https://www.wikidata.org/wiki/Wikidata:Licensing
- https://www.crystallography.net/cod/
- https://www.ccdc.cam.ac.uk/access-structures-terms/
- https://www.wwpdb.org/about/usage-policies
- https://www.ebi.ac.uk/emdb/
- https://registry.opendata.aws/materials-project/
- https://oqmd.org/
- https://about.nomad-lab.eu/ and https://github.com/FAIRmat-NFDI/nomad-docs
- https://springernature.figshare.com/articles/dataset/Data_for_6095_constitutional_isomers_of_C7H10O2/1057646 (the API gives this record the title "Data for 133885 GDB-9 molecules")
- https://arxiv.org/abs/2505.08762 and https://huggingface.co/facebook/OMol25
- https://github.com/open-reaction-database/ord-data
- https://github.com/MassBank/MassBank-data
- https://nmrshiftdb.nmr.uni-koeln.de/
- https://iupac.aeris-data.fr/legal-mentions/
- https://goldbook.iupac.org/terms/view/D01514/plain (read through search results)
- https://vnexpress.net/hoc-sinh-giao-vien-boi-roi-vi-doc-ten-nguyen-to-hoa-hoc-lop-10-4517714.html (the 13 names)
- https://vi.wikipedia.org/wiki/Chương_trình_giáo_dục_phổ_thông_2018
- http://cuchoachat.gov.vn/ and https://chemicaldata.gov.vn/

### Not confirmed in this section

- The closing date of the CODATA 2026 data is taken from the physics research file.
- Terms of ATcT, EMDB, Materials Project, NMRShiftDB2, CIAAW and the CODATA key values page.
- The latest JPL evaluation and the present size of the NIST kinetics database.
- The ECHA notice in its own site, and any newer notice for ECHA CHEM.
- The official text of the 2018 programme (Circular 32/2018), the text of the two TCVN standards, the Vietnamese GHS circular under the present chemicals law, and terms of the Vietnamese pharmacopoeia.
- Request limits of PubChem. Its answers carry a throttling header, so the fetch script should read it.

## 9. Tools

Release data come from GitHub, GitLab, PyPI, npm and CTAN. No tool was installed or run.

### Structures and names

| Tool | Release | Licence | Offline on Linux, output | Verdict |
|---|---|---|---|---|
| RDKit | 2026.09.3 (November 2026) | BSD-3-Clause | yes; SVG through `MolDraw2DSVG`; also WebAssembly (2026.9.3) | **main tool** |
| Indigo | 1.49.0 (November 2026) | Apache 2.0 | yes; `indigo-depict` draws molecules and reactions | **reaction schemes**, second check of structures |
| Open Babel | 3.2.1 (July 2026) | GPL-2.0 | yes | file conversion only, as a separate program |
| InChI | 1.07.5 (February 2026) | MIT | yes, C library | **pin 1.07.5**, see below |
| OPSIN | 2.10.0 (November 2026) | MIT | yes, Java; name to SMILES or InChI, organic names | **check every name in the registry** |
| CDK Depict | 1.17.2 (December 2026) | LGPL-2.1 | yes, Java | reserve |
| Ketcher | 3.21.0 (November 2026) | Apache 2.0 | browser editor | optional, for exercises where the reader draws |
| SmilesDrawer | 2.4.2 (November 2026) | MIT | browser; has an SVG drawer | small web widgets only |
| Kekule.js | 1.0.4 (May 2026) | MIT | browser and Node | not needed beside Ketcher |

InChI needs care. The release of 3 December 2026 is a beta for inorganic molecules (prefix `InChI=1BB`). Its authors say that beta identifiers are not stable and must not be used as persistent identifiers. So the registry uses standard InChI (`1S`) for organic compounds. For coordination compounds and solids it needs a second key, such as a COD number.

No mature open tool that turns a structure into an IUPAC name was found. The safe direction is the other one: a person writes the name, OPSIN turns it into a structure, and the build compares InChIKeys. OPSIN reads English names, so Vietnamese names need a human check.

### 3D, orbitals and calculation

| Tool | Release | Licence | Verdict |
|---|---|---|---|
| 3Dmol.js | 3.0.0 (November 2026) | BSD-3-Clause | **web 3D for small molecules and orbitals**: reads SDF, CIF and cube files |
| Mol* | 5.14.0 (December 2026) | MIT | **web 3D for proteins and maps** (B shelf, A14); large package |
| NGL | tag 2.5.0 | MIT | no, Mol* covers it |
| Avogadro 2 | 2.1.0 (October 2026) | BSD-3-Clause | for authors on a desktop (AppImage), not in the build |
| ASE | 3.30.0 | LGPL-2.1 or later | crystals and slabs, conversion |
| PySCF | 2.15.1 (November 2026) | Apache 2.0 | **default quantum chemistry**: orbitals and reference energies |
| Psi4 | 1.11 (June 2026) | LGPL-3.0 | second opinion |
| xtb | 6.8.0 (November 2026) | LGPL-3.0 | fast geometries |
| OpenMM | 8.6.1 (September 2026) | MIT for the API, reference and CPU parts; other parts have other licences | reference for Q5 |
| Cantera | 3.2.0 (November 2025) | BSD-3-Clause | reference for P4, T6 and combustion |

### Notation in text

| Tool | Release | Licence | Verdict |
|---|---|---|---|
| mhchem for LaTeX | 29 January 2024 | LPPL 1.3c | input syntax `\ce{...}`; use in the PDF |
| mhchem in KaTeX | with KaTeX 0.19.1 (October 2026) | MIT | works offline on the server; supports `\ce` and `\pu` |
| mhchem in MathJax | 3.3.2 (last push 2021), MathJax 4.1.3 | Apache 2.0 | reserve |
| chemfig | 1.84 (14 November 2026) | LPPL 1.3c | no: a second source of structures would break decision D10 |

### Go libraries

goChem (LGPL-2.1, v7.2.1, October 2026, 46 stars) handles coordinates and trajectories with Gonum. GoHF-CINT is a small Hartree-Fock program. No mature Go library for SMILES, depiction or InChI was found.

Simulations are therefore our own Go on Gonum (BSD-3-Clause, v0.18.0, December 2026). RDKit, Indigo, OPSIN and PySCF run on the Linux servers through small Python and Java steps, and their results (SVG, JSON, cube) are committed.

### What to use

- **Structure drawings:** RDKit from the registry, with one style file.
- **Schemes and mechanisms:** Indigo draws the reaction as a start. Curved arrows need our own SVG layer in Go: arrows start and end on atom or bond identifiers from RDKit, and the gate checks electron and charge balance.
- **Orbitals:** PySCF writes a cube file, a Go program makes the isosurface and exports SVG for print, and 3Dmol.js shows the reduced cube on the web.
- **3D:** 3Dmol.js for small molecules, Mol* for biological ones, both on our own site, each with a static SVG for print.

### Sources

- https://github.com/rdkit/rdkit/releases, https://www.npmjs.com/package/@rdkit/rdkit
- https://github.com/epam/Indigo, https://github.com/epam/ketcher
- https://github.com/openbabel/openbabel
- https://github.com/IUPAC-InChI/InChI and its releases page
- https://github.com/dan2097/opsin, https://github.com/cdk/depict
- https://github.com/reymond-group/smilesDrawer, https://github.com/partridgejiang/Kekule.js
- https://github.com/3dmol/3Dmol.js, https://github.com/molstar/molstar, https://github.com/nglviewer/ngl
- https://github.com/OpenChemistry/avogadroapp, https://gitlab.com/ase/ase, https://pypi.org/project/ase/
- https://github.com/pyscf/pyscf, https://github.com/psi4/psi4, https://github.com/grimme-lab/xtb
- https://github.com/openmm/openmm/blob/master/docs-source/licenses/Licenses.txt, https://github.com/Cantera/cantera
- https://ctan.org/pkg/mhchem, https://ctan.org/pkg/chemfig, https://github.com/mhchem/MathJax-mhchem
- https://github.com/KaTeX/KaTeX/tree/main/contrib/mhchem
- https://github.com/rmera/gochem, https://github.com/tplex-p/gohf-cint, https://github.com/gonum/gonum

### Not confirmed in this section

- Quality of Indigo's schemes with conditions over the arrow, and of RDKit's drawings of metal complexes. A trial of 20 structures and 5 schemes on a server must decide.
- OPSIN's coverage of the names in the registry.
- Real download size of Mol* and 3Dmol.js in a page.

## 10. Accessibility of chemical notation

**Speech exists for formulas.** MathCAT (MIT, v0.7.7, October 2026) is built into the screen reader NVDA, and JAWS uses it for English and Spanish speech. It reads H₂O as "H two O" when its chemistry setting is on, which is the default. It speaks and brailles Vietnamese. Its source finds chemistry by heuristics, by the MathML 4 `intent` values `:chemical-formula` and `:chemical-equation`, or by MathJax output that began with `\ce`.

**MathML 4 has the hooks.** The editor's draft of 18 December 2026 describes both `intent` values and a `:chemical-element` mark.

**MathJax 4** generates speech and braille by itself and switches its hidden MathML off by default. Its engine, Speech Rule Engine, has no Vietnamese locale. So the series should send real MathML. KaTeX sends HTML plus MathML by default.

**Braille codes exist.** MathCAT tests against *Chemical Notation Using the Nemeth Braille Code* (BANA, 2023).

**Structures have no standard.** A skeletal drawing is a graph, and no reader announces it. The proposal:

1. Each SVG has `role="img"`, a `<title>` with the name, and a `<desc>` in words. The text comes from the registry record, never from the drawing.
2. The short text gives name, formula and purpose: "Propan-2-ol, C₃H₈O, a secondary alcohol".
3. The long text walks the molecule: parent chain or ring, then substituents by locant, then stereocentres with R or S. A template writes it and a person reads it once.
4. A scheme is read as a list of steps: reactants, conditions as the text gives them, products. A mechanism has one sentence for each arrow, "from the lone pair on O to the carbon of C=O".
5. A 3D view has buttons for fixed views, keyboard control and the same text.
6. SMILES and InChIKey are offered as copyable text, not as alt text. A screen reader spells them letter by letter.
7. No meaning by colour alone: atom colours always come with letters.

### Sources

- https://daisy.github.io/MathCAT/ and https://daisy.github.io/MathCAT/users.html
- https://github.com/daisy/MathCAT/blob/main/src/chemistry.rs and https://github.com/daisy/MathCAT/tree/main/Rules/Languages/vi
- https://w3c.github.io/mathml/ and https://w3c.github.io/mathml-core/
- https://docs.mathjax.org/en/latest/basic/accessibility.html and https://docs.mathjax.org/en/latest/options/accessibility.html
- https://github.com/Speech-Rule-Engine/speech-rule-engine/tree/master/mathmaps
- https://katex.org/docs/options.html

### Not confirmed in this section

- How KaTeX's MathML for `\ce` sounds in NVDA, and whether Vietnamese speech covers the chemistry rules. Test with a reader.
- The seven rules are a design proposal. No standard or study was found for them, and the W3C and DIAGRAM Center guides could not be opened.
- The W3C publication status of MathML 4 and MathML Core.

## 11. The five changes that matter most

- **Models learned from data became normal tools.** They predict protein structures, replace many quantum calculations and plan syntheses. They did not replace the check in the laboratory (section 14).
- **Near-room-temperature superconductivity under pressure has independent support, and three famous claims have fallen.** Three groups reported a lanthanum-scandium hydride on 16 December 2026 (sections 15 and 16).
- **Single atoms inside a ring became a place to edit.** Skeletal editing grew from a few reactions in 2021 to a field with its own rules (O17).
- **Medicines that remove a protein, edit a gene or act by mouth on old "impossible" targets reached patients** (shelf B).
- **PFAS, plastics and carbon moved from environmental chemistry to law**, and the laws are not finished (section 17).

## 12. The Nobel Prizes in Chemistry, 2020 to 2026

The citations are the official English texts from the data service of the Nobel Prize. The page for each year has the form [nobelprize.org/prizes/chemistry/2026/summary](https://www.nobelprize.org/prizes/chemistry/2026/summary/), and the data are at [api.nobelprize.org](https://api.nobelprize.org/2.1/nobelPrize/che/2026).

| Year | Laureates | Citation | Volumes |
|---|---|---|---|
| 2020 | Emmanuelle Charpentier, Jennifer A. Doudna (1/2 each) | "for the development of a method for genome editing" | B20, B8 |
| 2021 | Benjamin List, David W.C. MacMillan (1/2 each) | "for the development of asymmetric organocatalysis" | O19 |
| 2022 | Carolyn R. Bertozzi, Morten Meldal, K. Barry Sharpless (1/3 each) | "for the development of click chemistry and bioorthogonal chemistry" | B19 |
| 2023 | Moungi G. Bawendi, Louis E. Brus, Aleksey Yekimov (1/3 each) | "for the discovery and synthesis of quantum dots" | M17 |
| 2024 | David Baker (1/2) | "for computational protein design" | B17 |
| 2024 | Demis Hassabis, John Jumper (1/4 each) | "for protein structure prediction" | B7, X3 |
| 2025 | Susumu Kitagawa, Richard Robson, Omar M. Yaghi (1/3 each) | "for the development of metal-organic frameworks" | M15 |
| 2026 | Henri B. Kagan, Kenso Soai (1/2 each) | "for the discovery of non-linear effects and autocatalysis in asymmetric organic synthesis" | X5, O9 |

The 2026 prize gives the books a story line that did not exist a year ago. A small excess of one hand in a catalyst can give a large excess in the product, and a product can catalyse its own formation. The idea belongs first in O6 and O9, then in X5, with its link to the origin of handedness in life. It does not tell us how life became one-handed.

## 13. Decisions of IUPAC, and the elements

### Top Ten Emerging Technologies in Chemistry

The lists are at [iupac.org/what-we-do/top-ten](https://iupac.org/what-we-do/top-ten/), and the list of 2026 is in the [announcement of 14 November 2026](https://iupac.org/iupac-announces-the-2026-top-ten-emerging-technologies-in-chemistry/). They are a guide to interest, not a measure of success.

| Year | The ten |
|---|---|
| 2020 | Aggregation-induced emission; artificial intelligence applied to chemistry; dual-ion batteries; high-pressure inorganic chemistry; liquid gating technology; macromonomers for better plastic recycling; microbiome and bioactive compounds; nanosensors; rapid diagnostics for testing; RNA vaccines |
| 2021 | Artificial humic matter from biomass; blockchain technology; chemiluminescence for biological use; chemical synthesis of RNA and DNA; semi-synthetic life; single cell metabolomics; sonochemical coatings; superwettability; sustainable production of ammonia; targeted protein degradation |
| 2022 | Aerogels; fibre batteries; film-based fluorescent sensors; liquid solar fuel synthesis; nanoparticle mega libraries; nanozymes; rational vaccines with SNA; sodium-ion batteries; textile displays; VR-enabled interactive modelling |
| 2023 | Artificial muscles; biological recycling of PET; chloride-mediated removal of ocean CO₂; depolymerisation; GPT language models in chemistry; low-sugar vaccination; phage therapy; photocatalytic hydrogen; synthetic electrochemistry; wearable sensors |
| 2024 | Active adsorption; aptamers; bioinspired nanofluidic iontronics; electrochemical nitrogen cycle; frustrated Lewis pairs; hydration lubrication; KRAS inhibitors; MXenes; neural network potentials; triboelectric nanogenerators |
| 2025 | Additive manufacturing; carbon dots; direct air capture; electrochemical carbon capture and conversion; multimodal foundation models for structure elucidation; nanochain biosensors; single-atom catalysis; synthetic cells; thermogelling polymers; xolography |
| 2026 | Biomass electrolysis; biomimetic vision sensor; chainmail catalysis; DNA origami; frontally polymerizable resins; mechanochemistry; molecular editing; photoactive colloids; ptychographic imaging; rechargeable metal-air batteries |

### Atomic weights

- **Gadolinium, lutetium, zirconium.** Released on 23 October 2024: Gd 157.249 ± 0.002 (was 157.25 ± 0.03), Lu 174.96669 ± 0.00005 (was 174.9668 ± 0.0001), Zr 91.222 ± 0.003 (was 91.224 ± 0.002). [IUPAC](https://iupac.org/standard-atomic-weights-of-three-technology-critical-elements-revised/).
- **Lead and others.** In 2021 the Commission changed lead, and with it F, Ho, Sc, Tb, Tm and Y. [CIAAW news](https://ciaaw.org/news.htm), [table report](https://www.usgs.gov/publications/standard-atomic-weights-elements-2021-iupac-technical-report).
- **The carbon isotope reference.** On 20 December 2024 the ratio ¹³C/¹²C of the VPDB standard became 0.011113 ± 0.000022. This matters for E10. The news page lists no later change. [CIAAW news](https://ciaaw.org/news.htm).

### Elements

- **The table has 118 elements.** The names of 113, 115, 117 and 118 date from 28 November 2016. The page of IUPAC reports no result yet of the project on what stands in group 3. [IUPAC](https://iupac.org/what-we-do/periodic-table-of-elements/).
- **Nobody has reported a confirmed atom of 119 or 120.** RIKEN has shot vanadium-51 at curium-248 since 2018, Dubna has shot titanium-50 at berkelium-249 since 2026, and Berkeley has shot titanium-50 at californium-249. Pages checked in 2026 list no atoms. [Row 8 page, secondary](https://www.periodicspiral.com/row-8/), [Ununennium, secondary](https://en.wikipedia.org/wiki/Ununennium), [Unbinilium, secondary](https://en.wikipedia.org/wiki/Unbinilium).
- **The titanium beam works.** Berkeley made two atoms of livermorium with titanium-50 and plutonium-244. Gates et al., "Toward the Discovery of New Elements", [*Phys. Rev. Lett.* 133, 172502 (2024)](https://doi.org/10.1103/PhysRevLett.133.172502).
- **Chemistry reached seaborgium again.** The first bond of Sg(CO)₆ is 4 ± 2 kJ/mol weaker than that of W(CO)₆, against the trend of the lighter group members. Yakushev et al., [*Nature* 658, 337 (2026)](https://doi.org/10.1038/s41586-026-11105-2).

## 14. What machine learning changed, and what held up

| Claim | Result | What held up |
|---|---|---|
| Structure of a single protein | AlphaFold 2, Jumper et al., [*Nature* 596, 583 (2021)](https://doi.org/10.1038/s41586-021-03819-2). The database holds [over 260 million predictions](https://alphafold.ebi.ac.uk/) | Yes. A prediction is a hypothesis with a confidence score, and disordered parts and several states of one protein stay hard |
| Structure of a complex with a ligand | AlphaFold 3, Abramson et al., [*Nature* 630, 493 (2024)](https://doi.org/10.1038/s41586-024-07487-w), with an [addendum of 27 November 2024](https://doi.org/10.1038/s41586-024-08416-7) | In part. Masters et al. question whether such models learn the physics of binding, [*Nat. Commun.* 16, 8854 (2025)](https://doi.org/10.1038/s41467-025-63947-5). The PoseBusters test found that learned docking tools gave poses that are not physical, [*Chem. Sci.* 15, 3130 (2024)](https://doi.org/10.1039/D3SC04185A) |
| Proteins made to order | RFdiffusion, [*Nature* 620, 1089 (2023)](https://doi.org/10.1038/s41586-023-06415-8); BindCraft, [*Nature* 646, 483 (2025)](https://doi.org/10.1038/s41586-025-09429-6); antibodies, [*Nature* 649, 183 (2025)](https://doi.org/10.1038/s41586-025-09721-5) | Yes for binders, after a laboratory screen |
| Enzymes from nothing | Serine hydrolases with k_cat/K_M up to 2.2 × 10⁵ M⁻¹ s⁻¹, Lauko et al., [*Science* 388, eadu2454 (2025)](https://doi.org/10.1126/science.adu2454); photocatalysts in designed proteins, [*Nature* 659, 1006 (2026)](https://doi.org/10.1038/s41586-026-11317-6) | A start. The 2026 catalysts still needed directed evolution |
| One potential for all elements | MACE-MP, [*J. Chem. Phys.* 163, 184110 (2025)](https://doi.org/10.1063/5.0297006); the OMol25 data, [arXiv 2505.08762](https://arxiv.org/abs/2505.08762); UMA, trained on about half a billion structures, [arXiv 2506.23971](https://arxiv.org/abs/2506.23971) | Yes as a fast first model. The error of the training data stays, and a user must test each new case |
| Ranking of new crystals | Matbench Discovery, [*Nat. Mach. Intell.* 7, 836 (2025)](https://doi.org/10.1038/s42256-025-01055-1) | A public test exists, which is the main gain |
| A learned functional | DM21, [*Science* 374, 1385 (2021)](https://doi.org/10.1126/science.abj6511); Skala, [arXiv 2506.14665](https://arxiv.org/abs/2506.14665) | Open. A [comment of 2022](https://doi.org/10.1126/science.abq3385) disputes how far DM21 generalises |
| Millions of new materials | GNoME, [*Nature* 624, 80 (2023)](https://doi.org/10.1038/s41586-023-06735-9); MatterGen, [*Nature* 639, 624 (2025)](https://doi.org/10.1038/s41586-025-08628-5) | Predicted compounds, not materials in a jar. Cheetham and Seshadri found little that is novel, credible and useful in a sample, [*Chem. Mater.* 36, 3490 (2024)](https://doi.org/10.1021/acs.chemmater.4c00643) |
| Language model agents | Coscientist, [*Nature* 624, 570 (2023)](https://doi.org/10.1038/s41586-023-06792-0); ChemCrow, [*Nat. Mach. Intell.* 6, 525 (2024)](https://doi.org/10.1038/s42256-024-00832-8); MOSAIC, [*Nature* 651, 107 (2026)](https://doi.org/10.1038/s41586-026-10131-4) | They can plan and run known kinds of reaction. ChemBench compares models with chemists, [*Nat. Chem.* 17, 1027 (2025)](https://doi.org/10.1038/s41557-025-01815-x) |
| Synthesis planning | RetroChimera, [*Nature* 660, 115 (2026)](https://doi.org/10.1038/s41586-026-11160-9); FlowER, which conserves electrons and mass, [*Nature* 645, 115 (2025)](https://doi.org/10.1038/s41586-025-09426-9) | In blind comparisons chemists preferred the RetroChimera routes to published references. That is preference, not yield |
| Laboratories that run alone | Mobile robots, [*Nature* 583, 237 (2020)](https://doi.org/10.1038/s41586-020-2442-2) and [*Nature* 635, 890 (2024)](https://doi.org/10.1038/s41586-024-08173-7); closed-loop perovskite cells, [*Nature* 653, 707 (2026)](https://doi.org/10.1038/s41586-026-10482-y) | Yes for optimisation with a clear signal. Weak where the analysis of the product is hard, as the A-Lab case shows |
| Drugs | Halicin, [*Cell* 180, 688 (2020)](https://doi.org/10.1016/j.cell.2020.01.021); generated antibiotics, [*Cell* 188, 5962 (2025)](https://doi.org/10.1016/j.cell.2025.07.033); rentosertib in a phase 2a trial, [*Nat. Med.* 31, 2602 (2025)](https://doi.org/10.1038/s41591-025-03743-2) | Early. A phase 2a trial is small |

Three lessons belong in F10, Q10, X2 and X3. First, a random split of data gives a score that is too good. Kapoor and Narayanan describe such leaks over many sciences, [*Patterns* 4, 100804 (2023)](https://doi.org/10.1016/j.patter.2023.100804). Second, "new to the model" is not "new to chemistry". Third, the slow step is still measurement: a structure, a yield, a purity.

Open problems: models that know when they are wrong; long-range forces, charge and spin in general potentials; reaction data with failures in them; a fair test of an autonomous laboratory.

## 15. The shelves

### S and F: school chemistry, foundations and methods

- **Constants.** The CODATA values of 2022 are the ones to print. Mohr et al., [*Rev. Mod. Phys.* 97, 025002 (2025)](https://doi.org/10.1103/RevModPhys.97.025002).
- **The number of known substances.** The CAS Registry holds more than 300 million. [CAS](https://www.cas.org/about/cas-content).
- **Open reaction data.** Kearnes et al., "The Open Reaction Database", [*J. Am. Chem. Soc.* 143, 18820 (2021)](https://doi.org/10.1021/jacs.1c09820).
- **New words.** IUPAC published recommendations in 2025 on the basic classes of polymerization, and works on valence and on a definition of single-atom catalysis. [*Chemistry International*](https://iupac.org/etoc-chemistry-international-oct-dec-2026/).

Open: how to teach judgement when a language model writes a fluent and wrong mechanism. Section 2 has the education research.

### P: physical chemistry

- **Two liquids in cold water.** Kim et al. saw a transition between a dense and a light liquid under pressure, [*Science* 370, 978 (2020)](https://doi.org/10.1126/science.abb9385). The critical point itself is still argued about.
- **Plastic ice.** Neutrons show ice VII in which molecules turn while they stay on their sites. Rescigno et al., [*Nature* 640, 662 (2025)](https://doi.org/10.1038/s41586-025-08750-4).
- **Attosecond X-rays in liquid water.** Li et al., [*Science* 383, 1118 (2024)](https://doi.org/10.1126/science.adn6059).
- **Chemistry near absolute zero.** Every product state of one reaction was counted, [*Nature* 593, 379 (2021)](https://doi.org/10.1038/s41586-021-03459-6), and molecules of four atoms were made from pairs, [*Nature* 626, 283 (2024)](https://doi.org/10.1038/s41586-023-06986-6).
- **Partial charges from an experiment.** Electron diffraction of crystals gives them. Mahmoudi et al., [*Nature* 645, 88 (2025)](https://doi.org/10.1038/s41586-025-09405-0).
- **Reactions in infrared cavities: disputed.** Two groups could not repeat reported rate changes, [*J. Chem. Phys.* 154, 191103 (2021)](https://doi.org/10.1063/5.0046307) and [155, 241103 (2021)](https://doi.org/10.1063/5.0077549). Another reports an effect, [*Science* 380, 1165 (2023)](https://doi.org/10.1126/science.ade7147).
- **Hydrogen peroxide in water droplets: disputed.** Gallo et al. trace its origin and argue against a special water surface, [*Chem. Sci.* 13, 2574 (2022)](https://doi.org/10.1039/D1SC06465G).

Open: the structure of water at an electrode, a tested theory of cavity chemistry, rates in the condensed phase from first principles.

### Q: quantum and computational chemistry

- **Crystal structure prediction.** The seventh blind test reports generation, [*Acta Cryst.* B80, 517 (2024)](https://doi.org/10.1107/S2052520624007492), and ranking, [B80, 548 (2024)](https://doi.org/10.1107/S2052520624008679), as separate skills.
- **Quantum computers.** A hybrid run of a quantum processor and a supercomputer treated active spaces beyond exact diagonalization, [*Sci. Adv.* 11, eadu9991 (2025)](https://doi.org/10.1126/sciadv.adu9991). A book should call it a demonstration, not an advantage.
- **The target moved.** Lee et al. found no evidence for a general exponential advantage in ground states, [*Nat. Commun.* 14, 1952 (2023)](https://doi.org/10.1038/s41467-023-37587-6). Zhai et al. then solved the standard model of the nitrogenase cofactor to chemical accuracy on classical machines, [*Sci. Adv.* 12, eaeg7106 (2026)](https://doi.org/10.1126/sciadv.aeg7106).

Open: a functional that is right for the right reason, strong correlation with dynamics, error bars on a calculated energy.

### A: analytical chemistry

- **Atoms seen in a protein by cryo-electron microscopy.** Yip et al., [*Nature* 587, 157 (2020)](https://doi.org/10.1038/s41586-020-2833-4). In 2025 the method showed networks of water in folded RNA, [*Nature* 642, 250 (2025)](https://doi.org/10.1038/s41586-025-08855-w).
- **Nanoplastics counted one by one.** Qian et al. used Raman microscopy on bottled water, [*PNAS* 121, e2300582121 (2024)](https://doi.org/10.1073/pnas.2300582121).
- **Atom-at-a-time identification.** Molecules of actinium and nobelium were named by their mass, [*Nature* 644, 376 (2025)](https://doi.org/10.1038/s41586-025-09342-y).
- **Many reactions in one flask.** Mass spectra act as bar codes that follow many reactions at once, [*Nature* 636, 374 (2024)](https://doi.org/10.1038/s41586-024-08211-4).

Open: structure from a spectrum with no reference compound, and a shared standard for micro- and nanoplastics.

### I: inorganic chemistry

- **Hexanitrogen.** A neutral N₆ molecule was made and seen by spectroscopy, [*Nature* 642, 356 (2025)](https://doi.org/10.1038/s41586-025-09032-9). An aromatic N₆ ring with charge 4− exists in a potassium compound under high pressure, [*Nat. Chem.* 15, 641 (2023)](https://doi.org/10.1038/s41557-023-01148-7).
- **The f elements.** Bond length and spectra of an einsteinium complex, [*Nature* 590, 85 (2021)](https://doi.org/10.1038/s41586-020-03179-3); promethium in solution, [*Nature* 629, 819 (2024)](https://doi.org/10.1038/s41586-024-07267-6); berkelocene, [*Science* 387, 974 (2025)](https://doi.org/10.1126/science.adr3346); a uranium carbyne of the Fischer type, [*Nat. Chem.* (2026)](https://doi.org/10.1038/s41557-026-02260-0).
- **A magnet of one molecule at 100 K.** A dysprosium complex shows soft hysteresis up to that temperature, [*Nature* 643, 125 (2025)](https://doi.org/10.1038/s41586-025-09138-0). A single carbene molecule links its spin to light, [*Nature* 658, 1153 (2026)](https://doi.org/10.1038/s41586-026-11147-6).
- **Silicon in place of carbon.** Two groups made aromatic rings of five silicon atoms, [*Science* 391, 579 (2026)](https://doi.org/10.1126/science.aed1802) and [391, 587 (2026)](https://doi.org/10.1126/science.aed0168).
- **Superconducting hydrides.** Three groups report onset above 250 K in lanthanum-scandium hydrides near 200 GPa and above: [Song et al.](https://doi.org/10.1038/s41586-026-11438-y) (onset above 270 K), [Wu et al.](https://doi.org/10.1038/s41586-026-11437-z) (zero resistance up to about 236 K), [Du et al.](https://doi.org/10.1038/s41586-026-11367-w) (onset 258 to 267 K), all *Nature*, 16 December 2026. The third abstract says that another study did not reproduce the state. The structure is not agreed: one group finds a hexagonal phase, another a cubic one.
- **Nitrogen fixation.** Molybdenum complexes with samarium diiodide and water make ammonia at room temperature, [*Nature* 568, 536 (2019)](https://doi.org/10.1038/s41586-019-1134-2). A marine alga has an organelle that fixes nitrogen, [*Science* 384, 217 (2024)](https://doi.org/10.1126/science.adk1075).

Open: how nitrogenase binds N₂, a molecular magnet above 100 K with a hard loop, hydride superconductors at low pressure.

### O: organic chemistry

- **Skeletal editing.** Nitrogen into indoles, [*Science* 377, 1104 (2022)](https://doi.org/10.1126/science.add1383); carbon out of azaarenes, [*Science* 376, 527 (2022)](https://doi.org/10.1126/science.abo4282); carbon to nitrogen, [*Nature* 623, 77 (2023)](https://doi.org/10.1038/s41586-023-06613-4) and [*Nat. Chem.* 17, 1750 (2025)](https://doi.org/10.1038/s41557-025-01904-x); a carbonyl to sulfur, [*Science* 388, 1436 (2025)](https://doi.org/10.1126/science.adx2723).
- **Bonds that broke the rules of the textbook.** Alkenes at a bridgehead (anti-Bredt), [*Science* 386, eadq3519 (2024)](https://doi.org/10.1126/science.adq3519); alkenes with pyramidal carbon, [*Nat. Chem.* 18, 913 (2026)](https://doi.org/10.1038/s41557-025-02055-9); a carbon-carbon σ bond of one electron, [*Nature* 634, 347 (2024)](https://doi.org/10.1038/s41586-024-07965-1). Bredt's rule becomes a statement about stability, not a ban.
- **Organocatalysts act on alkanes.** A confined acid opens cyclopropanes with high selectivity, [*Science* 386, 225 (2024)](https://doi.org/10.1126/science.adp9061).
- **Synthesis chosen by calculation.** Routes to 25 picrotoxanes came from a virtual library, [*Nature* 638, 980 (2024)](https://doi.org/10.1038/s41586-024-08538-y).
- **Molecular motors with chemical fuel.** Rotation about one bond, [*Nature* 604, 80 (2022)](https://doi.org/10.1038/s41586-022-04450-5), then a gel that contracts and expands, [*Nature* 637, 594 (2025)](https://doi.org/10.1038/s41586-024-08288-x).
- **Sugars by machine.** Glycans up to a 1,080-mer, [*Nat. Synth.* 1, 854 (2022)](https://doi.org/10.1038/s44160-022-00171-9).
- **Peptides from N to C.** A continuous method couples unprotected amino acids in the direction of the ribosome, [*Nature* (2026)](https://doi.org/10.1038/s41586-026-11448-w).
- **A molecule with a half twist.** A ring of 13 carbon atoms on a surface has electrons with half-Möbius topology, [*Science* 392, eaea3321 (2026)](https://doi.org/10.1126/science.aea3321).

Open: swap any atom for any other late in a synthesis, general conditions that need no search, selective chemistry on C-H bonds that differ little.

### B: biochemistry, chemical biology, medicines

- **Medicines that remove a protein.** The PROTAC vepdegestrant was compared with fulvestrant in a phase 3 trial in breast cancer, [*N. Engl. J. Med.* 393, 556 (2025)](https://doi.org/10.1056/NEJMoa2505725). The FDA approved it on 1 May 2026, for tumours with a mutation in the gene *ESR1*, [FDA](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2026).
- **RAS is a drug target.** Daraxonrasib in pancreatic cancer, [*N. Engl. J. Med.* 395, 325 (2026)](https://doi.org/10.1056/NEJMoa2605555), approved on 26 August 2026 (same FDA list).
- **Obesity medicines.** Tirzepatide, [*N. Engl. J. Med.* 387, 205 (2022)](https://doi.org/10.1056/NEJMoa2206038). The FDA list of 2026 has orforglipron, an oral medicine (1 April), and cagrilintide with semaglutide (17 December).
- **Gene editing in patients.** Exagamglogene for sickle cell disease, [*N. Engl. J. Med.* 390, 1649 (2024)](https://doi.org/10.1056/NEJMoa2309676), and one editor made for one child, [392, 2235 (2025)](https://doi.org/10.1056/NEJMoa2504747).
- **Virus medicines.** Nirmatrelvir, [*Science* 374, 1586 (2021)](https://doi.org/10.1126/science.abl4784). Lenacapavir twice a year prevented HIV infection in a large trial, [*N. Engl. J. Med.* 391, 1179 (2024)](https://doi.org/10.1056/NEJMoa2407001).
- **Antibiotics.** Zosurabalpin attacks the transport of lipopolysaccharide, [*Nature* 625, 566 (2024)](https://doi.org/10.1038/s41586-023-06873-0).
- **Radioactive medicines.** Lutetium-177 bound to a PSMA ligand, [*N. Engl. J. Med.* 385, 1091 (2021)](https://doi.org/10.1056/NEJMoa2107322).

Open: a rule for how glue molecules join two proteins, delivery of RNA beyond the liver, a rate as good as nature's in a designed enzyme.

### M: polymers and materials

- **Frameworks at work.** CALF-20 takes CO₂ from flue gas, [*Science* 374, 1464 (2021)](https://doi.org/10.1126/science.abi7281). COF-999 takes it from open air, [*Nature* 635, 96 (2024)](https://doi.org/10.1038/s41586-024-08080-x).
- **Batteries.** A solid conductor for thick electrodes, [*Science* 381, 50 (2023)](https://doi.org/10.1126/science.add7138); a solid-state sodium cell with no anode at the start, [*Nat. Energy* (2024)](https://doi.org/10.1038/s41560-024-01569-9); a sodium-sulfur cell of the 3.6 V class, [*Nature* 649, 353 (2026)](https://doi.org/10.1038/s41586-025-09867-2). CATL states 175 Wh/kg for its sodium-ion cell, and a passenger car with it was shown in February 2026. These are company figures, [secondary](https://en.wikipedia.org/wiki/Sodium-ion_battery).
- **New carbon and new sheets.** Diamond grown from liquid metal at 1 atm, [*Nature* 629, 348 (2024)](https://doi.org/10.1038/s41586-024-07339-7); bulk hexagonal diamond, [*Nature* 644, 370 (2025)](https://doi.org/10.1038/s41586-025-09343-x); sheets of gold one atom thick, [*Nat. Synth.* 3, 744 (2024)](https://doi.org/10.1038/s44160-024-00518-4); MXenes made directly, [*Science* 379, 1242 (2023)](https://doi.org/10.1126/science.add9204); a metallic ribbon of rings of five and seven carbon atoms, [*Nature* 658, 1176 (2026)](https://doi.org/10.1038/s41586-026-11202-2).
- **Spin chains from nanographenes.** [*Nat. Mater.* 24, 722 (2025)](https://doi.org/10.1038/s41563-025-02166-1).
- **Tough alloys in the cold.** CrCoNi alloys at 20 K, [*Science* 378, 978 (2022)](https://doi.org/10.1126/science.abp8070).
- **Plastics made to come apart.** Polyhydroxyalkanoates that are tough and return to monomer, [*Science* 380, 64 (2023)](https://doi.org/10.1126/science.adg4520).

Open: the lifetime of perovskite cells outdoors, dendrites in solid electrolytes, polymers that are strong in use and gone at the end.

### E: environment, Earth, food, space

- **PFAS can be broken.** Under mild conditions for the carboxylic acids, [*Science* 377, 839 (2022)](https://doi.org/10.1126/science.abm8868); with light, [*Nature* 635, 610 (2024)](https://doi.org/10.1038/s41586-024-08179-1); by milling with return of the fluoride, [*Nature* 640, 100 (2025)](https://doi.org/10.1038/s41586-025-08698-5). The sea sends PFAS back to the air, [*Sci. Adv.* 10, eadl1026 (2024)](https://doi.org/10.1126/sciadv.adl1026). Trifluoroacetic acid, the smallest of them, collects in water, [*Environ. Sci. Technol.* 58, 19925 (2024)](https://doi.org/10.1021/acs.est.4c06189).
- **Tyres and salmon.** An oxidation product of a rubber additive kills coho salmon, [*Science* 371, 185 (2021)](https://doi.org/10.1126/science.abd6951).
- **Chemicals in plastics.** An inventory lists 16,325 substances, of which more than 4,200 are of concern, [*Nature* 643, 349 (2025)](https://doi.org/10.1038/s41586-025-09184-8).
- **Molecules in space.** A four-ring aromatic nitrile, [*Science* 386, 810 (2024)](https://doi.org/10.1126/science.adq6391); ammonia and amino acids, [*Nat. Astron.* 9, 199 (2025)](https://doi.org/10.1038/s41550-024-02472-9), and sugars, [*Nat. Geosci.* 19, 19 (2025)](https://doi.org/10.1038/s41561-025-01838-6), in the samples of the asteroid Bennu.
- **Smell.** The first structure of a human odorant receptor with its molecule, [*Nature* 615, 742 (2023)](https://doi.org/10.1038/s41586-023-05798-y), and a learned map from structure to odour, [*Science* 381, 999 (2023)](https://doi.org/10.1126/science.ade4401).
- **Art and old technology.** The ground layer of the *Mona Lisa*, [*J. Am. Chem. Soc.* 145, 23205 (2023)](https://doi.org/10.1021/jacs.3c07000); hot mixing in Roman concrete, [*Sci. Adv.* 9, eadd1602 (2023)](https://doi.org/10.1126/sciadv.add1602).
- **Hydrogen in rock.** A model gives a large resource with a wide error, [*Sci. Adv.* 10, eado0955 (2024)](https://doi.org/10.1126/sciadv.ado0955).
- **Methane.** The budget for 2000 to 2020, [*Earth Syst. Sci. Data* 17, 1873 (2025)](https://doi.org/10.5194/essd-17-1873-2025).

Open: the effect of nanoplastics on health, the size of the methane source in wetlands, a measurement that shows how long added alkalinity holds CO₂ in the sea.

### T: technology, catalysis, industry

- **Ammonia from lithium cells.** A flow cell, [*Science* 379, 707 (2023)](https://doi.org/10.1126/science.adf4403), then long operation, [*Nature* 629, 92 (2024)](https://doi.org/10.1038/s41586-024-07276-5). Controls with ¹⁵N are the rule, [*Nature* 570, 504 (2019)](https://doi.org/10.1038/s41586-019-1260-x).
- **Less iridium.** Single iridium atoms on manganese oxide, [*Science* 384, 666 (2024)](https://doi.org/10.1126/science.adg5193).
- **Copper changes while it works.** Its surface moves during CO₂ reduction, [*Nat. Catal.* 6, 837 (2023)](https://doi.org/10.1038/s41929-023-01009-z).
- **Polyolefins back to propylene.** [*Science* 377, 1561 (2022)](https://doi.org/10.1126/science.add1088) and, with cheap metals, [385, 1322 (2024)](https://doi.org/10.1126/science.adq7316).
- **Enzymes for PET.** [*Nature* 580, 216 (2020)](https://doi.org/10.1038/s41586-020-2149-4) and [604, 662 (2022)](https://doi.org/10.1038/s41586-022-04599-z). Enzymes for polyethylene are another matter: a review in 2026 calls the evidence ambiguous, [*Nature* 657, 611 (2026)](https://doi.org/10.1038/s41586-026-10918-5).
- **Cement in a steel furnace.** Old cement paste becomes clinker again in the slag, [*Nature* 629, 1055 (2024)](https://doi.org/10.1038/s41586-024-07338-8).
- **Fluorine without hydrogen fluoride.** Fluorspar activated by milling, [*Science* 381, 302 (2023)](https://doi.org/10.1126/science.adi1557).
- **Conditions found in a closed loop.** General conditions for a Suzuki coupling, [*Science* 378, 399 (2022)](https://doi.org/10.1126/science.adc8743).

Open: ammonia at a cost and scale that farms can use, a membrane or solvent for air capture that lasts, a use for mixed plastic waste.

### X: frontiers

- **A ribozyme that makes itself.** An RNA of 45 units makes its complement and a copy of itself, in separate reactions, with yields of about 0.2% in 72 days. Gianni et al., [*Science* 391, 1022 (2026)](https://doi.org/10.1126/science.adt2760).
- **RNA meets amino acids in water.** Thioesters load RNA and then form peptides, [*Nature* 644, 933 (2025)](https://doi.org/10.1038/s41586-025-09388-y).
- **Handedness from a magnetic surface.** An RNA precursor crystallised on magnetite in one hand, [*Sci. Adv.* 9, eadg8274 (2023)](https://doi.org/10.1126/sciadv.adg8274). The spin effect behind it is seen in single molecules, [*Science* 382, 197 (2023)](https://doi.org/10.1126/science.adj5328), but theory does not fully explain it, [*Sci. Adv.* 12, eaec7069 (2026)](https://doi.org/10.1126/sciadv.aec7069).
- **Networks that compute.** The formose reaction works as a reservoir computer, [*Nature* 631, 549 (2024)](https://doi.org/10.1038/s41586-024-07567-x).

Open: a chemical system that copies, varies and is selected with no help; the first bias of hand; an industry with no fossil carbon.

## 16. Retractions and disputes

| Case | State in December 2026 |
|---|---|
| Room-temperature superconductivity in a C-S-H material, Snider et al., [*Nature* 586, 373 (2020)](https://doi.org/10.1038/s41586-020-2801-z) | [Retracted, 26 September 2022](https://doi.org/10.1038/s41586-022-05294-9) |
| The same in N-doped lutetium hydride, [*Nature* 615, 244 (2023)](https://doi.org/10.1038/s41586-023-05742-0) | [Retracted, 7 November 2023](https://doi.org/10.1038/s41586-023-06774-2). Other work found no such state, [*Nature* 620, 72 (2023)](https://doi.org/10.1038/s41586-023-06162-w). The university of Ranga Dias found misconduct, [secondary](https://en.wikipedia.org/wiki/Ranga_P._Dias) |
| Yttrium hydride at 262 K and MnS₂ under pressure, *Phys. Rev. Lett.* (2021) | Retracted, [13 June 2024](https://doi.org/10.1103/PhysRevLett.132.249901) and [15 August 2023](https://doi.org/10.1103/PhysRevLett.131.079902) |
| LK-99, a superconductor at room temperature and pressure, [arXiv 2307.12008](https://arxiv.org/abs/2307.12008) | Not reproduced, [arXiv 2308.03544](https://arxiv.org/abs/2308.03544). Copper sulfide as an impurity explains the jump in resistance, [arXiv 2308.04353](https://arxiv.org/abs/2308.04353), and pure crystals insulate, [arXiv 2308.06256](https://arxiv.org/abs/2308.06256) |
| A-Lab, 41 new materials in 17 days, [*Nature* 624, 86 (2023)](https://doi.org/10.1038/s41586-023-06734-w) | A re-analysis found no new material, [*PRX Energy* 3, 011002 (2024)](https://doi.org/10.1103/PRXEnergy.3.011002). The [correction of 19 January 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12872444/) removes "novel" from the title, keeps 36 of 40 reported successes, and says that the materials were "new to the prediction platform, not necessarily new to science" |
| Life that uses arsenic for phosphorus, [*Science* 332, 1163 (2011)](https://doi.org/10.1126/science.1197258) | [Retracted, 24 July 2025](https://doi.org/10.1126/science.adu5488). The authors disagree, and no misconduct was found, [secondary](https://en.wikipedia.org/wiki/GFAJ-1) |
| Electrochemical ammonia with no ¹⁵N control | Contamination gives false results, [*Nat. Commun.* 11, 5546 (2020)](https://doi.org/10.1038/s41467-020-19130-z) |
| A Suzuki coupling with an amine and no metal, *Nat. Catal.* (2021) | [Retracted, 8 December 2021](https://doi.org/10.1038/s41929-021-00726-7) |
| A universal descriptor for single-atom catalysts, *Nat. Catal.* (2018) | [Retracted, 27 February 2024](https://doi.org/10.1038/s41929-024-01125-4), after a convergence error. A [new version](https://doi.org/10.1038/s41929-023-01106-z) replaces it |
| Bulk γ-graphyne, *Nat. Synth.* 1, 449 (2022) | [Retracted, 2 September 2024](https://doi.org/10.1038/s44160-024-00627-0) |
| Metallic conduction in two frameworks, *J. Am. Chem. Soc.* | Retracted in April 2025, [first](https://doi.org/10.1021/jacs.4c13151) and [second](https://doi.org/10.1021/jacs.5c00681) |
| Solvent polarity under vibrational strong coupling, *J. Am. Chem. Soc.* | [Retracted, 22 October 2024](https://doi.org/10.1021/jacs.4c12901) |
| Strecker synthesis with a cyclic dipeptide, *J. Am. Chem. Soc.* (1996) | [Retracted, 29 June 2023](https://doi.org/10.1021/jacs.3c03705). Do not use it as the first example in O19 or X5 |
| A reaction watched through the spin of one molecule, *Nat. Chem.* (2023) | [Retracted, 11 November 2026](https://doi.org/10.1038/s41557-026-02320-5), over the data. Some authors disagree |
| An iron(III) complex with two kinds of emission, *Nat. Chem.* (2023) | [Retracted, 21 December 2026](https://doi.org/10.1038/s41557-026-02335-y). The second emission came from an impurity |
| Dark oxygen from nodules on the sea floor, [*Nat. Geosci.* 17, 737 (2024)](https://doi.org/10.1038/s41561-024-01480-8) | Disputed, a possible artefact, [secondary](https://en.wikipedia.org/wiki/Dark_oxygen) |
| Microplastics in human brains, [*Nat. Med.* 31, 1114 (2025)](https://doi.org/10.1038/s41591-024-03453-1) | [Corrected in 2025](https://doi.org/10.1038/s41591-025-03675-x) for figures and method text. No standard method exists, [secondary](https://en.wikipedia.org/wiki/Microplastics_and_human_health). Quote no mass per brain as a fact |

These cases teach one lesson in F13 and X8: ask for the control that could have shown the claim false.

## 17. Policy that changes chemistry

- **PFAS in the European Union: not law yet.** Five countries proposed a general restriction on 13 January 2023. The risk committee of ECHA adopted its [opinion](https://www.echa.europa.eu/-/echa-s-risk-assessment-committee-adopts-its-opinion-on-pfas-restriction-proposal) in March 2026. The committee for social and economic analysis followed on 19 November 2026 and supports a ban with exceptions for named uses ([trade source](https://www.kemxpro.com/en/resources/articles/pfas-european-court-of-auditors-special-report-31-2026-and-seac-s-final-opinion-on-the-uni), [industry source](https://www.fluorocarbons.org/news/november-2026-status-of-pfas-restriction-where-seac-stands-and-what-comes-next/)). The Commission must now write the legal text.
- **PFAS in drinking water in the United States.** The rule of 2024 sets 4.0 parts per trillion for PFOA and for PFOS, and 10 for PFHxS, PFNA and HFPO-DA. On 18 May 2026 the agency proposed more time, to 2031, for the first two, and proposed to withdraw the limits for the others. These are proposals. [EPA](https://www.epa.gov/sdwa/and-polyfluoroalkyl-substances-pfas).
- **Plastics: no treaty.** The United Nations gave the mandate in March 2022. The session in Geneva ended on 15 August 2025 with no agreement. A session on 7 February 2026 elected a new chair, Julio Cordano of Chile, [CIEL](https://www.ciel.org/news/inc-5-3-reaction/). The next is planned for March 2027, [secondary](https://meridianaffairs.org/research/plastics-treaty-road-to-inc-5-4).
- **Critical raw materials.** The European act came into force on 23 May 2024. Its marks for 2030 are 10% of yearly use from extraction in the Union, 40% from processing, 25% from recycling, and not more than 65% from one outside country. [European Commission](https://single-market-economy.ec.europa.eu/sectors/raw-materials/areas-specific-interest/critical-raw-materials/critical-raw-materials-act_en).
- **Export controls.** China controlled gallium from August 2023, and banned its export to the United States in December 2024. It lifted that ban for one year in November 2025. [USGS, gallium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf). Controls on rare earths began in April 2025, [USGS, rare earths](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf). The Democratic Republic of the Congo stopped cobalt exports in February 2025 and set quotas in October, [USGS, cobalt](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf).
- **Methane.** The Global Methane Pledge of 2021 asks for a cut of 30% from 2020 to 2030. More than 100 countries signed, and in 2025 the world was off course. [Secondary](https://en.wikipedia.org/wiki/Global_Methane_Pledge).
- **Ozone and refrigerants.** The Kigali Amendment on hydrofluorocarbons has been in force since 1 January 2019. The assessment of 2022 expects ozone at the level of 1980 by about 2040 for most of the world, 2045 over the Arctic and 2066 over the Antarctic. [Secondary](https://en.wikipedia.org/wiki/Montreal_Protocol).
- **The Chemical Weapons Convention.** It has 193 States Parties. All 72,304 tonnes of declared stockpiles were destroyed by July 2023, [OPCW](https://www.opcw.org/media-centre/opcw-numbers). The rights of Syria in the organisation came back in July 2026, [OPCW](https://www.opcw.org/media-centre/featured-topics/opcw-and-syria).
- **Nerve agents in the news.** In October 2020 the OPCW confirmed an agent of the Novichok group in samples from Alexei Navalny, [secondary](https://en.wikipedia.org/wiki/Poisoning_of_Alexei_Navalny). On 14 February 2026 five European governments said that their laboratories had found the toxin epibatidine in samples from him after his death, [joint statement](https://www.gov.uk/government/news/joint-statement-by-the-uk-sweden-france-germany-and-the-netherlands-on-alexei-navalnys-death). Russia denies this. F15 and A10 must give it as a statement by governments, and must give no chemistry of the agents beyond mechanism of harm, detection and care.
- **Mirror life.** In December 2024, 38 scientists asked that nobody make a mirror bacterium, unless new evidence shows that it is safe. Adamala et al., [*Science* 386, 1351 (2024)](https://doi.org/10.1126/science.ads9158). The Scientific Advisory Board of the United Nations published a [brief](https://www.un.org/scientific-advisory-board/sites/default/files/2026-03/Mirror_Life_Brief_English-18.pdf) in March 2026. X1, X5 and B21 give the debate only.

## 18. Numbers of the industry

The letter e marks an estimate by the source. The sheets of the United States Geological Survey (USGS) are the *Mineral Commodity Summaries* of 2026.

| Quantity | Value | Year | Source |
|---|---|---|---|
| Ammonia, as contained nitrogen | 156 Mt; 160 Mt e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nitrogen.pdf) |
| Cement | 3.9 Gt; 3.8 Gt e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cement.pdf) |
| Raw steel | 1,880 Mt; 1,900 Mt e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-iron-steel.pdf) |
| Lime | 421 Mt; 420 Mt e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lime.pdf) |
| Plastics made | 460 Mt | 2019 | [Our World in Data](https://ourworldindata.org/plastic-pollution) |
| Growth of plastics production | 4.1% | 2024 | [Plastics Europe](https://plasticseurope.org/knowledge-hub/plastics-the-fast-facts-2025/) |
| Lithium, without the United States | 222,000 t; 290,000 t e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf) |
| Cobalt from mines | 302,000 t; 310,000 t e | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cobalt.pdf) |
| Rare earth oxides from mines | 380,000 t; 390,000 t e, of which China 270,000 t | 2024; 2025 | [USGS](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf) |
| CO₂ from fossil sources | 10.5 ± 0.5 Gt of carbon, 1.2% more than 2024 | 2025 | [Global Carbon Budget 2026, preprint](https://essd.copernicus.org/preprints/essd-2026-895/) |
| The same, forecast | 0.4% less (from 1.5% less to 0.6% more) | 2026 | Same preprint |
| CO₂ in air, yearly mean | 425.6 ppm; 427.7 ppm forecast | 2025; 2026 | Same preprint |
| CO₂ from steelmaking | 7% to 8% of the human total | not given | [Secondary](https://en.wikipedia.org/wiki/Green_steel) |
| Electricity from the sun | 2,143 TWh; 2,779 TWh, more than wind (2,713 TWh) | 2024; 2025 | [Our World in Data](https://ourworldindata.org/grapher/electricity-prod-source-stacked) |
| Price of a solar module | US$0.12 per watt | 2025 | [Our World in Data](https://ourworldindata.org/grapher/solar-pv-prices) |
| Price of a lithium-ion pack | US$108 per kWh, 8% less than 2024 | 2025 | [BloombergNEF](https://about.bnef.com/insights/clean-transport/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour-despite-rising-metal-prices-bloombergnef/) |
| Perovskite-silicon tandem cell, record | 35.5%, LONGi, area not stated | July 2026 | [pv magazine](https://www.pv-magazine.com/2026/07/15/longi-sets-new-world-record-with-35-5-efficient-perovskite-silicon-tandem-cell/) |
| Capture from air | Cost above US$1,000 per tonne of CO₂ | 2025 | [Secondary](https://en.wikipedia.org/wiki/Direct_air_capture) |

Two warnings for the writers. The ammonia figure counts nitrogen, not NH₃: multiply by 17.03/14.01 to get about 194 Mt of ammonia for 2025. And 1 t of carbon is 3.66 t of CO₂, so 10.5 Gt of carbon is about 38.5 Gt of CO₂.

## 19. Forty things that must be in the books because they are new since 2020

The code is the home volume in *roadmap/tools/catalogue.py*. The source of each item is in the sections above, under the shelf or the table named by its subject.

| No | What is new | Home |
|---|---|---|
| 1 | Protein structure from sequence as a daily tool, with confidence scores | B7 |
| 2 | Models of whole complexes, and the tests that they fail | X3 |
| 3 | Proteins and antibodies designed by diffusion models | B17 |
| 4 | Enzymes designed from nothing, and their gap to nature | B18 |
| 5 | Interatomic potentials for almost all elements | Q10 |
| 6 | Learned density functionals, and the dispute about them | Q14 |
| 7 | Data leakage as a named error in chemical machine learning | F10 |
| 8 | Language model agents that plan and run reactions | X2 |
| 9 | Synthesis planning that conserves electrons and mass | F9 |
| 10 | The A-Lab case: how to test a claim of a new material | X8 |
| 11 | Classical solution of the nitrogenase cofactor model, and what remains for quantum computers | Q11 |
| 12 | The seventh blind test of crystal structure prediction | Q7 |
| 13 | Skeletal editing of rings | O17 |
| 14 | Anti-Bredt alkenes | O7 |
| 15 | A carbon-carbon σ bond of one electron | Q1 |
| 16 | Asymmetric amplification and autocatalysis, the prize of 2026 | O9 |
| 17 | Motors driven by chemical fuel, and a gel that they move | O20 |
| 18 | Automated synthesis of long glycans | O21 |
| 19 | Neutral hexanitrogen | I5 |
| 20 | Aromatic rings of five silicon atoms | I10 |
| 21 | Berkelocene and the einsteinium complex | I8 |
| 22 | The bond energy of Sg(CO)₆ and the titanium-50 route to heavy elements | I12 |
| 23 | A molecular magnet with hysteresis to 100 K | I14 |
| 24 | Lanthanum-scandium hydrides, with their pressure in the same sentence | I15 |
| 25 | Plastic ice VII | P23 |
| 26 | Attosecond X-ray work on liquid water | P16 |
| 27 | Molecules of four atoms in an ultracold gas | P22 |
| 28 | Single atoms seen in a protein by cryo-electron microscopy | A14 |
| 29 | The new isotope ratio of the VPDB standard, and new atomic weights | E10 |
| 30 | Degraders, from the idea to an approved PROTAC | B22 |
| 31 | Gene editing as an approved medicine, and an editor for one child | B20 |
| 32 | Incretin medicines, and one that is an oral small molecule | B26 |
| 33 | Destruction of PFAS under mild conditions, and trifluoroacetic acid as a new concern | E14 |
| 34 | The tyre chemical that kills salmon | E6 |
| 35 | Sugars, amino acids and ammonia in the samples of Bennu | E9 |
| 36 | Frameworks that take CO₂ from flue gas and air | T21 |
| 37 | Sodium-ion cells in a car, and sodium cells with no anode at the start | M13 |
| 38 | Ammonia from lithium cells, with isotope controls | T20 |
| 39 | Clinker made again in a steel furnace | M24 |
| 40 | A ribozyme of 45 units that makes its own copy, and thioesters that load RNA | X1 |

## 20. Claims not to repeat

- **"Room-temperature superconductor"** for C-S-H, lutetium hydride or LK-99. For the hydrides of 2026, always give the pressure, near 200 GPa and above, and say that the structure is not agreed.
- **"AI discovered millions of new materials."** Say "predicted compounds". Do not say that A-Lab made 41 new materials. Say what its correction says.
- **"AlphaFold solved protein folding."** It predicts structures. It does not give the path of folding.
- **"Quantum computers already beat classical chemistry codes."** No source that we read shows this.
- **"The next element has been made."** The table ends at 118 in December 2026.
- **"Life can use arsenic in its DNA."** The paper is retracted.
- **"Electrochemical ammonia works in water at room temperature"** from a paper that shows no ¹⁵N control and no blank.
- **"Our brains hold a spoon of plastic."** The study has a correction, and no standard method exists for nanoplastics in tissue.
- **"Worms and enzymes eat polyethylene."** The evidence for polymers with a carbon backbone is ambiguous.
- **"Nodules on the sea floor make oxygen."** Give it as a dispute, with the possible artefact.
- **"Light in a cavity changes reaction rates"** and **"droplets make hydrogen peroxide on their own."** Give both sides, or leave them out.
- **"The spin effect explains the origin of handedness."** It is one hypothesis, and theory does not yet explain the effect itself. The Soai reaction does not explain it either.
- **"The world has a plastics treaty"** and **"Europe has banned PFAS."** Neither was true on 22 December 2026.
- **"Perovskite cells are ready for every roof."** A record on a cell of unstated area says nothing about size or life outdoors.
- **"Air capture is a cheap fix."** Give the cost and the captured mass, not the planned mass.
- **Company figures** for batteries, cells and plants, unless a certified test or a paper stands behind them. Name the company as the source.

### Not confirmed in this section

These stay out until somebody finds a primary source: a long chain of uranium with multiple bonds, reported in the chemistry press; erythrulose in interstellar space, for which we saw only a list; the final journal version of the Skala functional; the output of new air capture plants and of hydrogen steel plants in 2026; figures of the International Energy Agency, whose pages we could not open. Before print, check again the La-Sc-H work, the European PFAS text, the plastics session of March 2027 and the final version of the *Global Carbon Budget 2026*.

## 21. What this means for the plan

| Finding | What the plan does | Where |
| --- | --- | --- |
| Thirteen elements keep Vietnamese names; their compounds do not | Separate fields for the element and the compound in the registry | 47-languages.md, 44-numbers-and-data.md |
| No open Vietnamese chemistry series was found | The Vietnamese S volumes come early | 49-milestones.md |
| Models in the hand beat models on a screen for stereochemistry | A "build it" step beside each figure of this kind | 42-figures-and-code.md, S21, O1, O6, I2 |
| Drawing helps most when learners also judge drawings | An exercise type "judge three particle drawings" | 40-the-chapter.md |
| Early, plain warnings reduce the bond energy error, and biology lessons feed it | The `misconception` box at the point of need; the same sentence in S17, P2 and B1 | 40-the-chapter.md, F14 |
| Learners often use curved arrows as decoration | Arrows first, reactions later, and exercises that ask why | S21, O1, O2 |
| The American Chemical Society asks for supervised laboratory hours | The degree path says that it does not replace them | F2, roadmap/README.md |
| Some special topics of the Vietnamese programme had no clear place | A section or a chapter each | S14, S20, S23 |
| The olympiad syllabus has three levels | Sections carry the mark 1, 2 or 3 | S24, S25 |
| Patents, business, leather, photography and animal nutrition are nobody's subject | A home volume for each, and no new shelf | roadmap/coverage.md |
| CC BY-SA text cannot enter ours, but can stand beside it | Licence fields and a check; the build drops records marked NC | 42-figures-and-code.md, 44-numbers-and-data.md |
| Lean and Mathlib have moved past the pin of the sister projects | chemistry3-lean keeps their pin, v4.36.0, and the three projects move together | 43-lean.md |
| Statements in Lean can hide their chemistry | Each theorem lists its chemical assumptions, and none of them is its conclusion | 43-lean.md |
| A proof of the deficiency zero theorem exists elsewhere | Port it with credit, after a person has read its statements | 43-lean.md, P17 |
| "Proved in Lean" is easy to say | We say it after a build of every file on a clean machine and a look at the axioms | 43-lean.md |
| NIST databases have terms of their own | Link, and cite single values; ask in writing for more | 44-numbers-and-data.md |
| Atomic weights are intervals for some elements | Both the interval and the abridged value are stored | 44-numbers-and-data.md |
| New CODATA values are due | Typed once in `constants/`, so that one pull request changes them | 44-numbers-and-data.md |
| Formulas on the web are read badly by screen readers | `chb` writes MathML from its own parser of formulas, which also checks the balance | 42-figures-and-code.md, 45-architecture.md |
| Forty results are new since 2020 | Each has a volume in section 19 | the shelf files |
| Famous claims were retracted or remain in dispute | Section 20 is a list of sentences that no book prints; F13 teaches from the cases in section 16 | F13, X8 |
| Several sites refuse automated reading | A person reads them before the volume that cites them is released | 51-open-questions.md |

### Check again before print

The state of the hydride superconductors, the European text on PFAS, the plastics session of March 2027 and the final *Global Carbon Budget 2026* were open on the research date. The writer of the volume that uses one of them checks it on the day of the release and changes the `state` field.
