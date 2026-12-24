# Figures

Most of chemistry happens where no eye can see it. A figure of Chemistry 3.0 is therefore part of the explanation, not decoration. Each one is a short Python program in `figs/<code>/`. The program draws with `chb.figlib`, the figure library of chemistry3-agent, and `chb figs` writes the picture beside the program. This page shows what the library draws for chemistry, what it cannot draw yet, and the steps from a program to the PDF, the web pages and the Vietnamese picture. The reference of the library is `docs/figures.md` of tamnd/chemistry3-agent, with a gallery of every helper in `docs/figures/gallery.md`. The kinds of figure and the reasons are in [plan/42-figures-and-code.md](plan/42-figures-and-code.md).

The handbook has no figure yet. The names of volume P2 on this page are examples to copy. Their programs come with the sample chapter.

## What the library has

`docs/figures.md` of chemistry3-agent has the arguments of each helper. `ph` is `chb.figlib.physics`, `ch` is `chb.figlib.chem`, and `school`, `molecules`, `models`, `glass`, `domains`, `boxes`, `levels`, `photo` and `table` are modules of `chb.figlib`. `domains` draws the groups of electrons round an atom, with lone pairs and dipole arrows, `boxes` draws orbital boxes from a configuration that it counts, `levels` draws energy levels with jumps whose numbers it computes, and `table` draws a table or a matrix with coloured columns, frames, struck entries and arrows.

A photograph is `photos/<name>.jpg` or `.png` with its record `photos/<name>.yaml` beside it. The record has what the picture shows, the source, the author, the licence, the changes, the date when the source was read, and the scale. A figure program puts the photograph in with `photo.show`, and `chb check` gives F009 when the record is missing or has a fault. A program cannot see whether the author, the licence and the scale are true, so read the page of the file.

| You want to draw | Helper |
| --- | --- |
| A graph of data with error bars and a fit | `ph.plot_frame`, `ph.errorbars`, `ph.linear_fit`, `ph.fit_line` |
| A picture and a graph on one canvas | `ph.Frame` |
| The output of a simulation or a data file | `ph.read_table` |
| The three views in one frame | `ch.three_views` |
| Particles in a box, a piston or a beaker, with the right counts | `ch.box`, `ch.piston`, `ch.beaker`, `ch.fill`, `ch.react`, `ch.conserved` |
| Counting particles, conservation of mass at school | `school.dots`, `school.counter`, `school.ten_frame`, `school.balance` |
| Concentrations against time, and an Arrhenius line | `ch.Step`, `ch.course`, `ch.half_life`, `ch.arrhenius` |
| An energy profile of a reaction | `ch.profile`. With no source it says "drawn, not measured" and gives no numbers |
| Bars of energy or of amounts | `ph.energy_bars` |
| A titration curve and the band of an indicator | `ch.Titration`, `ch.ph`, `ch.indicator` |
| A spectrum | `ch.spectrum`, `ch.nmr`, `ch.Diatomic`. A calculated spectrum says so |
| Lewis, skeletal, wedge and Newman drawings | `molecules.lewis`, `molecules.skeletal`, `molecules.newman`, from a record of `structures/` |
| Curved arrows of a mechanism | `molecules.steps`, `molecules.state`, from a record of `mechanisms/` |
| Molecules in space and orbitals | `models.molecule`, `models.pi_orbital`, `models.cloud`. On the web: the moving figures `water`, `benzene`, `carvone` and `orbital`, or your own with `uses: space` |
| A crystal and its cell | `ch.crystal`, `ch.layer`, `ch.counted`, `ch.packing`, with `ch.rock_salt`, `ch.fcc` and others |
| Glassware and set-ups | `glass.beaker`, `glass.burette`, `glass.conical_flask`, `glass.still` and others, in cm and mL |
| The periodic table with a property | `ch.ptable` |
| A cell with a voltmeter, an electrolysis circuit | `ph.battery`, `ph.wire`, `ph.meter`, `ph.lamp`, `ph.resistor`, `ph.switch`, `ph.current` |
| Ions, dipoles and their fields | `ph.field_lines`, `ph.equipotentials`, `ph.charge` |
| A length, as a bond length or the edge of a cell | `ph.dimension` |
| A phase, Pourbaix or speciation diagram | No helper yet: curves in `ph.plot_frame`, from computed numbers |
| A map of ideas, a time line, a picture story | No helper yet: panels and labels |

