# The content format

This file fixes the source format of chemistry3-handbook. It covers the folders, the YAML files, the Markdown forms, the math and the blocks. It also covers the links to Lean, the concepts, the quantities and the references. The toolchain `chb` of tamnd/chemistry3-agent parses this format and nothing else. A form that is not in this file is a fault. The format is that of the sister projects Math 3.0 and Physics 3.0. The reasons are in [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) and [plan/45-architecture.md](plan/45-architecture.md).

**Today and planned.** `chb` is a copy of the toolchain of Physics 3.0. It knows every form of sections 1 to 11, and `\ce{}` for formulas and equations. It also knows the blocks for reactions, mechanisms and substances, and the thermodynamic tables. The command `\sub{}` is planned. Section 12 has all of them. Do not use a planned form: `chb` faults on it. The examples on this page come from volume P2, chapter 6 "How Fast?", which is not written yet.

## 1. The repository

```
chemistry3-handbook/            content only; the tooling is in chemistry3-agent (D1)
  content/
    series.yaml               the series: title, author, licence, the list of volumes
    <code>-<slug>/            one folder for each volume, as P2-general-chemistry-reactions-and-energy/
      volume.yaml             code, title, level, budget, prerequisites, chapters
      00-front/               preface, how to use the volume, the kit, the constants version
      01-<slug>/              one folder for each chapter
        chapter.yaml
        index.md              opening, goals, "Are you ready?", "Predict"
        01-<slug>.md          one file for each section
        ...
        08-lab.md             the lab of the chapter, a section file after the last section
        09-misconceptions.md  the misconceptions, the last section file
        summary.md
        exercises.md          the problems
        solutions.md          answers, solutions and hints
        notes.md              history, uses today, other books, "Talk about it"
      99-back/                appendices written by hand
  roadmap.yaml                the catalogue of volumes, generated from docs/plan/roadmap/ (docs/roadmap.md)
  concepts/<shelf>.yaml       the concept registry (D6)
  quantities/<code>.yaml      each quantity with its symbol, dimension, SI unit and home, by the volume of its home
  constants/<group>.yaml      the constants with value, uncertainty, unit, source and version
  elements.yaml               the 118 elements: names, atomic weight, electron configuration
  substances/<letter>.yaml    one record for each substance, by the first letter of its id
  notation/<shelf>.yaml       the symbols and conventions of each shelf
  refs/<key>.yaml             one file for each work cited
  style/banned.yaml           the banned list (docs/writing.md, section 2)
  style/materials.yaml        the materials of home labs, with the most that each level may use
  i18n/<lang>/                translations, with the same paths as content/ (docs/languages.md)
  figs/<code>/                one program for each figure
  interactive/<name>/         one folder for each moving figure (docs/figures.md)
  sims/<code>/<name>/         Go simulations, each with a test
  examples/<code>/            Go code that the text prints, with tests
  data/<code>/<name>/         fetch script, checksums, licence, citation, extract
  labs/<code>/                files that a lab needs, as a data sheet to print
  EDITION                     the pins: chemistry3-lean, Mathlib, Physlib, Lean, chb, Python, Math 3.0
  lean/book.json              the copy of book.json at the pinned commit of chemistry3-lean
  docs/                       the docs for writers and the plan
  changes/                    one small file of change notes for each pull request (changes/README.md)
  tools/                      small scripts for the data of this repository
  scripts/ci.sh               the checks, with the pinned chb
```

Several of these folders are empty or not there yet. The first chapter that needs one makes it.

File and folder names use lower case ASCII, digits and hyphens, after the code of a volume. The number prefix fixes the order. The slug of a chapter folder is one to three words.

## 2. The YAML files

### series.yaml

```yaml
title: Chemistry 3.0
author: Duc-Tam Nguyen
license: CC BY-NC-SA 4.0
volumes: [S1, S2, ...]       # the codes, in the order of roadmap.yaml
slugs:                       # the folder slug of each volume, as in roadmap.yaml
  S1: what-things-are-made-of
  ...
```

`volumes` is the list of codes that `chb` reads. `slugs` gives the slug of each code, so that the folder of a volume is `<code>-<slug>`. Both are generated from the roadmap ([roadmap.md](roadmap.md)).

### volume.yaml

