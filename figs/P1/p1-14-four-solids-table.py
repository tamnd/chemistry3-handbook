"""P1, Chapter 14, fig:sti-four-solids-table. Three questions that sort the solids."""

from _p1_14 import HOT, PULL

from chb.figlib import FULL, figure, tint

ASK = (("Does the solid", "conduct?"), ("Does the melt", "conduct?"), ("Does it melt", "below 300 °C?"))
FOUND = (("metal", "a shared pool", "copper"), ("ions", "opposite charges", "salt"), ("molecules", "pulls between them", "ice"),
         ("a net", "shared pairs", "quartz"))


@figure("p1-14-four-solids-table", size=(FULL, 2.0), kind="drawing",
        alt="Three question boxes in a row. Does the solid conduct? Yes leads down to a metal, as copper. No leads on to: does "
            "the melt conduct? Yes leads down to ions, as salt. No leads on to: does it melt below 300 degrees Celsius? Yes "
            "leads down to molecules, as ice. No leads to a net of shared pairs, as quartz.")
def four_solids_table(c):
    c.fixed = 1.0                                       # one unit is 1 cm
    w, gap = 2.7, 0.82
    for k, (name, glue, example) in enumerate(FOUND):
        x = k * (w + gap)
        c.rounded_rect(x, 0, x + w, 1.75, 0.12, fill=tint(PULL, 0.85), width=0.8)
        c.text((x + w / 2, 1.42), name, pos="center", color=PULL)
        c.text((x + w / 2, 0.9), glue, pos="center", size="footnotesize")
        c.text((x + w / 2, 0.4), f"as {example}", pos="center", size="footnotesize")
        if k < 3:
            c.rounded_rect(x, 3.0, x + w, 4.3, 0.12, fill="white", width=1.0)
            for v, words in zip((3.95, 3.4), ASK[k], strict=True):
                c.text((x + w / 2, v), words, pos="center", size="footnotesize")
            c.arrow((x + w / 2, 3.0), (x + w / 2, 1.75), color=HOT, width=1.4)
            c.text((x + w / 2 + 0.15, 2.4), "yes", pos="right", color=HOT)
        if k < 2:
            c.arrow((x + w, 3.65), (x + w + gap, 3.65), width=1.4)
            c.text((x + w + gap / 2, 3.75), "no", pos="above")
    x = 3 * (w + gap) + w / 2
    c.path([(2 * (w + gap) + w, 3.65), (x, 3.65)], width=1.4)
    c.arrow((x, 3.65), (x, 1.75), width=1.4)
    c.text((x - 0.9, 3.75), "no", pos="above")
    c.view(-0.05, 13.31, -0.1, 4.4)