**Do not draw a molecule by hand.** A structure typed point by point has wrong angles, wrong bonds or a missing hydrogen sooner or later, and nothing checks it. Write a record with `chb structure`, compare its formula, its charge and its hands with a source, and let the library draw it. When a helper is missing, help to write it in chemistry3-agent.

## A first figure

The amount of a substance in a first-order reaction halves again and again in equal times. The example is the decay of dinitrogen pentoxide at 65 °C, with $k = 4.9 \times 10^{-3}$ per second.

```python
"""P2, Chapter 6, fig:fas-half-life. What is left of a first-order reactant after one, two and three half-lives."""

import math

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

K = 4.9e-3                      # 1/s, dinitrogen pentoxide at 65 °C (Daniels and Johnston 1921)
HALF_LIFE = math.log(2) / K
assert round(HALF_LIFE) == 141  # the number in the text

ALT = "The fraction left falls along a curve from 1 to one half at 141 s, one quarter at 283 s and one eighth at 424 s."


@figure("p2-06-half-life", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def half_life(c):
    ph.plot_frame(c, 0, 600, 0, 1, x="t", xunit="s", y=r"[\mathrm{A}]/[\mathrm{A}]_0",
                  xticks=[0, 150, 300, 450, 600], yticks=[0, 0.25, 0.5, 0.75, 1])
    c.function(lambda t: math.exp(-K * t), 0, 600)
    for n in (1, 2, 3):
        p = (n * HALF_LIFE, 0.5 ** n)
        c.helper((p[0], 0), p)
        c.point(p, rf"{n}\,t_{{1/2}}", pos="above right")
```

The program computes each point from the numbers of the text. The `assert` stops the build when the text and the figure no longer agree.

## Set up