```yaml
code: P2
title: "General Chemistry: Reactions and Energy"
description: >-       # optional: one paragraph on why to read the volume
  Why does milk keep for days in the fridge and turn sour in hours on the table? ...
slug: general-chemistry-reactions-and-energy
level: undergraduate  # one of the six levels of plan/roadmap/levels.md
year: 1               # undergraduate only
budget: 460           # pages
prerequisites: [P1]   # chemistry volume codes, as in roadmap.yaml
math3: [N1]           # Math 3.0 volume codes, as in roadmap.yaml
phys3: []             # Physics 3.0 volume codes, as in roadmap.yaml
cas: [65, 68, 69]     # sections of Chemical Abstracts, from the first university year on
units: SI             # SI, or natural with the table of section 6
lean_lib: P2          # the lean_lib in chemistry3-lean
chapters:
  - 01-what-does-an-equation-promise
  ...
```

A graduate or research volume also has `state: YYYY-MM`, the month in which the survey of the literature closed (D20). `chb roadmap check` checks `math3`, `phys3` and `cas` in the plan. `chb check` does not read these three fields in `volume.yaml` yet, so copy them from `roadmap.yaml` with care.

Without `description`, the English page of the volume uses the paragraph "Why read it" of the volume in `docs/plan/roadmap/`.

### chapter.yaml

```yaml
title: How Fast?
budget: 52            # pages
concepts: [rate-of-reaction, rate-law, half-life, activation-energy, ...]
figures: [p2-06-opening, p2-06-half-life, ...]
sims: [vitamin-c-clock]
data: [daniels-johnston-1921]
sources: [daniels1921, ...]
```

`concepts` lists the concepts whose home is in this chapter. The check compares it with the registry and with the bold terms in the text.

### elements.yaml

One record for each of the 118 elements, in the order of the atomic number:

```yaml
- number: 11
  symbol: Na
  name_en: sodium
  name_vi_element: natri
  name_vi_compound: sodium
  period: 3
  group: 1
  weight: {value: "22.98976928", uncertainty: "0.00000002", abridged: "22.990", abridged_uncertainty: "0.001"}
  configuration: "[Ne] 3s1"
```

The head of the file explains each field and names the sources. `python tools/elements.py check` reads the file with no network, and `python tools/elements.py compare` compares it with the sources.

### substances/

One record for each substance, in one file for each first letter of the id. [substances/README.md](../substances/README.md) has the fields and an example. The fields `id`, `names`, `formula`, `kind`, `molar_mass`, `state`, `ghs`, `kit`, `home` and `sources` are in every record. The checks have the codes D001 to D012 in [quality.md](quality.md) from v0.2.0.

### style/materials.yaml

The materials that a home lab may use, by a slug, with the kit, the largest amount and the strongest concentration for each level, the pictograms, where to buy it and how to throw it away. The head of the file explains each field. A lab names a material by its slug.

## 3. Markdown files

Each `.md` file starts with a front matter block with `title`. Then CommonMark with these limits:

- **Headings.** The file title is the section heading. Inside a file, use only `##` and `###`.
- **No raw HTML and no raw LaTeX outside math.**
- **Emphasis.** `*italic*` for stress and titles of works. `**bold**` only for a term at its home (section 8).
- **Lists, pipe tables with a header, block quotes with a source, and fenced code with a language** (`go`, `lean`, `text`).
- **One paragraph is one line.** A line break inside a paragraph is a fault.
- **No footnotes, no tabs, no trailing spaces, and a final newline.**

## 4. Math

- **Inline math is `$...$`.** Display math is `$$...$$` on lines of its own.
- **A numbered display has a label** after it on the same line: `$$ r = k\,c^n $$ {#eq:fas-rate-law}`.
- **Allowed environments inside math:** `aligned`, `cases`, `matrix`, `pmatrix`, `bmatrix`, `vmatrix`, `array`, `gathered`, `split`.
- **Only the commands of the math table of `chb`,** so that the PDF and the EPUB agree. The macros of the notation registry are in the table.
- **A formula in math is upright**, as `$\mathrm{H_2O}$` or `$\mathrm{N_2O_5}$`, or better as `$\ce{H2O}$` (section 12). A short formula with no index, as CO or NaCl, can stand in the prose.
- **No `\text{}` with math inside.** No `\left` and `\right` pairs that span lines.

## 5. Block forms

Blocks use fenced divs with three colons. The first word is the kind, then an optional label, then an optional name in brackets, then optional attributes in braces.

