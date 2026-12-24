"""F5, Chapter 12: the lines of a crystal file, the density as a test, and the cell of ice. The numbers of the cell are those of entry 1538173 of
the Crystallography Open Database, after Goto, Hondoh and Mae (1990)."""

import math

from _f5_12 import CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, VOLUME, WATER, Frame, card, density, dot, lines, page, row, tint

from chb.figlib import BACK, FILL, FULL, figure

EDGE, TALL = 4.506, 7.346                                  # Å
OXYGENS = ((1 / 3, 2 / 3, 0.0618), (2 / 3, 1 / 3, 0.5618), (2 / 3, 1 / 3, 0.9382), (1 / 3, 2 / 3, 0.4382))
SALT, QUARTZ = 58.44, 60.084                               # g/mol
TURN, TILT = 20, 16                                        # degrees, the start of the moving figure cell-of-ice
RED = "#C30503"


def place(p):
    """A point of the cell in Å, with x to the right, the long edge up and z to the reader."""
    a, b, h = p
    x, y = EDGE * (a - b / 2), EDGE * b * math.sqrt(3) / 2
    return x, TALL * h, -y


def seen(p):
    """The same turn and tilt as chbSpace.view: (right, up, toward the reader)."""
    a, b = math.radians(TURN), math.radians(TILT)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


assert abs(EDGE ** 2 * math.sqrt(3) / 2 * TALL - VOLUME) < 0.01


@figure("f5-12-lines-of-a-crystal-file", size=(FULL, 2.1), kind="drawing",
        alt="Six lines from a crystal file, with a name and a value: the year of the journal 1990, the angle gamma 120, the formula units Z 4, the length a 4.506, the length c 7.346, the volume 129.171. At the right stands what each value means: year, degrees, molecules, ångström, ångström, cubic "
            "ångström.")
def file(c):
    page(c, FULL, 2.1)
    rows = (("_journal_year", "1990", "when it was published", GOOD), ("_cell_angle_gamma", "120", "an angle of the box, in degrees", "ink"),
            ("_cell_formula_units_Z", "4", "molecules in the box", CHOSEN), ("_cell_length_a", "4.506", "an edge, in ångström", "ink"),
            ("_cell_length_c", "7.346", "the long edge, in ångström", "ink"), ("_cell_volume", "129.171", "the volume, in cubic ångström", CHOSEN))
    c.polygon([(0.1, 0.1), (7.1, 0.1), (7.1, 5.2), (0.1, 5.2)], fill=PAPER, color="muted", width=0.8, layer=FILL)
    for k, (name, value, what, colour) in enumerate(rows):
        y = 4.75 - 0.82 * k
        row(c, 0.35, y, name, color=RAW, pitch=0.2)
        row(c, 5.2, y, value, color=colour, pitch=0.2)
        c.path([(5.2 + 0.2 * len(value) + 0.1, y), (7.35, y)], color="muted", width=0.8, dash="dotted")
        c.text((7.5, y), STRUT + what, pos="right", gap=0, color=colour)


@figure("f5-12-density-as-a-test", size=(FULL, 2.7), kind="graph",
        alt="The density from the cell of ice, for 2, 4 and 8 molecules in it: 0.463, 0.926 and 1.853 gram per cubic centimetre. A thin band at 0.92 is the density of ice from another source. Only the point for 4 lies on the band. A line at 1.0 is water: above it a crystal sinks.")
def test(c):
    page(c, FULL, 2.7)
    f = Frame(c, 1.2, 1.25, 7.6, 5.0, (0, 10), (0, 2))
    f.bottom((2, 4, 8), name="molecules in the cell, $Z$")
    f.left((0, 0.5, 1, 1.5, 2), ("0", "0.5", "1.0", "1.5", "2.0"), name="density in g/cm³")
    x0, y0 = f.at(0, 0.905)
    x1, y1 = f.at(10, 0.935)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GOOD, 0.55), color=None, layer=BACK)
    c.path([f.at(0, 1.0), f.at(10, 1.0)], color="ink", width=1.0, dash="dashed")
    c.text((x1 + 0.2, y1 - 0.25), STRUT + "ice, from another source", pos="right", gap=0, color=GOOD)
    c.text((x1 + 0.2, f.at(10, 1.0)[1] + 0.3), STRUT + "water: ice above it sinks", pos="right", gap=0)
    for z, word in ((2, "0.463"), (4, "0.926"), (8, "1.853")):
        rho = density(z, WATER, VOLUME)
        assert f"{rho:.3f}" == word
        p = f.at(z, rho)
        colour = GOOD if z == 4 else LOST
        c.path([(p[0], f.y), p], color=colour, width=1.0, dash="dotted")
        dot(c, p, 0.12, color=colour)
        c.text((p[0] + 0.2, p[1] - 0.4 if z == 4 else p[1]), STRUT + word, pos="right", gap=0, color=colour)


