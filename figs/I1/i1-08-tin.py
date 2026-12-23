"""I1, Chapter 8, Section 5: the two solids of tin, the balance between them, and three stories about tin in the cold."""

import math

import numpy as np
from chb.figlib import FULL, figure, photo, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

from _i1_08 import DOWN, MARK, NUMBER, STICK, box, model, near, page, rect

COLOURS = "real"   # dark mode of the site keeps them

TIN = el.colour("Sn")
WHITE, GREY = (583.1, 318.2), 648.9                             # pm, the cells of the two handbook sheets at 25 degrees


@figure("i1-08-tin-pest-photo", size=(0.9 * FULL, 2.85), kind="photograph",
        alt="A photograph of two clear boxes over a ruler in centimetres. On the left about sixty smooth beads of a light, shining "
            "metal, 3 to 4 millimetres wide. On the right as many dark grey beads of the same size with a rough skin and cracks.")
def tin_photo(c):
    photo.show(c, photo.read("photos/tin-white-and-gray"), 2.54 * 0.9 * FULL - 0.1, bar=False, credit=False)


# --------------------------------------------------------------------------------------------------------- two tins
def white(n, m):
    """The atoms of n x n x m cells of white tin with their full faces, in pm, the middle at 0. The long side is up."""
    a, h = WHITE
    base = [(0, 0, 0), (0, 0.5, 0.25), (0.5, 0.5, 0.5), (0.5, 0, 0.75)]
    p = [(i + x, j + y, k + z) for i in range(-1, n + 1) for j in range(-1, n + 1) for k in range(-1, m + 1) for x, y, z in base]
    p = [q for q in p if max(q[0], q[1]) <= n + 1e-9 and q[2] <= m + 1e-9 and min(q) >= -1e-9]
    return np.array([(a * (x - n / 2), h * (z - m / 2), a * (y - n / 2)) for x, y, z in p])


def grey(n):
    """The atoms of n x n x n cells of grey tin with their full faces, in pm, the middle at 0."""
    base = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
    base += [(x + 0.25, y + 0.25, z + 0.25) for x, y, z in base]
    p = [(i + x, j + y, k + z) for i in range(n + 1) for j in range(n + 1) for k in range(n + 1) for x, y, z in base]
    p = [q for q in p if max(q) <= n + 1e-9]
    return np.array([[GREY * (v - n / 2) for v in q] for q in p])


def _prove_tins():
    for atoms, near_ones in ((white(3, 5), {302: 4, 318: 2}), (grey(3), {281: 4})):
        i = int(np.argmin(np.linalg.norm(atoms, axis=1)))
        d = np.linalg.norm(atoms - atoms[i], axis=1)
        for value, count in near_ones.items():
            assert np.sum(np.abs(d - value) < 1) == count, (value, sorted(d)[:8])
        assert np.sum((d > 1) & (d < 330)) == sum(near_ones.values())
    # grams in a cubic centimetre: 7.29 and 5.77, so 26 percent more room
    rho = [z * 118.71 / 6.02214 / v * 1e7 for z, v in ((4, WHITE[0] ** 2 * WHITE[1]), (8, GREY ** 3))]
    assert [round(r, 2) for r in rho] == [7.29, 5.77] and round(rho[0] / rho[1], 2) == 1.26, rho


_prove_tins()


def around(atoms, limit):
    """The atoms not farther than `limit` from the atom that is nearest to the middle; this atom comes first, at 0."""
    i = int(np.argmin(np.linalg.norm(atoms, axis=1)))
    p = atoms - atoms[i]
    d = np.linalg.norm(p, axis=1)
    return p[np.argsort(d, kind="stable")][: int(np.sum(d <= limit))]


@figure("i1-08-two-tins", size=(FULL, 2.6), kind="crystal",
        alt="Two pieces of tin at one scale, each with one dark atom in the middle and all atoms not farther than 500 pm from it. "
            "Left, white tin, 23 atoms: thick coloured sticks go to four neighbours, and two thin ones go straight up and straight down. Right, grey "
            "tin, 17 atoms: four thick sticks go to the corners of a tetrahedron, and there is open space between the atoms.")
def two_tins(c):
    page(c, FULL, 2.6)
    k = 0.0050
    for x, atoms, thick, thin, words, count in ((3.3, around(white(4, 7), 500), 303, 319, "white tin", 23), (9.9, around(grey(4), 500), 282, None, "grey tin", 17)):
        assert len(atoms) == count
        at = (x, 3.65)
        close = near(atoms, thick)
        far = [p for p in near(atoms, thin) if p not in set(close)] if thin else []
        q = [(p, "Sn", 0.17) for p in atoms]
        sticks = [(i, j, STICK, 1.8) for i, j in close] + [(i, j, STICK, 0.8) for i, j in far]
        sticks = [(i, j, MARK if i == 0 else colour, 1.6 * w if i == 0 else w) for i, j, colour, w in sticks]
        model(c, at, k, q, sticks, turn=24, tilt=14, fade=0.5, colours={0: MARK})
        c.text((x, 0.25), words, pos="center", gap=0, size="footnotesize")
    c.segment((5.75, 0.25), (5.75 + 300 * k, 0.25), width=2.2)
    c.label((5.75 + 300 * k, 0.25), r"300\ \mathrm{pm}", pos="right", gap=4, size="footnotesize")


