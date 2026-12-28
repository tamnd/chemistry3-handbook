"""I3, Chapter 5, the lab, the summary and a problem. fig:mca-exit-lab, fig:mca-summary, fig:mca-problem-gases, fig:mca-answer-gases."""

from _i3 import CARBON, DISC, EDGE, EMPTY, HYDROGEN, METAL, OTHER, PHOSPHINE, SHORE, bold, page, panel, say
from _i3_alkyl import at, group, hydrogen, line, metal

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def slip(c, x, y, word, hue, w=1.05, h=1.05):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color=hue, width=1.2, fill=tint(hue, 0.85) if hue != EMPTY else "white")
    say(c, x, y, word)


@figure("i3-05-sheet-of-exits", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Left, a square card with the word metal and six dashed places round it: three on top and three below. Slips alpha, beta and H form a bow from the upper left place to the "
            "upper middle one. Right, the slips to cut: alpha, beta, H, six times full, three free, and a long strip with the words two hands.")
def sheet(c):
    page(c, FULL, 3.1)
    x0, y0, s = 1.0, 1.9, 3.3
    c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], fill=DISC, color=EDGE, width=1.2)
    say(c, x0 + s / 2, y0 + s / 2 + 0.25, "metal", size="normalsize")
    say(c, x0 + s / 2, y0 + s / 2 - 0.3, "8 by 8 cm", size="small")
    spots = [(x0 + s * (k + 0.5) / 3, y0 + s + 0.56) for k in range(3)] + [(x0 + s * (k + 0.5) / 3, y0 - 0.56) for k in range(3)]
    for x, y in spots:
        c.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], fill="white", color=EMPTY, width=1.3, dash="dashed")
    slip(c, *spots[0], r"$\alpha$", CARBON, 0.96, 0.96)
    slip(c, spots[0][0] + 0.5, spots[0][1] + 0.98, r"$\beta$", CARBON, 0.96, 0.96)
    slip(c, *spots[1], "H", HYDROGEN, 0.96, 0.96)
    slip(c, *spots[2], "full", METAL, 0.96, 0.96)
    c.segment((5.6, 0.3), (5.6, 7.6), color="light", width=0.9)
    say(c, 6.0, 7.35, bold("slips of 2 by 2 cm"), pos="right")
    for k, (w, hue) in enumerate(((r"$\alpha$", CARBON), (r"$\beta$", CARBON), ("H", HYDROGEN))):
        slip(c, 6.6 + 1.25 * k, 6.3, w, hue)
    say(c, 10.0, 6.3, "the chain", pos="right", size="small")
    for k in range(6):
        slip(c, 6.6 + 1.25 * k, 4.95, "full", METAL)
    for k in range(3):
        slip(c, 6.6 + 1.25 * k, 3.6, "", SHORE)
    say(c, 10.0, 3.6, "free, for changes", pos="right", size="small")
    say(c, 6.0, 2.55, bold("a strip of 2 by 8 cm"), pos="right")
    c.rounded_rect(6.08, 1.15, 6.08 + 4.2, 2.2, 0.06, color=PHOSPHINE, width=1.2, fill=tint(PHOSPHINE, 0.85))
    say(c, 8.18, 1.68, "two hands")
    say(c, 10.5, 1.68, "takes two places", pos="right", size="small")
    say(c, 2.65, 0.4, "six places round the card", size="small")


@figure("i3-05-summary-exits", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with three columns: the exit, what closes it, a witness. Beta hydrogen, as an alkene: no beta hydrogen, six methyl on tungsten; no empty place, titanium with a neighbour with two hands; no "
            "common plane, a ring of platinum. Alpha hydrogen, as an alkane: no second alkyl close to the first, Schrock's tantalum. Breaking in the middle: a stronger bond, lead in the heat and relatives of vitamin B12.")