@figure("f5-12-cell-of-ice", size=(4.2, 2.75), kind="crystal",
        alt="The unit cell of ice as a tall box on a base with an angle of 120 degrees, seen from the side and a little from above. Four red balls for the oxygen atoms are inside: one near the bottom, two near the middle, and one near the top. The edges are 4.506, 4.506 and 7.346 ångström.")
def cell(c):
    page(c, 4.2, 2.75)
    s, middle = 0.62, seen(place((0.5, 0.5, 0.5)))

    def at(p):
        q = seen(place(p))
        return 3.1 + s * (q[0] - middle[0]), 3.5 + s * (q[1] - middle[1])

    corners = [(a, b, h) for a in (0, 1) for b in (0, 1) for h in (0, 1)]
    hidden = min(corners, key=lambda p: seen(place(p))[2])
    for p in corners:
        for q in corners:
            if p < q and sum(abs(u - v) for u, v in zip(p, q, strict=True)) == 1:
                behind = hidden in (p, q)
                c.path([at(p), at(q)], color="muted" if behind else "ink", width=0.9 if behind else 1.3, dash="dashed" if behind else "solid", layer=FILL)
    for p in sorted(OXYGENS, key=lambda p: seen(place(p))[2]):
        foot = (p[0], p[1], 0)
        c.path([at(foot), at(p)], color="muted", width=0.7, dash="dotted", layer=FILL)
        c.circle(at(p), 0.27, color="ink", width=0.9, fill=RED)
        c.text(at(p), STRUT + "O", size=FINE, color="white")
    lines(c, 6.2, 5.7, ["$a = b = 4.506$ Å", "$c = 7.346$ Å", r"angle of the base $120^\circ$"], step=0.62)
    lines(c, 6.2, 3.3, ["with 4 molecules", "of water in the box", "the density is"], step=0.6)
    c.text((6.2, 1.5), STRUT + f"{density(4, WATER, VOLUME):.3f} g/cm³", pos="right", gap=0, color=GOOD)


@figure("f5-12-check-cell", size=(FULL, 2.15), kind="drawing",
        alt="Check question. Three records of crystals. Ice: volume 129.171 cubic ångström, Z 4, molar mass 18.015, measured on a balance 0.92 gram per cubic centimetre. Table salt: volume 179.406, Z 4, molar mass 58.44, measured 2.17. Quartz: volume 113.0, Z 6, molar mass 60.084, measured 2.65.")
def check(c):
    page(c, FULL, 2.15)
    cards = (("ice", 129.171, "129.171", 4, WATER, "18.015", 0.92), ("table salt", 179.406, "179.406", 4, SALT, "58.44", 2.17), ("quartz", 113.0, "113.0", 6, QUARTZ, "60.084", 2.65))
    got = []
    for k, (name, volume, words, z, m, mass, balance) in enumerate(cards):
        x0 = 0.05 + 4.53 * k
        card(c, x0, 0.1, x0 + 4.3, 5.3, fill="#FBFCFD")
        c.text((x0 + 0.3, 4.8), STRUT + name, pos="right", gap=0, color=CHOSEN)
        for i, (what, value) in enumerate((("$V$", words + " Å³"), ("$Z$", str(z)), ("$M$", mass + " g/mol"))):
            c.text((x0 + 0.3, 4.05 - 0.65 * i), STRUT + what, pos="right", gap=0, color=RAW)
            c.text((x0 + 4.0, 4.05 - 0.65 * i), STRUT + value, pos="left", gap=0)
        c.segment((x0 + 0.3, 2.2), (x0 + 4.0, 2.2), color="light", width=1.0)
        c.text((x0 + 0.3, 1.7), STRUT + "on the balance", pos="right", gap=0, color=RAW)
        c.text((x0 + 4.0, 0.95), STRUT + f"{balance} g/cm³", pos="left", gap=0, color=GOOD)
        got.append(density(z, m, volume) / balance)
    assert abs(got[0] - 1) < 0.01 and abs(got[1] - 1) < 0.01 and abs(got[2] - 2) < 0.01