# ----------------------------------------------------------------------------------------------------- the balance
def push(t, share=1.0):
    """The Gibbs energy of the way from white to grey tin in J/mol at t degrees Celsius; the heat is `share` times the table."""
    return -1000 * share * NUMBER["tin, H"] + (t + 273.15) * NUMBER["tin, S"]


def zero(share=1.0):
    return 1000 * share * NUMBER["tin, H"] / NUMBER["tin, S"] - 273.15


assert [round(zero(s), 1) for s in (1, 1.05, 0.95)] == [9.3, 23.5, -4.8]
assert round(push(5)) == -32 and round(push(-30)) == -291


@figure("i1-08-tin-balance", size=(0.95 * FULL, 2.7), kind="graph",
        alt="A graph of the Gibbs energy of the way from white to grey tin over the temperature from minus 60 to 40 degrees Celsius. "
            "A straight line rises from about minus 510 J/mol and crosses zero at 9 degrees. Two pale lines beside it cross at minus 5 and at 24 degrees. "
            "On the left, below zero, grey tin is lower; on the right white tin.")
def tin_balance(c):
    page(c, 0.95 * FULL, 2.7)
    f = ph.Frame(c, (-60, 40), (-650, 350), box=(1.45, 0.85, 12.3, 6.2))
    rect(c, *f(-60, -650), *f(zero(), 350), fill="#E8EAEE", color=None)
    rect(c, *f(zero(), -650), *f(40, 350), fill="#FBF3E0", color=None)
    f.axes("", "", "", "", xticks=(-60, -40, -20, 0, 20, 40), yticks=(-600, -400, -200, 0, 200), over=0.15)
    c.label((1.2, 6.55), r"\Delta G\ (\mathrm{J/mol})", pos="right", gap=0, size="footnotesize")
    c.label((12.3, 0.12), r"\text{temperature}\ (\text{°C})", pos="left", gap=0, size="footnotesize")
    c.segment(f(-60, 0), f(40, 0), color="ink", width=0.7)
    for s in (1.05, 0.95):
        c.segment(f(-60, push(-60, s)), f(40, push(40, s)), color=tint(MARK, 0.5), width=1.2)
    c.segment(f(-60, push(-60)), f(40, push(40)), color=MARK, width=2.2)
    for s, words, colour, side in ((0.95, r"-5", tint(MARK, 0.2), "above left"), (1, "", "ink", ""), (1.05, r"24", tint(MARK, 0.2), "below right")):
        c.circle(f(zero(s), 0), 0.11 if s == 1 else 0.08, fill=MARK if s == 1 else tint(MARK, 0.5), width=0.6)
        if words:
            c.label(f(zero(s), 0), words, pos=side, gap=5, size="footnotesize", color=colour if s == 1 else MARK)
    c.label(f(zero(), 300), r"9\ \text{°C}", pos="left", gap=4, size="footnotesize")
    c.text(f(-50, 230), "grey tin is lower", pos="right", gap=0, size="footnotesize")
    c.text(f(39, -540), "white tin is lower", pos="left", gap=0, size="footnotesize")


@figure("i1-08-check-cold-store", size=(0.85 * FULL, 1.9), kind="graph",
        alt="The line of the balance between white and grey tin again, over the temperature, with zero at 9 degrees Celsius. Three boxes stand on "
            "the axis: A at 20 degrees, B at 5 degrees, C at minus 30 degrees.")
def cold_store(c):
    page(c, 0.85 * FULL, 1.9)
    f = ph.Frame(c, (-45, 30), (-400, 200), box=(1.3, 0.8, 11.0, 4.1))
    f.axes("", "", "", "", xticks=(-40, -30, -20, -10, 0, 10, 20, 30), yticks=(-400, -200, 0, 200), over=0.15)
    c.label((1.1, 4.5), r"\Delta G\ (\mathrm{J/mol})", pos="right", gap=0, size="footnotesize")
    c.label((11.0, 0.1), r"\text{temperature}\ (\text{°C})", pos="left", gap=0, size="footnotesize")
    c.segment(f(-45, 0), f(30, 0), color="ink", width=0.7)
    c.segment(f(-45, push(-45)), f(30, push(30)), color=MARK, width=2.0)
    for t, name, side in ((20, "A", "above left"), (5, "B", "below right"), (-30, "C", "above left")):
        c.circle(f(t, push(t)), 0.12, fill=DOWN, width=0.6)
        c.label(f(t, push(t)), rf"\mathrm{{{name}}}", pos=side, gap=5)


