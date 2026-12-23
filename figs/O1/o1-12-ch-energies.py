"""O1, Chapter 12, fig:rad-ch-energies. The C-H bonds of Table B as bars, from 0."""

from _o1_12 import CENTRE, IN, KJ, OUT, WRONG, page, tint, words

from chb.figlib import FULL, figure

H = 2.9
ROWS = [("vinyl-H", "on a carbon of a double bond", "muted"), ("methyl-H", "in methane", "muted"), ("primary-H", "primary", IN),
        ("secondary-H", "secondary", CENTRE), ("tertiary-H", "tertiary", OUT), ("benzylic-H", "beside a benzene ring", WRONG),
        ("allylic-H", "beside a double bond", WRONG)]


@figure("o1-12-ch-energies", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven bars from zero for the energy of a C-H bond in kilojoules per mole: 463 on a carbon of a double bond, 439 in methane, 423 "
            "primary, 413 secondary, 404 tertiary, 376 beside a benzene ring, 372 beside a double bond.")
def ch_energies(c):
    page(c, FULL, H)
    x0, k = 4.6, 7.4 / 500
    for i, (name, text, colour) in enumerate(ROWS):
        y = 6.75 - 0.82 * i
        c.polygon([(x0, y - 0.27), (x0 + k * KJ[name], y - 0.27), (x0 + k * KJ[name], y + 0.27), (x0, y + 0.27)],
                  fill=tint(colour if colour != "muted" else "#6B7280", 0.55), color="ink", width=0.6)
        words(c, x0 - 0.2, y, text, pos="left")
        words(c, x0 + k * KJ[name] + 0.2, y, str(KJ[name]), pos="right")
    c.segment((x0, 1.35), (x0, 7.1), color="ink", width=0.9)
    c.segment((x0, 1.35), (x0 + k * 500, 1.35), color="ink", width=0.9)
    for v in range(0, 501, 100):
        c.segment((x0 + k * v, 1.35), (x0 + k * v, 1.23), color="ink", width=0.8)
        words(c, x0 + k * v, 0.95, str(v))
    words(c, x0 + k * 250, 0.4, "energy of the C-H bond in kJ/mol")