```markdown
::: law law:fas-rate-law (The rate law of a first-order reaction) {evidence=lab:fas-n2o5 lean="none: an empirical law; the evidence is the data lab"}
The rate of the reaction is proportional to the concentration $c$ of what reacts: $r = k c$. The rate constant $k$ depends on the temperature and not on $c$.
:::
```

| Kind | Label prefix | Numbered | Lean tie expected | What `chb` checks |
| --- | --- | --- | --- | --- |
| `law` | `law:` | yes | yes, or a reason | Units of each side; `evidence` names an experiment or a lab that exists (K001; a law with no evidence is a warning) |
| `model` | `mod:` | yes | yes, or a reason | Units. That it lists its assumptions and that a section tests it is planned (K007) |
| `definition` | `def:` | yes | yes, or a reason | Symbols and units against `quantities/` |
| `derivation` | `der:` | yes | yes, or a reason | Dimensions of each displayed step |
| `theorem`, `proposition`, `lemma`, `corollary` | `thm:`, `prop:`, `lem:`, `cor:` | yes | yes, or a reason | The tie |
| `algorithm` | `alg:` | yes | no | |
| `proof` | none | no | no | |
| `example` | `ex:` | yes | no | Each result recomputed from its inputs at the printed precision |
| `estimate` | `est:` | yes | no | Arithmetic and units; within a factor of 3 of the stated value |
| `experiment` | `xp:` | yes | no | The source is cited (K002) |
| `lab` | `lab:` | yes | no | Its kind and kit; a `safety` block in each home lab (H001); nothing from the never list (H003) |
| `safety` | none | no | no | It has text; required in each home lab |
| `simulation` | `sim:` | yes | no | The program, a test and a README exist in `sims/` (K003) |
| `misconception` | `mis:` | no | no | It refers to the section or the lab that settles it (K004) |
| `state` | `state:` | no | no | Research volumes only; has a date and cites its sources (K005) |
| `remark` | `rem:` | yes | no | |
| `pitfall` | `pit:` | no | no | |
| `check` | `chk:` | no | no | |
| `answer` | refers to `chk:` or `exr:` | no | no | The label exists |
| `note` | none | no | no | Takes `for=parents`, `for=teachers` or `for=history` |
| `informal` | none | no | no | |
| `exercise` | `exr:` | yes | optional | Printed as "Problem" |
| `solution`, `hint` | refer to `exr:` | no | no | |
| `figure` | `fig:` | yes | no | The program exists (F001) and the picture is current (F003) |
| `lean` | refers to a label | no | generated | The label has a tie (L006) |
| `quantities` | none | no | no | In a file of `99-back/` only, with no title, no attributes and an empty body; `chb` fills it (section 6) |

These are all the kinds. An unknown kind is S004.

Statements, laws, models, derivations, algorithms, examples, remarks, estimates, experiments, labs and simulations share one counter for each chapter: Law 6.1, Example 6.2, Lab 6.3. Figures, tables, equations and problems have their own counters.

**The three letters of a label.** After the prefix of the kind, a slug starts with three letters that belong to the chapter, as `fas` for "How Fast?": `der:fas-first-order`, `fig:fas-half-life`, `eq:fas-rate-law`. So two writers in two chapters never make the same label (D22). The author of the chapter picks the letters in its plan. `chb` checks that a label is unique (R001). It does not check the three letters yet.

### Labs and safety

```markdown
::: lab lab:fas-vitamin-c (The vitamin C clock) {kind=home kit=kitchen,pharmacy,measuring materials="iodine-tincture 4.5 mL 2 %, hydrogen-peroxide 41 mL 3 %, vitamin-c 1 tablet, starch 1 g"}
Goal, kit, method, analysis and comparison with the published formula.

::: safety {ghs=GHS02,GHS07,GHS09}
Wear safety glasses and work on a tray. Iodine stains skin and cloth. Use only the products of the kit list and mix nothing else with them. Pour the waste down the sink with much water and wash your hands. If a liquid gets into an eye, rinse it with water for 15 minutes and call the local poison centre or the emergency number.
:::
:::
```

`kind` is `activity`, `home`, `supervised`, `data` or `reproduction`. `kit` names one kit or more: `kitchen`, `pharmacy`, `measuring`, `light`, `electric` and `models` ([plan/41-experiments.md](plan/41-experiments.md)). A lab uses a kit only from the level of the kit on.