@figure("f5-12-problem-density", size=(4.2, 2.2), kind="drawing",
        alt="A record of table salt for a problem. A cube with the edge 5.640 ångström. The record says: volume 197.406 cubic ångström, Z 4, molar mass 58.44 gram per mole. A balance beside it says 2.17 gram per cubic centimetre.")
def salt(c):
    page(c, 4.2, 2.2)
    a, d = 2.3, 0.75
    x, y = 0.4, 1.3
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill="#F1F5F9", color="ink", width=1.3)
    c.polygon([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], fill="white", color="ink", width=1.3)
    c.polygon([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], fill="#E2E8F0", color="ink", width=1.3)
    c.text((x + a / 2, 0.8), STRUT + "5.640 Å")
    card(c, 4.2, 0.2, 10.5, 5.4, fill=PAPER)
    c.text((4.5, 4.9), STRUT + "the record of table salt", pos="right", gap=0, color=CHOSEN)
    for i, (what, value) in enumerate((("$V$", "197.406 Å³"), ("$Z$", "4"), ("$M$", "58.44 g/mol"))):
        c.text((4.5, 4.05 - 0.7 * i), STRUT + what, pos="right", gap=0, color=RAW)
        c.text((10.2, 4.05 - 0.7 * i), STRUT + value, pos="left", gap=0)
    c.segment((4.5, 2.1), (10.2, 2.1), color="muted", width=0.8)
    c.text((4.5, 1.55), STRUT + "on the balance", pos="right", gap=0, color=RAW)
    c.text((10.2, 0.8), STRUT + "2.17 g/cm³", pos="left", gap=0, color=GOOD)


@figure("f5-12-answer-density", size=(4.2, 1.5), kind="graph",
        alt="A line for the density from 1.9 to 2.2 gram per cubic centimetre with three marks. With the volume of the record: 1.966. With the volume from the edge: 2.164. From the balance: 2.17. The last two lie close together.")
def answer(c):
    page(c, 4.2, 1.5)
    s = 9.0 / 0.3

    def at(v):
        return 0.8 + s * (v - 1.9)

    c.segment((0.6, 1.35), (10.1, 1.35), color="ink", width=1.2)
    for v in (1.9, 2.0, 2.1, 2.2):
        c.segment((at(v), 1.25), (at(v), 1.45), color="ink", width=1.0)
        c.text((at(v), 0.95), STRUT + f"{v:.1f}", size=FINE)
    c.text((5.3, 0.4), STRUT + "density in g/cm³", color=RAW)
    wrong, right = density(4, SALT, 197.406), density(4, SALT, 5.640 ** 3)
    assert (f"{wrong:.3f}", f"{right:.3f}") == ("1.966", "2.164")
    dot(c, (at(wrong), 1.35), 0.12, color=LOST)
    c.text((at(wrong), 1.85), STRUT + "1.966", color=LOST)
    c.text((at(wrong), 2.4), STRUT + "with 197.406", size=FINE, color=LOST)
    dot(c, (at(right), 1.35), 0.12, color=CHOSEN)
    c.text((at(right) - 0.15, 1.85), STRUT + "2.164", pos="left", gap=0, color=CHOSEN)
    c.text((at(right) - 0.15, 2.4), STRUT + "from the edge", pos="left", gap=0, size=FINE, color=CHOSEN)
    dot(c, (at(2.17), 1.35), 0.12, color=GOOD, ring=True)
    c.text((at(2.17) + 0.05, 1.85), STRUT + "2.17", pos="right", gap=0, color=GOOD)
    c.text((at(2.17) + 0.05, 2.4), STRUT + "balance", pos="right", gap=0, size=FINE, color=GOOD)
