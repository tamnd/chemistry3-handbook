"""O1, Chapter 14, fig:map-problem-plan. Three plans with one fault each."""

from _o1_14 import mol, page, way, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o1-14-problem-wrong-plan", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three plans. A: 2-bromo-2-methylpropane with cyanide to 2,2-dimethylpropanenitrile. B: propene with hydrogen bromide "
            "to 1-bromopropane, and then with cyanide to butanenitrile. C: butan-1-ol with the chloride ion to 1-chlorobutane.")
def wrong_plan(c):
    page(c, FULL, H)
    rows = (("2-bromo-2-methylpropane", "CN$^-$", "2-2-dimethylpropanenitrile"),
            ("propene", "HBr", "1-bromopropane", "CN$^-$", "butanenitrile"),
            ("butan-1-ol", "Cl$^-$", "1-chlorobutane"))
    for k, row in enumerate(rows):
        y = 6.15 - 2.45 * k
        words(c, 0.25, y, "ABC"[k], "accent", "right")
        x = 0.95
        for i, t in enumerate(row):
            if i % 2:
                way(c, x + 0.1, y, 1.2)
                words(c, x + 0.7, y + 0.42, t, "ink")
                x += 1.55
            else:
                x = mol(c, t, x, y, 0.85).box[2] + 0.15
        if k < 2:
            c.segment((0.2, y - 1.2), (13.2, y - 1.2), color="light", width=0.8)