A home lab gives its materials in `materials`: the slug of `style/materials.yaml`, the amount for the whole lab and the concentration. A lab that uses none has `materials=none`. `chb` compares each one with the list at the level of the volume (H004). The safety block shows the pictograms of the materials in `ghs` (H006). It says how to throw things away, whom to call and, from middle school on, to wear safety glasses (H005).

A data lab names its data set: `{kind=data data=daniels-johnston-1921}`. In a volume for children, an activity or a home lab with heat, sharp tools, small parts, or water near electricity has `adult=true` (H002). The rules for safety are in [writing.md](writing.md), section 6, and [plan/52-hazard-policy.md](plan/52-hazard-policy.md).

### Examples and estimates

An `example` or `estimate` block gives its inputs and its formula, so that `chb` can compute the result:

```markdown
::: example ex:fas-n2o5 (How long does half of it last?)
At 65 °C the rate constant for the decay of dinitrogen pentoxide is $k = \qty{4.9e-3}{1/s}$. Half of it is gone after
$$ t_{1/2} = \frac{\ln 2}{k} = \qty{1.4e2}{s}, $$
a little over two minutes. After $t = \qty{600}{s}$ the fraction that is left is $x = e^{-k t} = \qty{0.053}{}$.
:::
```

- **An input** is a relation whose left side is one symbol and whose right side is a `\qty{value}{unit}`, a `\const{key}` or a bare number: $m = \qty{2.5}{g}$, or $\Delta T = \qty{10}{K}$ for a change. The value holds to the end of the block, or to the next input of the same symbol. The text can give the formula first and its inputs after it: a result before the first input of a symbol uses that input.
- **A result** is a relation with a formula and a printed value as its last side: $t_{1/2} = \ln 2 / k = \qty{1.4e2}{s}$. `chb` computes it from the inputs of the block, the results before it and the constants of `constants/`. A result whose left side is one symbol keeps its value in full precision for the next results. So round only at the end.
- **A temperature in a formula is in kelvin.** A rate constant or an equilibrium constant uses $T = \qty{338}{K}$. Give the value in °C in the words around it when it helps the reader.
- **One symbol for one species.** Two concentrations in one block need two symbols, as $c_1$ and $c_2$, or $c_\mathrm{A}$ and $c_\mathrm{B}$. Use the same symbol for the same species in the whole section.
- **A symbol with a mark** is an input of its own: $\dot{n} = \qty{2.0}{mol/s}$ gives a value to $\dot{n}$, not to $n$, and $\bar{v}$ is not $v$.
- **g has a default.** The symbol $g$ with no input in the block is `\const{g}`, 9.81 m/s^2.
- **A vector in components**, as $\qty{(3, 4)}{m/s}$, has no one value. A result that uses it is not checked.
- **In an example,** a value after `=`, `\approx` or `\simeq` is the computed one at the printed precision: the two differ by at most half of the last printed digit. A value after `\sim` is within a factor of 3.
- **In an estimate,** each printed value is within a factor of 3 of the computed one.
- **Significant digits.** The printed digits give the precision. An integer that ends in zeros has its zeros as places: 300 is 3 hundreds, so it agrees with 251 to 349. Write `\qty{1.4e2}{s}` for two digits and `\qty{3.00e2}{mL}` for three.
- **Not a result.** A relation with the value 0 whose left side is not one symbol is a condition, as $q_1 + q_2 = 0$. A relation whose left side is not one symbol and that has no `\qty`, as $x^2 + 0.5x = 0.1$, is an equation for an unknown. `chb` does not check them.
- **The codes.** N001: `chb` cannot compute a printed result (a symbol has no value in the block, or the reader does not know the form). N002: a result of an example is not the computed one at the printed precision. N003: a result of an estimate is not within a factor of 3. N004 and N005 are warnings: a symbol gets a second value with no mark, or a result agrees with the full precision and not with the numbers on the page. A value in a unit of another dimension is a U003 of the units check, not an N code.

`chb` counts the atoms and the charge of each equation in `\ce{...}` (Q002, Q003), and it checks an oxidation number that a formula states (Q004). It does not read an equation in words or in `\mathrm`, and it does not check a molar mass that stands in the text.

### Problems

```markdown
::: exercise exr:fas-fridge {level=1 kind=estimation}
...
:::
```