def summary(c):
    page(c, FULL, 2.9)
    xs = (0.2, 4.6, 8.9)
    for x, w in zip(xs, ("the exit", "what closes it", "somebody has seen"), strict=True):
        say(c, x, 6.95, bold(w), pos="right")
    c.segment((0.1, 6.55), (13.36, 6.55), color=SHORE, width=1.0)
    say(c, xs[0], 5.95, "a beta hydrogen goes over,", pos="right")
    say(c, xs[0], 5.45, "an alkene leaves", pos="right")
    rows = (("no beta hydrogen", "six methyl on tungsten"), ("no empty place", "titanium with two hands"), ("no common plane", "a ring of platinum"))
    for k, (a, b) in enumerate(rows):
        say(c, xs[1], 5.95 - 0.7 * k, a, pos="right")
        say(c, xs[2], 5.95 - 0.7 * k, b, pos="right")
    c.segment((0.1, 4.0), (13.36, 4.0), color="light", width=0.8)
    say(c, xs[0], 3.45, "an alpha hydrogen goes,", pos="right")
    say(c, xs[0], 2.95, "an alkane leaves", pos="right")
    say(c, xs[1], 3.45, "no second alkyl", pos="right")
    say(c, xs[1], 2.95, "close to the first", pos="right")
    say(c, xs[2], 3.45, "Schrock's tantalum: it", pos="right")
    say(c, xs[2], 2.95, "stops at a double bond", pos="right")
    c.segment((0.1, 2.4), (13.36, 2.4), color="light", width=0.8)
    say(c, xs[0], 1.85, "the bond breaks into", pos="right")
    say(c, xs[0], 1.35, "two radicals", pos="right")
    say(c, xs[1], 1.85, "a stronger bond", pos="right")
    say(c, xs[2], 1.85, "lead in the heat,", pos="right")
    say(c, xs[2], 1.35, "relatives of vitamin B$_{12}$", pos="right")
    c.segment((0.1, 0.8), (13.36, 0.8), color=SHORE, width=1.0)
    say(c, 0.2, 0.4, "Ask twice: how deep is the valley, and where is the pass?", pos="right", size="small")


@figure("i3-05-problem-decomposition-gases", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for the gases from four compounds with two equal groups R on one metal. A: ethene 1.0 and ethane 1.0. B: methane 1.4. C: but-1-ene 1.0 and butane 1.0. D: ethane 1.0.")
def gases(c):
    page(c, FULL, 2.6)
    y0, k = 1.5, 2.6
    c.segment((1.2, y0), (13.3, y0), color="ink", width=1.0)
    c.segment((1.2, y0), (1.2, y0 + 1.6 * k), color="ink", width=1.0)
    for v in (0, 0.5, 1.0, 1.5):
        c.segment((1.2, y0 + k * v), (1.08, y0 + k * v), color="ink", width=1.0)
        say(c, 1.0, y0 + k * v, f"${v}$", pos="left", size="small")
    say(c, 0.15, 6.2, "moles of gas for one mole of the metal, invented", pos="right", size="small")
    bars = (("A", 2.9, (("ethene", 1.0), ("ethane", 1.0))), ("B", 6.0, (("methane", 1.4),)), ("C", 8.9, (("but-1-ene", 1.0), ("butane", 1.0))), ("D", 12.0, (("ethane", 1.0),)))
    for name, x, gas in bars:
        for n, (w, v) in enumerate(gas):
            p = x + (n - (len(gas) - 1) / 2) * 1.55
            hue = OTHER if "ene" in w else METAL
            c.polygon([(p - 0.45, y0), (p + 0.45, y0), (p + 0.45, y0 + k * v), (p - 0.45, y0 + k * v)], fill=tint(hue, 0.6), color=hue, width=1.0)
            say(c, p, y0 + k * v + 0.28, str(v), size="small")
            say(c, p, y0 - 0.35, w, size="small")
        say(c, x, 0.55, bold(name))


@figure("i3-05-answer-decomposition", size=(FULL, 2.25), aspect="auto", kind="mechanism",
        alt="Three stages. A metal with two ethyl groups; the metal with a filled hydrogen atom and one ethyl group while ethene leaves; the bare metal while ethane leaves.")
def answer(c):
    page(c, FULL, 2.25)
    mid = []
    for k, title in enumerate(("two ethyl groups", "ethene leaves", "ethane leaves")):
        x = 0.05 + 4.75 * k
        panel(c, x, 0.05, x + 3.9, 5.6, title)
        m = (x + 1.2, 2.3)
        if k < 2:
            a = at(m, 0, 1.25)
            b = at(a, 1.0, 0.45)
            line(c, m, a)
            line(c, a, b)
            group(c, a, "CH_2")
            group(c, b, "CH_3")
        if k == 0:
            a = at(m, 1.2, 0)
            b = at(a, 0.8, -0.8)
            line(c, m, a)
            line(c, a, b)
            group(c, a, "CH_2")
            group(c, b, "CH_3")
        if k == 1:
            h = at(m, 1.0, 0)
            line(c, m, h)
            hydrogen(c, h, True, 0.22, "small")
            c.label((x + 2.75, 0.75), r"\mathrm{CH_2{=}CH_2}", pos="center", gap=0, color=OTHER)
            c.arrow((x + 1.0, 1.6), (x + 1.5, 1.0), color="ink", width=1.3)
        if k == 2:
            c.label((x + 2.6, 3.7), r"\mathrm{H{-}CH_2{-}CH_3}", pos="center", gap=0, color=OTHER)
            c.arrow((x + 1.45, 2.75), (x + 1.95, 3.3), color="ink", width=1.3)
            say(c, x + 1.95, 1.0, "The metal counts 2 less.", size="small")
        metal(c, m)
        if k < 2:
            mid.append(x)
    for x in mid:
        c.arrow((x + 3.94, 2.75), (x + 4.46, 2.75), color="ink", width=1.6)
