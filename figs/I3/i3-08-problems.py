"""I3, Chapter 8, the problems and their answers: fig:mig-two-labels, fig:mig-phosphine-runs, fig:mig-two-labels-answer, fig:mig-cannot,
fig:mig-three-sketches, fig:mig-count-cards."""

from _i3 import CARBON, EMPTY, HYDROGEN, METAL, bold, page, panel, say
from _i3_01 import table
from _i3_08 import beside, chip, look, metal, octa, runs

from chb.figlib import FULL, figure

OPPOSITE, SIDE = ("mark", "CO", "mark", "CO"), ("mark", "mark", "CO", "CO")


@figure("i3-08-problem-two-labels", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="Two acetyl complexes seen from above. In A two marked carbon monoxide stand opposite each other, in B they are neighbours.")
def two(c):
    page(c, FULL, 1.75)
    for k, four in enumerate((OPPOSITE, SIDE)):
        x = 3.6 + 6.4 * k
        say(c, x - 2.3, 3.9, bold("AB"[k]), size="large")
        look(c, (x, 2.2), "acetyl", four, 1.4)


@figure("i3-08-problem-rate-with-phosphine", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Six points of the observed rate constant against the concentration of a phosphine. They rise at first and then bend towards a ceiling.")
def phosphine(c):
    page(c, FULL, 2.3)
    x0, y0, w, h = 1.3, 1.05, 11.5, 4.1
    fx, fy = (lambda v: x0 + w * v / 0.55), (lambda v: y0 + h * v / 7)
    for v in range(0, 8):
        c.segment((x0, fy(v)), (x0 + w, fy(v)), color="light", width=0.6)
        say(c, x0 - 0.12, fy(v), str(v), pos="left", size="footnotesize")
    for i in range(0, 12):
        c.segment((fx(0.05 * i), y0), (fx(0.05 * i), y0 + h), color="light", width=0.6)
        if i % 2 == 0:
            say(c, fx(0.05 * i), y0 - 0.3, f"{0.05 * i:.1f}", size="footnotesize")
    c.segment((x0, y0), (x0 + w, y0), width=1.0)
    c.segment((x0, y0), (x0, y0 + h), width=1.0)
    for a, k in runs("problem"):
        c.circle((fx(a), fy(k)), 0.095, fill=METAL, color=METAL)
    say(c, x0 + w / 2, y0 - 0.72, r"[phosphine] in mol/L", size="footnotesize")
    say(c, x0, y0 + h + 0.32, r"$k_\mathrm{obs}$ in $10^{-4}\,\mathrm{s^{-1}}$, computed runs", pos="right", size="footnotesize")


@figure("i3-08-answer-two-labels", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="Two rows with four products each. In row A one mark opposite the methyl group or two marks beside it. In row B one mark beside the methyl group, or two marks of "
            "which one is opposite.")
def answer(c):
    page(c, FULL, 2.9)
    for row, (four, words) in enumerate(((OPPOSITE, ("trans", "cis, cis", "trans", "cis, cis")), (SIDE, ("cis", "cis", "cis, trans", "cis, trans")))):
        y = 5.65 - 3.65 * row
        say(c, 0.3, y + 0.95, bold("AB"[row]), size="large")
        for k in range(4):
            x = 1.95 + 3.25 * k
            after = list(four)
            after[k] = "CH3"
            look(c, (x, y), "CO", after, 0.95)
            say(c, x, y - 1.55, bold(words[k]))


@figure("i3-08-problem-which-cannot-go-back", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Four metal alkyls, each with an empty place. A has an ethyl group, B a ring of the metal and four carbon atoms, C a benzyl group, D a butyl group.")
def cannot(c):
    page(c, FULL, 1.8)
    y = 1.45
    for k in range(4):
        x = 0.75 + 3.35 * k
        say(c, x - 0.4, 4.1, bold("ABCD"[k]), size="large")
        m = (x + 0.3, y)
        if k == 0:
            c.path([m, (x + 1.2, y + 0.45), (x + 2.0, y)], color="ink", width=1.7)
        elif k == 1:
            c.polygon([m, (x + 1.15, y + 0.72), (x + 2.05, y + 0.42), (x + 2.05, y - 0.42), (x + 1.15, y - 0.72)], color="ink", width=1.7)
        elif k == 2:
            o = (x + 1.95, y + 0.1)
            pts = [(o[0] + 0.62 * a, o[1] + 0.62 * b) for a, b in ((-0.866, 0.5), (0, 1), (0.866, 0.5), (0.866, -0.5), (0, -1), (-0.866, -0.5))]
            c.path([m, (x + 0.85, y + 0.75), pts[0]], color="ink", width=1.7)
            c.polygon(pts, color="ink", width=1.7)
            for i in (0, 2, 4):
                beside(c, pts[i], pts[i + 1], near=o)
        else:
            c.path([m, (x + 0.95, y + 0.42), (x + 1.6, y), (x + 2.25, y + 0.42)], color="ink", width=1.7)
            c.path([(x + 0.95, y + 0.42), (x + 0.95, y + 1.15)], color="ink", width=1.7)
        c.rounded_rect(m[0] - 0.45, y + 0.95, m[0] + 0.33, y + 1.43, 0.2, color=EMPTY, width=1.2, dash="dashed")
        say(c, m[0] - 0.06, y + 1.19, "empty", color=EMPTY, size="footnotesize")
        metal(c, m, r=0.32)


@figure("i3-08-problem-three-sketches", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="Three sketches of the product with an empty place. In A the acetyl group stands at the side and the upper place is empty. In B the acetyl group stands at the side and "
            "the lower place is empty. In C the methyl group stands above and a side place is empty.")
def sketches(c):
    page(c, FULL, 2.0)
    for k, held in enumerate(({"up": "empty", "bl": "acetyl", "down": "CO"}, {"up": "CO", "bl": "acetyl", "down": "empty"}, {"up": "CH3", "bl": "empty", "down": "CO"})):
        x = 2.5 + 4.4 * k
        say(c, x - 1.8, 4.6, bold("ABC"[k]), size="large")
        octa(c, (x, 2.5), **held, fl="CO", fr="CO", br="CO")


@figure("i3-08-problem-draw-the-ethyl", size=(FULL, 1.6), aspect="auto", kind="mechanism",
        alt="A metal with a hydrogen atom and beside it ethene, with an arrow to an empty frame.")
def ethyl(c):
    page(c, FULL, 1.6)
    m, y = (2.4, 1.1), 1.1
    c.segment(m, (2.4, y + 1.6), color=CARBON, width=1.7)
    chip(c, (2.4, y + 1.7), "H")
    c.segment((4.3, y), (4.3, y + 1.6), color=CARBON, width=1.7)
    beside(c, (4.3, y), (4.3, y + 1.6), CARBON, 1.7, m)
    c.segment(m, (4.15, y + 0.8), color=EMPTY, width=1.2, dash="dashed")
    metal(c, m)
    for dy in (0.0, 1.6):
        say(c, 4.5, y + dy, r"$\mathrm{CH_2}$", pos="right", color=HYDROGEN if dy > 9 else "ink")
    c.arrow((6.2, y + 0.8), (7.8, y + 0.8), width=1.7)
    panel(c, 8.6, 0.25, 12.9, 3.85)
    say(c, 10.75, 2.05, "?", size="Large", color="mutedtext")


@figure("i3-08-problem-count-cards", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table to fill in with three steps in the rows and the columns count before, count after, oxidation number before and after, and what the step is called.")
def cards(c):
    page(c, FULL, 1.75)
    table(c, 0.1, 4.2, [5.9, 1.9, 1.9, 3.6], [("the step", "before", "after", "oxidation number"),
                                               (r"$\mathrm{HCo(CO)_3(C_2H_4)\rightarrow C_2H_5Co(CO)_3}$", "", "", ""),
                                               (r"$\mathrm{C_2H_5Co(CO)_4\rightarrow C_2H_5COCo(CO)_3}$", "", "", ""),
                                               (r"$\mathrm{CpFe(CO)C_2H_5\rightarrow CpFe(CO)(H)(C_2H_4)}$", "", "", "")], 0.95)
