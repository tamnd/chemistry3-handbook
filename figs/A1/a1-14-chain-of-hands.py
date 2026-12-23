"""A1, Chapter 14, fig:qua-hands. The chain of hands from the well to the report, with one link that has no entry. The case is invented."""

from _a1_14 import ANALYTE, LIMIT, RIGHT, cross, hook, lines, page, tint, words

from chb.figlib import FULL, figure

LINKS = (("the well", ("Anna", "4 May, 9:10", "filled, closed")), ("the car", ("Anna", "4 May, 9:30", "in a cool box")), ("the desk", ("?", "", "nothing written")),
         ("the fridge", ("Ben", "4 May, 16:00", "put in, 4 °C")), ("the lab", ("Chris", "5 May, 8:15", "opened, measured")))


@figure("a1-14-chain-of-hands", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Five fields joined by the rings of a chain. The well: Anna, 4 May, 9:10, filled and closed. The car: Anna, 9:30, in a cool box. The desk: a question mark, nothing written, and the chain is broken there. The fridge: "
            "Ben, 16:00. The lab: Chris, 5 May, 8:15, opened and measured.")
def chain(c):
    page(c, FULL, 1.85)
    for k, (place, rows) in enumerate(LINKS):
        x, bad = 0.1 + 2.7 * k, k == 2
        ink = LIMIT if bad else ANALYTE
        c.rounded_rect(x, 0.35, x + 2.45, 3.0, 0.12, fill=tint(ink, 0.93), color=ink, width=1.3 if bad else 0.9, )
        words(c, (x + 1.22, 2.6), r"\textbf{" + place + "}")
        lines(c, x + 1.22, 2.0, rows, step=0.55, colour=ink if bad else "ink")
        if bad:
            for s in (-1, 1):
                c.path([(x + 1.22 + s * 1.35, 3.95), (x + 1.22 + s * 0.65, 3.95 + 0.12)], color="#6B7280", width=2.4)
            cross(c, x + 1.22, 3.95, r=0.2)
        else:
            c.rounded_rect(x + 0.55, 3.72, x + 1.9, 4.2, 0.23, color="#6B7280", width=2.4)
        if k in (0, 3):
            c.rounded_rect(x + 1.72, 3.82, x + 3.45, 4.1, 0.13, color="#6B7280", width=2.4)
