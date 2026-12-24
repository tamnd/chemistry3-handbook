"""F5, Chapter 13, the opening: a hundred tries, and one result in three views."""

from _f5_13 import BAD, CHOSEN, FILL, FINE, FULL, GOOD, RAW, RED, STRUT, YELLOW, arrow, cross, cuvette, figure, folder, np, page, say, sheet, tick, tint

from chb.figlib import chem as ch

RAN, ALL = 952, 3829                                       # programs that ran to the end, and all without the ones that ran out of time (trisovic2022)


def round_trip(pts, n=8):
    """A smooth closed line through these points."""
    p, out = np.array(pts, float), []
    for k in range(len(p)):
        a, b, c, d = p[k - 1], p[k], p[(k + 1) % len(p)], p[(k + 2) % len(p)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3)))
    return out


@figure("f5-13-opening-hundred-strangers", size=(FULL, 2.15), kind="drawing",
        alt="A hundred squares in four rows of 25. The 25 squares of the top row are filled and have a tick: these programs ran to the end. The 75 squares below are empty and have a small cross: these programs stopped with an error.")
def opening(c):
    page(c, FULL, 2.15)
    good = round(100 * RAN / ALL)
    assert good == 25
    p, a, x0 = 0.525, 0.43, 0.17
    for k in range(100):
        x, y = x0 + (k % 25) * p, 3.95 - (k // 25) * 0.62 - (0.35 if k >= good else 0)
        c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(GOOD, 0.35) if k < good else "white", color=GOOD if k < good else RAW, width=1.0)
        if k < good:
            tick(c, x + a / 2, y + a / 2, r=0.11, color="ink")
        else:
            cross(c, x + a / 2, y + a / 2, r=0.075)
    say(c, x0, 4.85, "25 ran to the end", 13, color=GOOD)
    say(c, x0, 1.0, "75 stopped with an error", 13, color=BAD)
    say(c, x0, 0.45, "One square is one program in a hundred, started as it was found.", 13, color=RAW)


@figure("f5-13-three-views-result", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of one result. What you see: two glass cells in a beam of light, the first with a yellow solution, the second with a red one. What the particles do: a large enzyme holds a dye molecule with a closed square ring, and a dye molecule with an "
            "open ring leaves it. What the symbols say: a folder with a sheet of readings, an arrow with the word program, a table that a program made, and below them K M equals 30.2 micromoles per litre.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.path([(0.3, 4.4), (9.7, 4.4)], color="#E3B505", width=3.0, layer=FILL)
    cuvette(see, 1.6, 2.4, w=2.1, h=4.9, fill=YELLOW)
    cuvette(see, 6.0, 2.4, w=2.1, h=4.9, fill=RED)
    see.text((2.65, 1.75), STRUT + "before", size=FINE)
    see.text((7.05, 1.75), STRUT + "after", size=FINE)
    see.text((5, 0.7), STRUT + "yellow turns red", size=FINE)
    # the enzyme: a large body with a pocket, and the ring of the dye as a square
    body = [(1.0, 4.4), (1.4, 6.6), (3.3, 7.7), (5.6, 7.2), (6.3, 5.9), (4.9, 5.6), (4.7, 4.3), (5.9, 3.8), (5.7, 2.5), (3.6, 1.8), (1.7, 2.6)]
    do.path(round_trip(body), closed=True, color=RAW, width=1.2, fill=tint(RAW, 0.8))
    do.text((2.9, 5.6), STRUT + "enzyme", size=FINE)

    def ring(x, y, shut, color):
        r = 0.42
        pts = [(x - r, y - r), (x - r, y + r), (x + r, y + r), (x + r, y - r)]
        do.path(pts, closed=shut, color=color, width=2.2)
        do.path([(x + r, y + r), (x + r + 0.55, y + r + 0.35)], color=color, width=2.2)
    ring(5.35, 4.95, True, "#A87B00")
    ring(8.3, 3.1, False, RED)
    do.arrow((6.6, 4.5), (7.6, 3.75), color="ink", width=1.2)
    do.text((7.9, 5.9), STRUT + "closed", size=FINE)
    do.text((8.1, 2.0), STRUT + "open", size=FINE)
    do.text((5, 0.7), STRUT + "a ring is opened", size=FINE)
    folder(symbols, 0.3, 2.9, w=9.4, h=5.0, color=RAW, fill=tint(RAW, 0.9))
    sheet(symbols, 1.0, 4.1, w=2.1, h=2.7, kind="raw")
    sheet(symbols, 6.9, 4.1, w=2.1, h=2.7, kind="made")
    arrow(symbols, (3.4, 5.3), (6.6, 5.3), color=CHOSEN, width=1.6)
    symbols.text((5.0, 5.95), STRUT + "program", size=FINE, color=CHOSEN)
    symbols.text((5, 3.48), STRUT + "405 readings, one table", size=FINE)
    symbols.label((5, 1.9), r"K_\mathrm{M} = 30.2", pos="center")
    symbols.text((5, 0.7), STRUT + "µmol/L", size=FINE)
