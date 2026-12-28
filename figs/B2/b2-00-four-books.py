"""B2, How to use this book, fig:b2-four-books. The four books, what each one counts, when it closes and what it tells, and the signs of the carriers."""

from _b2 import BOOKS, STRUT, adp, atp, carbon, page, phosphate, proton, sign, tint, tray
from _b2_00 import BLUE, W
from chb.figlib import FULL, figure

HEAD = ("the book", "what you count", "it closes when", "it tells you")
ROWS = [("carbon", "carbon atoms, in and out", "none is lost", "where an atom went"),
        ("electrons", "pairs on trays", "each giver has a taker", "what oxygen has to take"),
        ("protons", r"$\mathrm{H^+}$ and charge", "both sides agree", "what turns the wheel"),
        ("Gibbs energy", "kJ/mol, real amounts", "the sum is negative", "why this way, not back")]
COLS = (0.15, 2.95, 6.65, 9.75)
H, TOP, SIZE = 0.68, 5.85, (FULL, 2.55)


@figure("b2-00-four-books", size=SIZE, aspect="auto", kind="map",
        alt="A table of the four books. Carbon: count the atoms in and out; it closes when none is lost; it tells where an atom went. Electrons: count pairs on trays; it closes when each giver has a taker; it tells what oxygen has to take. "
            "Protons: count H+ and charge; it closes when both sides agree; it tells what turns the wheel. Gibbs energy: count kJ/mol with real amounts; it closes when the sum is negative; it tells why this way and not back. "
            "Below stand the signs of the carriers: ATP and ADP as triangles with three and two full corners, phosphate as a disc, NADH and FADH2 as round and square trays with two dots, the same trays empty, H+ as a plus in a circle, and a labelled carbon atom.")
def f(c):
    page(c, *SIZE)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, TOP + 0.3), STRUT + t, pos="right", size="small", color="mutedtext", gap=0)
    for k, (book, *row) in enumerate(ROWS):
        y = TOP - H * (k + 0.5)
        if k % 2 == 0:
            c.polygon([(0.05, y - H / 2), (W, y - H / 2), (W, y + H / 2), (0.05, y + H / 2)], fill=tint(BLUE, 0.93), color=None)
        sign(c, book, COLS[0] + 0.25, y, r=0.15)
        c.text((COLS[0] + 0.6, y), STRUT + book, pos="right", color=BOOKS[book], gap=0)
        for x, t in zip(COLS[1:], row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
    y = 1.75
    c.text((COLS[0], 2.6), STRUT + "the signs on the maps", pos="right", size="small", color="mutedtext", gap=0)
    atp(c, 0.8, y)
    adp(c, 2.2, y)
    phosphate(c, 3.4, y)
    tray(c, 4.6, y)
    tray(c, 6.0, y, full=False)
    tray(c, 7.4, y, square=True)
    tray(c, 8.8, y, full=False, square=True)
    proton(c, 10.1, y)
    c.text((10.1, y - 0.13), STRUT + r"$\mathrm{H^+}$", pos="below", gap=4)
    carbon(c, 11.7, y, labelled=True)
    c.text((11.7, y - 0.2), STRUT + "marked carbon", pos="below", gap=4)