Attributes:

- `level`: 1 to 3, printed as ★ to ★★★ (required);
- `kind`: `estimation`, `derivation`, `computation`, `data` or `context` (required);
- `lean`: true for a Lean problem;
- `sim`: the simulation that the problem uses;
- `views`: true for a problem that gives one view (what you see, the particles, the symbols) and asks for another, as `{level=2 kind=data views=true}`. A chapter with 15 problems or more has at least two (E007, a warning);
- `source`: a reference key.

Each problem has an `answer` in `solutions.md`. Levels 1 and 2 have a `solution`, level 3 has a `hint`:

```markdown
::: answer exr:fas-fridge
About four times slower.
:::

::: solution exr:fas-fridge
...
:::
```

`chb check` gives S004 for a missing or wrong `level` or `kind`, E005 for a problem with no solution (levels 1 and 2) or no hint (level 3), E005 for a problem with no answer (a warning until chb v0.2.0, then a fault), E002 for a second answer, solution or hint, and E006 for a `sim=` with no folder `sims/<code>/<name>/`.

### Figures

```markdown
::: figure fig:fas-half-life {fig=p2-06-half-life width=1}
Each half-life takes half of what is left. The curve is computed for dinitrogen pentoxide at 65 °C.
:::
```

`fig` names the figure program in `figs/<code>/`. The body is the caption. `width` is a fraction of the text block. `interactive=<name>` names a moving figure for the web ([figures.md](figures.md)).

Each figure has alt text, for readers who cannot see the picture. `chb` takes it from `alt="..."` on the block when it is there, else from the figure program, `@figure(..., alt=ALT)`. Put `ALT` in each new figure program. In a translation, the file of labels of the program, `i18n/<lang>/figs/<code>/<name>.yaml`, translates `ALT` as it translates the other words of the figure: the English text is the key, the translation is the value. A translated page may also put its own `alt="..."` on the block; the structure check (I001) does not compare `alt=`. A figure with no alt text is F006, a warning today and a fault later.

### A statement without Lean

A statement that has no Lean tie on purpose carries the reason, as the rate law above does. More examples are in [lean.md](lean.md), section 5.

## 6. Units, quantities and constants

- **`\qty{value}{unit}`** writes a number with its unit: `\qty{0.10}{mol/L}`. It works in the prose and in the mathematics. `chb` sets the space and the decimal mark of the language (a comma in Vietnamese). Write the value with a point in all languages.
  - The value: `9.81`, `-1.5e-3`, `6.02e23`, `6.02\times10^{23}`, `96\,485` (groups of digits), `8.314(2)` with the uncertainty in the last digits, or a bare power of ten, `10^4` or `10^{-3}`. A bare power of ten prints as $10^{4}$, with no $1\times$, and has one significant digit: write `\qty{10^4}{1/s}` for "about 10^4 per second", and `\qty{1.0e4}{1/s}` for two digits.
  - The unit: SI symbols with SI prefixes. A space, `*`, `.` or `\cdot` multiplies; `/` divides by the unit or the bracket after it; an exponent is an integer or a fraction: `mol/L`, `L/(mol s)`, `kJ/mol`, `J/(mol K)`, `m^{1/2}`, `°C`, `%`. The litre, the bar, the atmosphere, the electronvolt, the ångström and the dalton also work. `M` and `ppm` do not: write `mol/L`, and say in words what the parts per million are parts of.
  - A pure number has an empty unit: `\qty{0.25}{}`. A pH, an equilibrium constant in terms of activities and a mole fraction are pure numbers.
  - A vector in components: `\qty{(3, -2)}{m}` writes $(3, -2)\ \mathrm{m}$, with a semicolon between the components in Vietnamese. Chemistry seldom needs it. A vector has the dimension of its unit and no one value.
  - Write a number with its unit in a `\qty`, not as `$V = 250$ mL`. The dimension check (U003, U004) does not read a unit word after the dollar.