1. Install the release of `chb` that `EDITION` names, and not the main branch, because CI draws and checks the figures with that release. The command is in the [README](../README.md#check-and-build).
2. Put the program in `figs/<code>/`. Name the figure `<code lower case>-<chapter>-<name>`, for example `p2-06-half-life`. A helper shared by the programs of one chapter goes in a file whose name starts with `_`, such as `figs/P2/_p2_06.py`.
3. Run `chb figs --volume P2`. It draws the figures that changed into `.cache/figs/P2/` for the build, and writes `figs/P2/<name>.svg` beside each program. `--only NAME` draws one figure.
4. Look at the picture, at print size and on a phone. Fix labels that overlap, wrong scales and wrong numbers. The checks cannot see a wrong molecule that has the right atoms. A wrong figure is worse than no figure.
5. Run `chb figs --volume P2 --lang vi` for the Vietnamese pictures (see below), then `chb check --volume P2`.
6. Commit the program, its SVG, its sidecar and its `.vi.svg` together.

When you change a record that many figures share (a file of `structures/` or `data/`, or a helper), rebase on main, run `chb figs` for all volumes, commit each picture that changes, and look for open pull requests with a figure that reads the same record. Two pull requests can each be green, and main still fails F003 after both are merged.

When only the hash of a picture is old and its program still draws the same picture, `chb check` gives the warning F010 and not a fault. It stops no pull request and no release, and you have nothing to do: the workflow [records.yml](../.github/workflows/records.yml) opens one pull request each day with the new hashes. `chb figs --renew` writes them by hand. F003 means that the program draws another picture now, or that chb could not draw it.

The text uses a figure with a figure block, as in [content-format.md](content-format.md): `::: figure fig:fas-half-life {fig=p2-06-half-life width=1}`. The PDF and the web pages take the picture from the cache, and `chb figs` keeps the cache current: a figure is drawn again only when its program, its helpers, the library, or a file of `data/` or `sims/` that the program reads changes.

`chb figs --where fig:fas-half-life` prints the program of a figure and each place that uses it.

## The rules of a chemistry figure

1. **Numbers come from data.** A figure reads its numbers from `data/`, from the output of a simulation or from one constant at the top of the program, and an `assert` checks the numbers that the text gives.
2. **Atoms and charge are conserved.** A figure of a reaction has the same atoms before and after. `ch.conserved` counts them, and `molecules.row` stops when a reaction does not balance.
3. **Three views, the same colours.** When a figure shows what you see, what the particles do and what the symbols say, the same thing has the same colour in all three.
4. **The scale is stated.** A drawing of particles has a scale bar or the words "not to scale".
5. **Measured or drawn.** Each data set is a plot with error bars, and each fit says what it fits. Readings made by a program say "simulated". A curve with no data behind it says "drawn, not measured".
6. **Not by colour alone.** Two kinds of atom also differ by a letter or a pattern, so that the figure reads in grey.
7. **One idea in one figure.** If the caption needs "and also", make two.
8. **Alt text says what the figure shows,** as `@figure(..., alt="...")`. For a structure it gives the name, the formula and what matters, never a SMILES string.
9. **No picture from an image generator** stands for apparatus, crystals, cells, people or data. Drawings are programs. Photographs are real, with a source, an author and an open licence.

Three pictures are never drawn, because readers keep them for years: electrons that go round like planets as the true picture of an atom, water molecules that are larger when the water is hot, and lone molecules with empty space between them in a liquid.

And the rules of the library:

- One accent. The main object is in the accent, the rust red A1381B. The rest is in ink and grey. A figure uses the accent or the series colours (`series1` to `series5`), not both; the library stops when it finds both.
- Labels are math, as `"E_1"` or `r"[\mathrm{A}]_0"`. The library puts them in `$...$`. `ch.tex("SO4^2-", "aq")` gives the label of a species.
- Units are upright in brackets on an axis: `plot_frame(..., x="t", xunit="s")` gives *t* (s).
- Sizes are in inches at print size: `FULL` (5.3), `WIDE` (4.25), `HALF` (2.6) and `MARGIN` (1.5) for the width, and at most 3.6 for the height.

How many figures a chapter needs is in [writing.md](writing.md), section 10, and in [plan/roadmap/levels.md](plan/roadmap/levels.md): one on each page up to the undergraduate level, and one for each main result above it. `chb figs --count` prints the figures of each chapter, for each page and of each kind, and `chb check` gives F004 for a chapter under the bar.

Each figure program names its kind, so that the count of the kinds is right (F008). Write `kind="graph"` in `@figure(...)`, or the line `KIND = "graph"` in a program with `tikz()` or `draw()`. The kinds are `three-views`, `particles`, `structure`, `molecule-3d`, `orbital`, `mechanism`, `energy-profile`, `graph`, `spectrum`, `phase-map`, `apparatus`, `crystal`, `periodic-table`, `map`, `photograph`, `story` and `drawing`. The table in [plan/42-figures-and-code.md](plan/42-figures-and-code.md) says what each one shows.

## Data, error bars and a fit

Use a figure with `aspect="auto"`, so that each axis has its own scale. `plot_frame(c, x0, x1, y0, y1, x=, xunit=, y=, yunit=, xticks=, yticks=)` draws the axes with ticks, numbers, names and units, and a light grid. `errorbars(c, xs, ys, yerr, xerr=None)` draws the points with their bars. `linear_fit(xs, ys, yerr)` fits a straight line by weighted least squares and gives back a `Fit` with `slope`, `intercept`, `slope_err`, `intercept_err`, `chi2` and `dof`; `fit_line(c, fit, x0, x1, label=)` draws it.

This is the Arrhenius plot of the 1921 measurements:

```python
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
table = ph.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "rate-constants.csv"))


@figure("p2-06-arrhenius", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def arrhenius(c):
    x = 1000 / table["T_K"]
    y = np.log(table["k_per_s"])
    fit = ph.linear_fit(x, y)
    ea = -fit.slope * 8.314462618      # kJ/mol, because x is 1000/T
    assert 101 < ea < 105              # the text says about 103 kJ/mol
    ph.plot_frame(c, 2.9, 3.7, -15, -5, x="1000/T", xunit="1/K", y=r"\ln(k/\mathrm{s}^{-1})",
                  xticks=[2.9, 3.1, 3.3, 3.5, 3.7], yticks=[-15, -10, -5])
    ph.fit_line(c, fit, 2.93, 3.68, label=rf"E_\mathrm{{a}} = {ea:.0f}\ \mathrm{{kJ/mol}}", at=0.35, pos="above right")
    ph.errorbars(c, x, y)
```

With no `yerr` the fit gives each point the same weight, and the uncertainty of the slope comes from the scatter. When the source gives an uncertainty for each point, pass it to both `linear_fit` and `errorbars`. Here one point has none (`u_per_s` is `nan` at 0 °C), so the fit has equal weights.

## A picture and a graph on one canvas

`Frame(c, xr, yr, box=(x0, y0, x1, y1))` puts a plot of the data range `xr` by `yr` in a box of the drawing, so particles and their graph share one figure. For what you see, what the particles do and what the symbols say, use `ch.three_views`. `axes` draws the axes with units, `curve` draws a function or a list of points, and `point`, `errorbars` and `fit_line` take data units.

```python
from chb.figlib import school

school.dots(c, 8, at=(0, 1.2), step=0.35, r=0.12, kinds=["full"] * 4 + ["ring"] * 4)
f = ph.Frame(c, (0, 600), (0, 1), box=(3.2, 0.2, 7.2, 2.2))
f.axes("t", "x", "s", "", xticks=(0, 300, 600), yticks=(0, 0.5, 1))
f.curve(lambda t: math.exp(-K * t), 0, 600, label="e^{-kt}", at=0.4)
```

Four full counters are the molecules that are left after one half-life, and four rings are those that reacted. The curve beside them passes one half at the same time.

`energy_bars(c, p, values, labels=, colors=)` draws bars from the point `p`, for example the energy of the reactants and of the products.

## Mass on a balance, for school

`school.balance(c, left, right, tilt=0)` draws a balance with a box for each thing on its pans. The masses of a reaction before and after stand level, because atoms are only rearranged. Here 16 g of methane and 64 g of oxygen give 44 g of carbon dioxide and 36 g of water:

```python
before, after = [16, 64], [44, 36]
assert sum(before) == sum(after)
school.balance(c, [str(m) for m in before], [str(m) for m in after])
```

`school.dots(c, n, at, how="row", kinds=)` draws `n` counters: `full`, `ring` or `empty`. Two kinds of counter stand for two kinds of particle and differ without colour. The caption says that a counter stands for a particle and is not a picture of one.

## Cells and circuits

Each part goes from `p` to `q` and has an optional label: `battery` (the long plate, +, faces `q`), `meter(kind="V")`, `lamp`, `resistor`, `switch(closed=False)`, `capacitor`. `wire(c, points)` joins them, and `current(c, p, q, "I")` puts the arrow of a current on a wire. `side=-1` puts a label on the other side.

```python
ph.battery(c, (0, 0), (0, 2), r"1.10\ \mathrm{V}", side=1)
ph.wire(c, [(0, 2), (1.5, 2)])
ph.lamp(c, (1.5, 2), (3, 2))
ph.meter(c, (3, 2), (3, 0), "A")
ph.wire(c, [(3, 0), (0, 0)])
ph.current(c, (0, 2), (1.5, 2), "I")
```

The arrow of the current goes the way of positive charge, from + to − outside the cell. The electrons go the other way. Say so in the caption, because many readers mix the two.

## Ions and their fields

A charge is `(q, (x, y))`. `field_lines(c, charges, n=12, box=)` computes the lines of the field, draws them with arrows and draws the charges. `equipotentials(c, charges, levels, box=)` draws dashed lines of equal potential. `dimension(c, p, q, label)` marks a length.

```python
pair = [(1, (-1, 0)), (-1, (1, 0))]
ph.field_lines(c, pair, n=12, box=(-2.6, 2.6, -1.8, 1.8))
ph.dimension(c, (-1, -1.5), (1, -1.5), "d")
```

This is a pair of ions as two point charges. It is a model: a real bond has electrons between the atoms, and the caption says where the model stops.

## The rest of the physics kit

The module `ph` also has forces, blocks, springs, pulleys, inclines, carts, orbits and the paths of thrown balls. A chemistry volume seldom needs them. A spring between two balls (`ph.spring`, `ph.ball`) can show the vibration of a bond. For the others see the gallery of chemistry3-agent. Do not copy a helper into a chapter: when two chapters need the same drawing, it goes into the library.

## The output of a simulation

A simulation in `sims/<code>/<name>/` writes CSV into its `out/` folder. `ph.read_table(path)` reads a CSV file with a header row into a map from the name of each column to its numbers; lines that start with `#` are comments. Find the file from the folder of the program, and check the numbers that the text gives:

```python
OUT = os.path.join(ROOT, "sims", "P2", "vitamin-c-clock", "out")

clock = ph.read_table(os.path.join(OUT, "clock.csv"))
ph.plot_frame(c, 0, 240, 0, 8, x="t", xunit="s", y="c", yunit="mmol/L", xticks=[0, 60, 120, 180, 240], yticks=[0, 4, 8])
c.points(list(zip(clock["t_s"], clock["c_mmol_L"])))
```

After a new run of the simulation, run `chb figs --volume P2` and commit the output and the picture together. Write the path with the folders as plain words, as above, so that `chb` sees which files the figure reads.

## Moving figures

On the web a figure can move: the reader changes something and the picture, the numbers and a sentence change with it. The PDF and the EPUB show the still picture of the same figure. From the high school level up the plan asks for at least three in each chapter, of five kinds:

| Kind | The reader | Example |
| --- | --- | --- |
| Turn | Turns a molecule, a crystal or an orbital | Do the two hands of a molecule fit on each other? |
| Slide | Moves a slider and sees the three views change together | Temperature up: the thermometer, the speeds, the share of molecules with enough energy |
| Build | Puts atoms, electrons or glassware together | Build methane |
| Step | Goes through a derivation or a mechanism one step at a time | From the rate law to the straight line |
| Measure | Takes data from a virtual instrument that has noise | Titrate, read the burette, find the end point |

**Today `chb` has two of the five kinds.** "Slide" has sliders, a drawing, a readout and a sentence. "Turn" is a figure with `uses: space` in its `figure.yaml`: the reader turns a molecule or an orbital, and the still picture comes from `models`. The other three kinds are planned. The website has no chapter yet, so you see the moving figure of a chapter in a local build with `chb site pages`.

A moving figure is a folder `interactive/<name>/` with two files. `figure.yaml` has the sliders, the readout, the sentences in both languages, and at least one check:

```yaml
inputs:
  - key: n
    label: {en: "Half-lives, <var>n</var>", vi: "Số chu kì bán huỷ, <var>n</var>"}
    min: 0
    max: 5
    step: 1
    start: 1                # the value of the still picture
readout:
  - key: left
    label: {en: "Left", vi: "Còn lại"}
    unit: "%"
    digits: 1
say:
  half:
    en: "Each half-life takes half of what is left, not half of the start."
    vi: "Mỗi chu kì bán huỷ lấy đi một nửa phần còn lại, không phải một nửa lượng ban đầu."
checks:
  - in: {n: 2}
    out: {left: 25, say: half}
```

`figure.js` has the model and the drawing:

```js
chbFigure("half-lives", {
  view: "0 0 200 100",
  model: function (v) { return { left: 100 * Math.pow(0.5, v.n), say: "half" }; },
  draw: function (v, m, t) { return '<rect class="fill-a" x="0" y="40" width="' + t.f2(2 * m.left) + '" height="20"/>'; },
});
```

Name it on the figure of the text: `::: figure fig:fas-half-life {fig=p2-06-half-life width=1 interactive=half-lives}`. `chb check` reports a missing folder, a bad slider or a check that the model does not pass (K006). The names `orbit` and `projectile` are taken: chb ships them. A model that is too large for JavaScript can run the Go simulation of the volume in the page; `docs/figures.md` of chemistry3-agent says how.

## The drawings on GitHub

`chb` keeps each drawing in a store, under a name that is made from its program, its data, its labels, the figure library and the versions of Tectonic and matplotlib. When one of these changes, the name changes, and `chb` draws the figure again. A run on GitHub starts with an empty computer. So the workflow [figures.yml](../.github/workflows/figures.yml) keeps this store in the cache of GitHub. Each day at 13:41 UTC it draws the figures of main that are new or changed. The workflows that build the website and the books take the store, draw only what is missing, and never write it. The summary of each run says how many drawings came from the store and how many are new.

Each Sunday the workflow starts with an empty store, draws all figures and compares them with the pictures in git. The run is red when a reader would see another picture, and its summary names each one. Then run `chb figs` for these figures and look at each picture before you commit it. To do the same by hand, run `gh workflow run figures.yml -f all=true`.

## The labels in Vietnamese

A program keeps its English labels. The Vietnamese labels of `figs/<code>/<name>.py` are in `i18n/vi/figs/<code>/<name>.yaml`, which maps each English label to its translation. Take the terms from `i18n/vi/glossary.yaml`, and the names of elements and compounds from the rules in [languages.md](languages.md), section 5.

```yaml
# The labels of figs/P2/p2-06-collision.py in Vietnamese.
(a)~before: (a)~trước phản ứng
(b)~transition state: (b)~trạng thái chuyển tiếp
(c)~after: (c)~sau phản ứng
```

Write each label as `chb check --lang vi` prints it in I006, with its math as it is. `chb figs --volume P2 --lang vi` draws each figure that has a sidecar again with the translations and writes `figs/P2/<name>.vi.svg` beside the English picture. The Vietnamese PDF and web pages use this picture when there is one. Formulas and symbols stay as they are: $\mathrm{H_2O}$ is the same in both languages.

In the Vietnamese picture the decimal point of each number in a label becomes a decimal comma: `0.5` becomes 0,5 and `k = 25.0` becomes k = 25,0. The coordinates of the drawing do not change. A figure with numbers but no words needs a sidecar too, so that it gets the commas; a file with only its comment line is enough.
