"""E3, Chapter 3: a double bond on nickel, a trans chain between straight chains, and the years of the trans fats."""

from _e3_03 import (BENT, FULL, GREY, HOT, INK, STRAIGHT, TRANS, WATER, card, carbon, figure, np, page, tint, words, zig)

METAL = "#9CA3AF"


def metal(c, x0, x1, y, r=0.2):
    n = int((x1 - x0) / (2 * r))
    for k in range(n):
        c.circle((x0 + r + 2 * r * k, y), r, color="white", fill=METAL)


def hydrogen(c, x, y, r=0.13):
    c.circle((x, y), r, color=INK, fill="white", width=0.9)


@figure("e3-03-hydrogen-on-nickel", size=(FULL, 3.4), kind="drawing",
        alt="Left, a bent chain with a double bond lies on a row of nickel atoms, and hydrogen atoms sit on the metal beside it. In the middle, one hydrogen atom has joined the chain, and the bond in the middle can turn. "
            "From here three arrows go to the right: a second hydrogen joins and the chain is straight with no double bond; or a hydrogen leaves and the chain has a trans double bond; or a hydrogen leaves and it has the cis double bond again.")
def nickel(c):
    page(c, FULL, 3.4)
    metal(c, 0.2, 4.0, 2.2)
    p = zig((0.75, 3.55), 5, axis=-30, b=0.62, first=1, cis=(3,))
    p = [q + np.array([0, 0.0]) for q in p]
    low = min(q[1] for q in p)
    p = [q + np.array([0.15, 2.85 - low]) for q in p]
    carbon(c, p, BENT, 2.2, double=(3,), side=1)
    hydrogen(c, 0.5, 2.55)
    hydrogen(c, 3.6, 2.55)
    words(c, 2.1, 5.2, "a cis chain lies down")
    words(c, 2.1, 1.35, "nickel with H atoms", color=GREY)
    c.arrow((4.15, 3.2), (4.85, 3.2), color=INK, width=1.3)
    metal(c, 5.0, 8.4, 2.2)
    q = zig((5.35, 3.05), 5, axis=0, b=0.62, first=1)
    carbon(c, q, GREY, 2.2)
    hydrogen(c, q[3][0], q[3][1] + 0.38)
    c.segment(tuple(q[3]), (q[3][0], q[3][1] + 0.25), color=INK, width=1.0)
    hydrogen(c, 8.1, 2.55)
    c.arc((q[2] + q[3]) / 2, 0.52, 200, 340, color=HOT, width=1.3)
    words(c, 6.7, 5.2, "one H is on")
    words(c, 6.7, 4.55, "now the bond can turn", color=HOT)
    for y, said, ink, kind in ((6.6, "a second H joins: no double bond", STRAIGHT, "full"), (3.95, "an H leaves: trans", TRANS, "trans"), (1.3, "an H leaves: cis again", BENT, "cis")):
        c.arrow((8.55, 3.2), (9.35, y - 0.05 if y < 5 else y - 0.35), color=ink, width=1.3)
        if kind == "cis":
            r = zig((9.7, y), 5, axis=-30, b=0.5, first=1, cis=(3,))
            low = min(v[1] for v in r)
            r = [v + np.array([0.0, y - 0.35 - low]) for v in r]
        else:
            r = zig((9.7, y - 0.12), 5, axis=0, b=0.5, first=1)
        carbon(c, r, ink, 2.2, double=() if kind == "full" else (3,), side=1)
        words(c, 13.4, y + 0.95 if kind != "cis" else y - 0.95, said, "left", ink)


@figure("e3-03-trans-fits-in", size=(FULL, 3.0), kind="structure",
        alt="Two groups of five upright chains. On the left the middle chain has a trans double bond. It is straight, and all chains lie side by side at the same distance. "
            "On the right the middle chain has a cis double bond. It bends away and pushes the chains on one side off, so that an empty place is left.")
def fits(c):
    page(c, FULL, 3.0)
    b, bonds = 0.36, 15
    for x, kind in ((0.9, "trans"), (7.4, "cis")):
        for k in range(5):
            mid = k == 2
            shift = 0.72 * k
            if kind == "cis" and k > 2:
                shift += 1.8
            start = (x + shift, 1.35)
            if not mid:
                carbon(c, zig(start, bonds, 90, b, 1), STRAIGHT, 1.9)
            elif kind == "trans":
                carbon(c, zig(start, bonds, 90, b, 1), TRANS, 2.1, double=(8,), side=1)
            else:
                carbon(c, zig(start, bonds, 90, b, 1, cis=(8,)), BENT, 2.1, double=(8,), side=1)
        words(c, x + (1.45 if kind == "trans" else 2.2), 0.6, "a trans chain finds its place" if kind == "trans" else "a cis chain pushes the row apart", color=TRANS if kind == "trans" else BENT)


@figure("e3-03-trans-fat-in-time", size=(FULL, 3.0), kind="story",
        alt="A line of years from 1900 to 2025 with seven marks. 1901, a liquid oil is made solid with hydrogen. 1911, a baking fat from this oil is sold. 1956, a first doubt. 1990, a test with people shows a worse cholesterol. "
            "2004, Denmark sets the first national limit. 2021, the last date in the United States.")
def years(c):
    page(c, FULL, 3.0)

    def at(y):
        return 0.6 + (y - 1898) / 127 * 12.2

    c.arrow((0.3, 3.7), (13.3, 3.7), color=INK, width=1.6)
    for y in range(1900, 2021, 20):
        c.segment((at(y), 3.6), (at(y), 3.8), color=INK, width=0.9)
    for year, up, ink, said, pos in ((1901, 1, INK, ("oil turns solid", "with hydrogen"), "right"), (1911, 0, INK, ("a baking fat", "from this oil"), "center"), (1956, 1, GREY, ("a first", "doubt"), "center"),
                                     (1990, 0, HOT, ("a test with people:", "worse cholesterol"), "center"), (2004, 1, HOT, ("Denmark sets", "a limit"), "center"), (2021, 0, HOT, ("last date", "in the USA"), "center")):
        x = at(year)
        y = 5.3 if up else 2.1
        c.segment((x, 3.7), (x, y - 0.25 if up else y + 0.3), color=ink, width=1.0)
        c.circle((x, 3.7), 0.12, color=None, fill=ink)
        x = x - 0.25 if pos == "right" else x
        rows = (y + 1.15, y + 0.6, y + 0.05) if up else (y, y - 0.55, y - 1.1)
        x = min(x, 12.35)
        words(c, x, rows[0], str(year), pos, ink)
        for v, line in zip(rows[1:], said):
            words(c, x, v, line, pos, ink if ink != GREY else GREY)
