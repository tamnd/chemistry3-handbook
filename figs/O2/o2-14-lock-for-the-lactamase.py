"""O2, Chapter 14, fig:ser-lock. Clavulanic acid keeps the lactamase busy, and penicillin goes on to the enzyme of the wall."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, WALL, body, goes, lines, math, page, panel, shape, tint, words

from chb.figlib import FULL, figure

H = 2.95


@figure("o2-14-lock-for-the-lactamase", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows. Above, clavulanic acid with its ring of four goes to a violet lactamase, and a teal piece fills its pocket: the enzyme is busy. Below, penicillin G with its ring of "
            "four goes past to the enzyme of the wall, and fills its pocket too. Beside this enzyme a green thread of the wall has loose ends.")
def lock(c):
    page(c, FULL, H)
    for y0, name, mol, bond, place in ((3.8, "clavulanic acid", "clavulanic-acid", 0.52, 2.35), (0.08, "penicillin G", "penicillin-g", 0.52, 2.75)):
        panel(c, 0.08, y0, 13.38, y0 + 3.6, "muted", 0.985)
        shape(c, mol, place, y0 + 1.95, bond=bond)
        words(c, 0.3, y0 + 0.35, name, pos="right")
        goes(c, (5.35, y0 + 1.9), (6.85, y0 + 1.9), "ink", 1.1)
        x, y = 8.6, y0 + 1.85
        body(c, [(x - 1.35, y + 0.75), (x - 0.4, y + 1.3), (x + 0.8, y + 1.15), (x + 1.4, y + 0.1), (x + 0.9, y - 1.1), (x - 0.4, y - 1.25), (x - 1.35, y - 0.8), (x - 0.35, y - 0.35),
                 (x - 0.3, y + 0.35)])
        c.rounded_rect(x - 1.1, y - 0.3, x - 0.28, y + 0.3, 0.1, fill=tint(CENTRE, 0.4), color=CENTRE, width=1.1)
        c.path([(x - 0.28, y), (x + 0.1, y)], color=IN, width=2.2)
        words(c, x + 0.4, y, "O", IN)
    lines(c, 11.8, 6.0, ["lactamase:", "busy"], ENZYME)
    lines(c, 11.8, 3.05, ["enzyme of the wall:", "locked"], ENZYME)
    y = 1.6
    c.path([(10.55, y), (13.15, y)], color=WALL, width=1.0)
    c.path([(10.55, y - 1.0), (13.15, y - 1.0)], color=WALL, width=1.0)
    for i in range(6):
        x = 10.7 + 0.46 * i
        for yy in (y, y - 1.0):
            c.polygon([(x + 0.15 * math.cos(math.radians(60 * k)), yy + 0.15 * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(WALL, 0.65), color=WALL, width=0.8)
        if i % 2:
            c.path([(x, y - 0.15), (x, y - 0.36)], color=OUT, width=1.6)
            c.path([(x, y - 0.64), (x, y - 0.85)], color=OUT, width=1.6)