# ------------------------------------------------------------------------------------------------------ three stories
def button(c, x, y, r):
    c.circle((x, y), r, fill=TIN, width=1.0)
    c.circle((x, y), 0.78 * r, fill=None, width=0.6)
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        c.circle((x + 0.2 * r * a, y + 0.2 * r * b), 0.09 * r, fill="ink", width=0.3)


def grains(c, places, r=0.05):
    for i, (x, y) in enumerate(places):
        c.circle((x, y), r * (0.8 + 0.4 * ((i * 7) % 5) / 4), fill="#7C828C", width=0.3)


@figure("i1-08-organ-pipes-and-solder", size=(FULL, 2.4), kind="story",
        alt="Three fields. First, four metal buttons, one of them half fallen to grey powder: Russia, 1812. Second, a row of organ pipes with holes: cold churches. "
            "Third, a connector with rows of metal blades and grey powder on their coat: boxes in winter. Under the first two: told often, no analysis "
            "found. Under the third: a report with an analysis.")
def stories(c):
    page(c, FULL, 2.4)
    w = 4.3
    for i, (words, proof, colour) in enumerate((("buttons", "told often", "muted"), ("organ pipes", "told often", "muted"),
                                                ("connectors", "report with an analysis", MARK))):
        x = 0.05 + i * (w + 0.23)
        box(c, x, 1.25, x + w, 6.0, width=1.6 if i == 2 else 0.6, color=MARK if i == 2 else "muted")
        c.text((x + w / 2, 0.85), words, pos="center", gap=0, size="footnotesize")
        c.text((x + w / 2, 0.3), proof, pos="center", gap=0, size="footnotesize", color=colour)
    # the buttons
    for x, y in ((1.25, 4.8), (3.15, 4.75), (1.3, 2.75)):
        button(c, x, y, 0.72)
    rim = [(3.1 + 0.72 * math.cos(math.radians(t)), 2.8 + 0.72 * math.sin(math.radians(t))) for t in range(60, 245, 5)]
    crack = [(2.75, 2.35), (3.0, 2.5), (2.95, 2.8), (3.25, 2.95), (3.2, 3.2)]
    c.polygon(rim + crack, fill=TIN, width=1.0)
    grains(c, [(2.8 + 0.16 * (n % 8) + 0.05 * (n % 3), 2.02 + 0.13 * (n // 8)) for n in range(20)] + [(3.35, 2.6), (3.5, 2.85), (3.3, 2.45), (3.6, 2.5)])
    # the pipes
    x0 = 4.58 + 0.45
    for n, h in enumerate((2.3, 2.75, 3.2, 3.65, 3.2, 2.75, 2.3)):
        x = x0 + 0.5 * n
        c.polygon([(x + 0.03, 2.3), (x + 0.17, 1.55), (x + 0.23, 1.55), (x + 0.37, 2.3)], fill=TIN, width=0.7)
        rect(c, x, 2.3, x + 0.4, 2.3 + h - 0.6, fill=TIN, color="ink", width=0.8)
        c.polygon([(x + 0.08, 2.42), (x + 0.32, 2.42), (x + 0.26, 2.68), (x + 0.14, 2.68)], fill="ink", width=0.3)
    for n, y, r in ((1, 3.4, 0.09), (1, 3.75, 0.06), (3, 4.4, 0.1), (3, 3.9, 0.07), (4, 3.5, 0.08), (5, 3.1, 0.06)):
        c.circle((x0 + 0.5 * n + 0.2, y), r, fill="#4B5563", width=0.4)
    # the connector: a block with blades
    x0 = 9.11 + 0.55
    rect(c, x0, 1.7, x0 + 3.2, 3.0, fill="#4B5563", color="ink", width=1.0)
    spots = []
    for n in range(5):
        x = x0 + 0.25 + 0.58 * n
        c.polygon([(x, 3.0), (x + 0.36, 3.0), (x + 0.36, 5.1), (x + 0.26, 5.4), (x + 0.1, 5.4), (x, 5.1)], fill=TIN, width=0.9)
        if n in (1, 2, 4):
            spots += [(x + 0.06 + 0.08 * (m % 4), 3.35 + 0.35 * n % 1.1 + 0.11 * (m // 4)) for m in range(14)]
            spots += [(x + 0.03 + 0.1 * m, 3.06) for m in range(4)]
    grains(c, spots, 0.045)