- **`\unit{unit}`** writes a unit with no number, in the LaTeX of the unit of `\qty`: `$\unit{1/s}$` or `$\unit{L/(mol s)}$`. The unit has the same form as the unit of `\qty`. It works in the prose and in the mathematics, and the units check reads it as one of the unit.
- **`\const{key}`** writes a constant of `constants/` by its key, with the value and the unit, in the prose and in the mathematics. The level of the volume gives the significant digits: 2 in an elementary volume, 3 in a middle volume, 4 in a high school volume, and all the digits with the uncertainty above. `\const[4]{R}` asks for 4 digits of the gas constant, and `\const[full]{R}` for all of them. The keys that chemistry uses most are `R`, `N_A`, `F`, `k_B`, `h`, `c`, `e` and `m_u`. A constant with `digits` in `constants/` prints these digits at every level.
- **A number typed by hand that is the value of a known constant** is U008: write `\const{key}`. A number with a unit (in a `\qty`, before `\ \mathrm{unit}`, or before a unit word in the prose) is the value of a constant only when the constant has the dimension of that unit, and `chb` compares it in SI units: `\qty{8.314}{J/(mol K)}` is the gas constant, and `\qty{101.325}{kPa}` is the standard atmosphere. A number with no unit can be the value of any constant.
- **`quantities/`** gives each symbol its name, in plain words with no formula, and its dimension in the seven base dimensions of ISO 80000. The units check uses it on each labelled display, each display and each inline relation. Amount of substance is a base dimension, so a molar energy and an energy are different: $E_\mathrm{a} = R T$ passes and $E_\mathrm{a} = k_\mathrm{B} T$ does not when $E_\mathrm{a}$ is in kJ/mol.
- **Which meaning a symbol has.** The shelf notation file (`notation/P.yaml` for P2) comes first: it gives the meaning of a symbol, and `quantities/` gives the dimension of that meaning. The order is a meaning local to the chapter (`local: true`), then an entry of `quantities/` whose home is the chapter, then a meaning of the whole shelf. The letter $k$ is a rate constant in P2 and can be something else on another shelf. A clash is a clash only inside one shelf.
- **Symbols with an index or a mark.** A letter with a number as index, as $c_0$, is a value of the quantity of the letter. A symbol with a mark, as $\dot{n}$, $\bar{v}$, $\hat{x}$, $\tilde{\nu}$ or $v'$, takes its own entry first: give `\tilde{\nu}` the entry "wavenumber", 1/m. With no entry of its own, it takes the entry of its letter, and a dot is a time derivative. $U'(x)$ is the derivative of $U$ by $x$, so its dimension is that of $U/x$. $\mathrm{d}V$ and $\mathrm{d}\tau$ can be an element of volume, and $\mathrm{d}A$ and $\mathrm{d}S$ an element of area, whatever the letter stands for.
- **The rate constant.** The unit of $k$ depends on the order of the reaction. Give the rate constant of each order its own symbol, as $k_1$ and $k_2$, when one chapter has two orders, with an entry for each in `quantities/`.
- **The table of the quantities.** A back matter file (`99-back/`) can hold the table of the quantities of the volume. Write the block with nothing in it:

  ```markdown
  ::: quantities
  :::
  ```

  `chb` fills it from `quantities/`, so that the table does not drift from the data. It gives one heading for each chapter ("Chapter 3: Title") and a table with the columns symbol, name, SI unit and dimension. An entry whose home is a chapter is in that chapter. An entry whose home is the volume or a prerequisite volume is in the first chapter whose formulas use it, when the symbol has only that entry there. In a chapter the entries keep the order of `quantities/`. A block outside `99-back/`, with a title or attributes, or with text in it is S004. The translated file has the same block. Its names come from `i18n/<lang>/quantities.yaml`, a map from the English name to the translated name (`rate constant: hằng số tốc độ`), else from the glossary, for the whole name or for each part between semicolons, else they stay in English in italics.
