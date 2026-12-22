"""F2, Chapter 3, fig:eha-summary-map. Eyes, hands and air: what each thing stops, for how long, and what goes past it."""

from _f2_03 import GLASS, GLOVE, GOOD, LIQUID, STEEL, beaker, goggles, head, hood, open_hand

from chb.figlib import FULL, figure, tint

COLUMNS = [("goggles", GOOD, ("a splash,", "from every side"), ("as long as they", "are on the eyes"), ("a vapour",)),
           ("a glove", GLOVE, ("a drop of the", "right substance"), ("minutes: read", "them in the chart"), ("whoever stays", "in too long")),
           ("a hood", GLASS, ("a vapour, and", "part of a splash"), ("while the air has", "a free way"), ("a fast arm, or a", "bottle at the edge"))]
ROWS = [("it stops", 3.2), ("for how long", 1.65), ("what beats it", 0.1)]


@figure("f2-03-summary-delay-not-wall", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A map with three columns under one bar. The bar says: first of all, leave it out, take another or less, close it in. Goggles stop a splash from every side, as long as "
            "they are on the eyes; a vapour beats them. A glove stops a drop of the right substance, for the minutes in the chart; whoever stays in too long is not protected. "
            "A hood stops a vapour and part of a splash, while the air has a free way; a fast arm or a bottle at the edge beats it.")
def summary(c):
    c.view(0, 13.4, 0, 8.1)
    c.rounded_rect(0.1, 7.15, 13.3, 7.95, 0.12, fill=tint(STEEL, 0.75), color=STEEL, width=1.0)
    c.text((6.7, 7.55), r"\strut first of all: leave it out, take another or less, close it in", gap=0)
    for words, y in ROWS:
        c.text((0.1, y + 0.6), r"\strut " + words, pos="right", gap=0, color=LIQUID if words.startswith("what") else "ink")
    for i, (name, colour, *cells) in enumerate(COLUMNS):
        x0 = 2.75 + 3.58 * i
        x = x0 + 1.7
        if i == 0:
            head(c, (x - 0.55, 5.8), 0.92)
            goggles(c, (x - 0.55, 5.8), 0.92)
        elif i == 1:
            open_hand(c, (x - 0.55, 5.35), 0.93, arm=0.5)
        else:
            hood(c, (x - 0.95, 5.0), 0.4, sash=1.5, duct=0.4)
            beaker(c, x - 0.35, 5.0, 0.3, 0.33)
        c.text((x + (0.98 if i < 2 else 1.02), 5.8), r"\strut " + name, gap=0, color=colour)
        for (words, y), lines in zip(ROWS, cells, strict=True):
            bad = words.startswith("what")
            c.rounded_rect(x0, y, x0 + 3.4, y + 1.25, 0.12, fill=tint(LIQUID if bad else colour, 0.88), color=LIQUID if bad else colour, width=0.9)
            for k, line in enumerate(lines):
                c.text((x, y + 0.625 + 0.26 * (len(lines) - 1) - 0.52 * k), r"\strut " + line, gap=0)
