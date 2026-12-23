"""A2, Chapter 4, fig:frg-lab-sheet. A grid with heptane drawn in, and an empty one to copy."""

from _a2_04 import FULL, INK, ION, figure, mass, page, record, words


@figure("a2-04-lab-sheet", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Two grids, one above the other, with the mass from 20 to 150 to the right and the height from 0 to 100 upwards. In the upper one "
            "heptane is drawn: 43 with 100, 57 with 54, 71 with 69, 29 with 32 and the molecular ion 100 with 31, odd peaks in colour and even peaks "
            "in black. The lower grid is empty.")
def sheet(c):
    page(c, FULL, 3.5)
    for y0, full in ((5.35, True), (1.1, False)):
        s = mass(c, (1.0, 13.2, y0, y0 + 2.6), (), 20, 150, range(20, 151, 10), axis="" if full else "$m/z$", mark=False)
        for m in range(20, 151, 10):
            c.segment((s.x(m), y0), (s.x(m), s.y(1)), color="light", width=0.5)
        for h in range(0, 101, 25):
            c.segment((1.0, s.y(h / 100)), (13.2, s.y(h / 100)), color="light" if h else "ink", width=0.5 if h else 0.7)
            if h % 50 == 0:
                c.label((1.0, s.y(h / 100)), str(h), pos="left", size="footnotesize", gap=4, tick=True)
        if full:
            for m, h in record("N_HEPTANE", 2.5):
                n = round(m)
                s.bar(n, h / 100, ION if n % 2 else INK, width=2.4)
                if n in (29, 43, 57, 71, 85, 100):
                    s.name(n, h / 100, str(n), colour=ION if n % 2 else INK)
            words(c, s.x(125), s.y(0.87), "heptane, 100")
        else:
            words(c, s.x(125), s.y(0.87), "name and mass:", colour="mutedtext")