- **The symbols follow the IUPAC Green Book** (D6), which agrees with ISO 80000. $c_\mathrm{A}$ or $[\mathrm{A}]$ is a concentration, $n$ an amount of substance, $\xi$ the extent of a reaction, $E_\mathrm{a}$ an activation energy, $\Delta_\mathrm{r}H^\circ$ a standard enthalpy of reaction and $K$ an equilibrium constant. The logarithm of a quantity with a unit takes the number in it: $\ln(k/\mathrm{s}^{-1})$.
- **The codes.** U001: an entry of `quantities/` is not right. U002: a symbol is in neither `quantities/` nor `constants/` (add it, with its meaning in the notation of the shelf). U003: two sides or two terms have different dimensions. U004: the argument of a function, or an exponent, is not a pure number (the limits of an evaluation bracket, as $\left[-1/r\right]_{a}^{b}$, are not an exponent). U005: a `\qty` or a `\unit` does not parse, or has no braces. U006: an entry of `constants/` is not right. U007: a `\const` names no constant, or its option is not a number of digits or `full`. U008: a number typed by hand is the value of a constant.
- **Warnings today.** U001 to U004, U006, U008 and N001 to N003 are warnings in the `chb` of today and become faults in chb v0.2.0. U005 and U007 are faults already. Treat all of them as faults in a new chapter.
- **An allowance.** When a check is wrong for a line, put `<!-- chb:allow U003 reason -->` on the line before it. The reason is required. It allows that code on the next line only, not in a whole block; for a display on several lines, put it before the line with the `$$`. Give more codes with commas: `<!-- chb:allow U003, U004 reason -->`. Use it, for example, for a fitted formula whose coefficients have units that the sentence states. An allowance that allows nothing is an S004 warning. `chb check --allowed` lists the allowances.
- **A volume in natural units** has `units: natural` in `volume.yaml` and a table in its front matter to put the units back. It has no units check.

## 7. Data, simulations and code

- **A data set** lives in `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md` and `extract/` (under 2 MB). `tools/data_check.py` checks each folder, and the text at its top says what each file needs. After a change of the numbers run `python tools/data_check.py --sums data/<code>/<name>`. `CITATION.md` has a section "Uncertainty". A table that is typed from a page image has a second typing in `typed-again/`, by somebody who did not see the first. An empty place in a table is `nan`, so that `ph.read_table` can read it. A figure or a lab names it by `<name>`. Data that a program made are marked "simulated" wherever the reader meets them (D14).
- **A simulation** lives in `sims/<code>/<name>/` with `main.go`, a `_test.go` file and a short README. The Go module is `github.com/tamnd/chemistry3-handbook/sims`.
- **A Go listing** names a file of `examples/` and a region: ```` ```go file=examples/P2/first-order/step.go region=step ````. `chb` checks that the listing is a copy of the region (X001).
- **Lean appears only through `::: lean` boxes** and the appendix "How to read Lean" ([lean.md](lean.md)).

## 8. Terms, concepts and the index

- **`**term**` in bold marks the home of a concept.** The term must match a concept in `concepts/<shelf>.yaml` whose home is this section. A concept without its bold term at the home is a fault.
- **Each bold term goes to the index and the glossary of the volume.**
- **Other index entries use a span:** `[rate-determining step]{.idx}` or `[energy]{.idx sub="of activation"}`.
- **A recall of a concept** uses `[[catalyst]]` or `[[catalyst|catalysts]]`. A forward reference is `[[transition state>]]`.
- **A concept or theorem of a sister project** is named with the code of its volume, as `math3:N1` or `physics3:T1` (D5). The source keeps the code, and `chb` prints it in words: "Volume N1 of Mathematics 3.0", "Volume T1 of Physics 3.0", and in Vietnamese "tập N1 của Math 3.0". Your own word before the code, as in "the school volume math3:S18" or "Volume math3:N1", is not printed twice, and "of Math 3.0" after the code is not needed. A code in backquotes stays a code, so do not write backquotes round it in the text for the reader.

## 9. Cross references and citations

- **`@law:fas-rate-law`** prints "Law 6.1". `@eq:fas-rate-law` prints "(6.1)". `@fig:fas-half-life` prints "Figure 6.3". `@sec:order-of-a-reaction` prints "Section 6.2". Do not write the word before it: "Law @law:fas-rate-law" prints "Law" twice (R011).
- **A section label comes from the file name.** A subsection gets one in braces: `## Reading the order from a graph {#sec:fas-order-graph}`.
- **`[@daniels1921]`** prints "[Daniels and Johnston 1921]". `[@daniels1921, Table 2]` adds the place.
- **Each key exists in `refs/`.** Each work in `refs/` is cited at least once, or the check warns.

## 10. The link to Lean

The label is the tie. In chemistry3-lean the declaration carries `@[book "der:fas-first-order"]`. In the handbook the writer writes the label and nothing else. `EDITION` pins the commit of chemistry3-lean, and `lean/book.json` is the copy of `book.json` at that commit. [lean.md](lean.md) gives the rules.

## 11. Translations

