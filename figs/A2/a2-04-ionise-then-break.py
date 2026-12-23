"""A2, Chapter 4, fig:frg-ionise-then-break. A large step to the ion of hexane, and from there a short one to the piece."""

from _a2_04 import FULL, GREY, ION, LOST, figure, page, tex, tint, words

ION_AT, PIECE_AT = 10.13, 11.03            # eV, linstrom2026
BOND = 372 / 96.485                        # eV, a C-C bond of propane, blanksby2003


@figure("a2-04-ionise-then-break", size=(FULL, 3.1), aspect="auto", kind="energy-profile",
        alt="Levels of energy in electronvolts on an axis from 0 to 12. Hexane lies at 0. An arrow of 10.13 leads to its ion. From there a "
            "short arrow of 0.90 leads to a butyl ion and an ethyl radical at 11.03. At the right two bars compare what the break "
            "costs: 3.86 for a carbon-carbon bond of a molecule of propane, and 0.90 in the ion of hexane.")
def ionise(c):
    page(c, FULL, 3.1)
    y = lambda e: 0.95 + e * 0.52
    c.arrow((1.15, y(0)), (1.15, y(12.6)), color="ink", width=0.7)
    for e in range(0, 13, 2):
        c.tick((1.15, y(e)), (1, 0), length=5)
        c.label((1.15, y(e)), str(e), pos="left", size="footnotesize", gap=4, tick=True)
    words(c, 2.15, 7.6, "energy, eV")
    for x0, x1, e, ink in ((1.7, 3.7, 0, "ink"), (3.4, 5.6, ION_AT, ION), (5.6, 8.0, PIECE_AT, ION)):
        c.segment((x0, y(e)), (x1, y(e)), color=ink, width=2.2)
    words(c, 2.7, y(0) - 0.35, "hexane, " + tex("C6H14"))
    c.arrow((3.55, y(0) + 0.05), (3.55, y(ION_AT) - 0.05), color=GREY, width=1.4)
    words(c, 4.65, y(5), "10.13 eV")
    words(c, 4.65, y(5) - 0.45, "one electron")
    words(c, 4.45, y(ION_AT) - 0.38, tex("C6H14", "+"), colour=ION)
    c.arrow((5.75, y(ION_AT)), (5.75, y(PIECE_AT) - 0.04), color=LOST, width=1.4)
    c.segment((5.5, y(ION_AT)), (5.95, y(ION_AT)), color=GREY, width=0.6, dash="dashed")
    words(c, 6.6, y(ION_AT) - 0.3, "0.90 eV", colour=LOST)
    words(c, 6.8, y(PIECE_AT) + 0.35, tex("C4H9", "+") + " and " + tex("C2H5"), colour=ION)
    c.segment((8.45, 0.4), (8.45, 7.4), color="light", width=0.6)
    words(c, 10.95, 7.1, "What does the break cost?")
    for x, e, a, b, ink in ((9.8, BOND, "in a molecule", "(propane)", GREY), (12.1, PIECE_AT - ION_AT, "in the ion", "of hexane", ION)):
        top = 1.75 + e * 1.15
        c.polygon([(x - 0.5, 1.75), (x + 0.5, 1.75), (x + 0.5, top), (x - 0.5, top)], color=ink, width=1.0, fill=tint(ink, 0.8))
        words(c, x, top + 0.3, f"{e:.2f} eV")
        words(c, x, 1.4, a)
        words(c, x, 0.95, b)
    c.segment((8.9, 1.75), (13.0, 1.75), color="ink", width=0.7)