A translated file under `i18n/<lang>/` uses this format, with the extra front matter fields `source`, `source_hash`, `translator` and `reviewed_by`. It has the same blocks, labels, attributes, display math, references and citations as its English file, in the same order ([languages.md](languages.md)).

## 12. What chemistry adds

### Formulas and equations

Write each formula and each equation in `\ce{...}`, inside math: `$\ce{SO4^2-}$`. The syntax is the one that chemists know from LaTeX, and `docs/formulas.md` of tamnd/chemistry3-agent has all of it.

```markdown
$$ \ce{2N2O5 -> 4NO2 + O2} $$ {#eq:fas-n2o5}
```

- **Each equation balances.** A wrong one is a fault, and the message gives the right coefficients.
- **A scheme that leaves out a by-product** says so: `\ce{A ->[-H2O] B}`, or a comment `<!-- chb:allow Q002 reason -->` with the reason.
- **A state** is in brackets after the formula, as `H2O(l)` or `Na+(aq)`.
- **An arrow** is `->`, `<=>` for an equilibrium or `<->` for resonance.

### Structures and mechanisms

A structure is a record in `structures/` and a mechanism is a record in `mechanisms/`. The figures draw them ([figures.md](figures.md)). `chb check` counts the electrons of each record (M001, M002). It does not know whether a reaction happens, so a mechanism needs a source.

### Reactions, mechanisms and substances

The three blocks have a number from the counter of the statements, as Reaction 6.4:

```markdown
::: reaction rxn:hydrogen-chlorine (Hydrogen and chlorine)
$$
\ce{H2(g) + Cl2(g) -> 2HCl(g)}
$$
:::

::: mechanism mech:hydrogen-chlorine (The chain) {reaction=rxn:hydrogen-chlorine record=hydrogen-chlorine}
The text says what each step does and cites the evidence [@rodebush1933].
:::

::: substance sub:chlorine
One or two sentences on the substance.
:::
```

- **A reaction** has an equation with an arrow (K010). Each species has a record in `substances/` with the same atoms and charge (K011). A species that nobody can keep in a bottle has no record: name it with `intermediates="Cl, H"`.
- **A mechanism** names its reaction with `reaction=`. Its steps are the record that `record=` names in `mechanisms/`, or the equations in its text, or both. The steps, each one taken as often as needed, add up to the equation of the reaction (K012). The check counts atoms and charge, so it does not see that a step gives the wrong isomer. The text cites the evidence for the mechanism, or refers to an experiment or a lab (K013).
- **A substance** takes its record from the name in its label, or from `record=` (K014). The card shows the name, the formula, the molar mass, the CAS number, the state and the hazards of the record. Do not write these again in the text.

### Values from a thermodynamic table

A table is a file `thermo/<name>.yaml` from one source, with the enthalpy of formation, the Gibbs energy of formation, the entropy and the heat capacity of each species. In an `example` or an `estimate` block, `chb` reads the last balanced equation, computes the values of the reaction from the table, and compares them with the printed ones (N006). A value that it cannot compute is N007. The circle is the mark of such a value.

```markdown
::: example ex:lime (The burning of lime) {assume="constant-H-S"}
For \ce{CaCO3(cr, \text{calcite}) -> CaO(cr) + CO2(g)} at $T = \qty{1200}{K}$,
$\Delta_\mathrm{r} G^\circ = \Delta_\mathrm{r} H^\circ - T \Delta_\mathrm{r} S^\circ = \qty{-13.4}{kJ/mol}$.
:::
```

- **Each species has its state,** because the values of water and of steam are not the same.
- **Another temperature needs an assumption,** `constant-H-S` or `constant-Cp`, and the book prints it at the end of the block.
- **A volume uses one table,** so that no sum mixes two sources. When `thermo/` has more than one, `thermo: codata` in `volume.yaml` names the table. A fault in a table is N008.
- **`chb` does not see** a value in the prose, in a table or in a figure, and it does not know of a change of phase between the two temperatures.

The handbook has three tables. `nbs270` is the one of P2, and [data/P2/nbs-270](../data/P2/nbs-270/CITATION.md) says how it was made: do not edit it by hand, add a row to the extract of that folder. `codata` and `usgs` are small. `docs/thermo.md` of tamnd/chemistry3-agent has the form of the file and all the symbols.

### Still planned

`\sub{...}`, the name or the formula of a substance with a link to its record, is not made. Write the name in words. An unknown block is S004 and an unknown command is S013.
