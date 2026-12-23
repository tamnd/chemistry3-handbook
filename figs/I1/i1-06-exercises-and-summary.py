"""I1, Chapter 6, exercises and summary: three powders, a label, one cell of a mineral, three lines for a kiln, and the six white things with their reasons."""

import itertools

from _i1_06 import CATION, FULL, HEAT, MARK, PUSH, STONE, STRUT, WATER, card, frame, math, np, page, tint, words

from chb.figlib import figure

LABEL = ((r"calcium, $\mathrm{Ca^{2+}}$", "300"), (r"magnesium, $\mathrm{Mg^{2+}}$", "60"), (r"sodium, $\mathrm{Na^+}$", "46"),
         (r"hydrogencarbonate, $\mathrm{HCO_3^-}$", "970"), (r"sulfate, $\mathrm{SO_4^{2-}}$", "240"), (r"chloride, $\mathrm{Cl^-}$", "35.5"))


@figure("i1-06-problem-three-powders", size=(FULL, 2.6), kind="drawing",
        alt="A table with four tests for the powders A, B and C. 1 g in 1 L of water: A dissolves, B dissolves, C stays. 1 g in 10 mL of water: A stays, B dissolves, C stays. A drop of "
            "vinegar: only C fizzes. Heated to 150 °C: A loses 16 percent, B nothing, C nothing.")
def powders(c):
    page(c, FULL, 2.6)
    xs = (5.6, 8.65, 11.7)
    for x, n in zip(xs, "ABC", strict=True):
        c.path([(x - 0.95, 5.55), (x - 0.7, 5.25), (x + 0.7, 5.25), (x + 0.95, 5.55)], width=1.2)
        c.path([(x - 0.75, 5.55), (x - 0.3, 5.95), (x + 0.05, 6.05), (x + 0.4, 5.9), (x + 0.75, 5.55)], closed=True, fill="#FFFFFF", width=0.9)
        c.text((x + 1.05, 5.9), STRUT + n, pos="right", gap=0)
    rows = (("1 g in 1 L of water", ("dissolves", "dissolves", "stays")), ("1 g in 10 mL of water", ("stays", "dissolves", "stays")),
            ("a drop of vinegar", ("nothing", "nothing", "fizzes")), ("heated to 150 °C", ("loses 16 %", "loses nothing", "loses nothing")))
    for i, (name, cells) in enumerate(rows):
        y = 4.35 - 1.05 * i
        c.segment((0.15, y + 0.52), (13.4, y + 0.52), color="light", width=0.9)
        c.text((0.25, y), STRUT + name, pos="right", gap=0)
        for x, w in zip(xs, cells, strict=True):
            fill = {"dissolves": WATER, "stays": STONE, "fizzes": "#F6D3B0", "loses 16 %": "#F6D3B0"}.get(w, "white")
            card(c, x - 1.35, y - 0.35, x + 1.35, y + 0.35, fill=fill)
            c.text((x, y), STRUT + w.replace("%", r"\%"), size="footnotesize")


@figure("i1-06-problem-water-label", size=(0.75 * FULL, 2.35), kind="drawing",
        alt="A label of a mineral water, invented: calcium 300, magnesium 60, sodium 46, hydrogencarbonate 970, sulfate 240 and chloride 35.5 mg in one litre.")
def label(c):
    w, h = 0.75 * FULL * 2.54, 2.35 * 2.54
    page(c, 0.75 * FULL, 2.35)
    card(c, 0.1, 0.1, w - 0.1, h - 0.1, fill="#F1F8FD", color="#4F86C6", width=1.6, r=0.25)
    c.text((w / 2, h - 0.5), STRUT + "Stony Spring")
    c.text((w / 2, h - 0.98), STRUT + "invented, mg in one litre", size="footnotesize", color="muted")
    for i, (name, v) in enumerate(LABEL):
        y = h - 1.6 - 0.66 * i
        c.segment((0.5, y + 0.33), (w - 0.5, y + 0.33), color=tint("#4F86C6", 0.6), width=0.7)
        c.text((0.6, y), STRUT + name, pos="right", gap=0)
        c.label((w - 0.7, y), v, pos="left", gap=0)


@figure("i1-06-problem-structure-to-formula", size=(0.7 * FULL, 2.9), kind="crystal",
        alt="A cube with an edge of 546 pm. Large balls stand at its eight corners and in the middle of its six faces. Eight small balls with a ring stand inside, each in the middle of one "
            "of the eight small cubes.")
def unit(c):
    page(c, 0.7 * FULL, 2.9)
    turn, tilt, k = math.radians(24), math.radians(14), 4.7
    def at(p):
        x, y, z = (v - 0.5 for v in p)
        u, z = x * math.cos(turn) + z * math.sin(turn), -x * math.sin(turn) + z * math.cos(turn)
        return (4.45 + k * u, 3.75 + k * (y * math.cos(tilt) - z * math.sin(tilt))), y * math.sin(tilt) + z * math.cos(tilt)
    corners = list(itertools.product((0, 1), repeat=3))
    faces = [tuple(e if i == a else 0.5 for i in range(3)) for a in range(3) for e in (0, 1)]
    inner = list(itertools.product((0.25, 0.75), repeat=3))
    assert (len(corners) / 8 + len(faces) / 2, len(inner)) == (4, 8)
    parts = [(at(p)[1], 1, at(p)[0], 0.38) for p in corners + faces] + [(at(p)[1], 2, at(p)[0], 0.25) for p in inner]
    for p, q in itertools.combinations(corners, 2):
        if sum(a != b for a, b in zip(p, q, strict=True)) == 1:
            cut = 0.38 / math.dist(at(p)[0], at(q)[0])                               # the edge ends at the rim of the balls
            for i in range(6):
                s, t = (np.array(p) + np.subtract(q, p) * (cut + (1 - 2 * cut) * v / 6) for v in (i, i + 1))
                parts.append(((at(s)[1] + at(t)[1]) / 2 - 1e-3, 0, at(s)[0], at(t)[0]))
    for z, what, p, r in sorted(parts, key=lambda t: t[:2]):
        if what == 0:
            c.segment(p, r, color="muted", width=1.3)
        elif what == 1:
            c.circle(p, r, n=60, fill=tint(CATION["Ca"], 0.15 if z > 0 else 0.5), width=1.0)
        else:
            c.circle(p, r, n=60, fill="white", width=1.0)
            c.circle(p, 0.6 * r, n=40, color=MARK, width=1.4)
    a, b = at((0, 0, 1))[0], at((1, 0, 1))[0]
    n = np.array([b[1] - a[1], a[0] - b[0]]) / math.dist(a, b)
    a2, b2 = np.array(a) + 0.75 * n, np.array(b) + 0.75 * n
    c.arrow(a2, b2, both=True, width=0.9)
    c.label((a2 + b2) / 2, r"\text{546 pm}", pos="below", gap=5, size="footnotesize")


@figure("i1-06-problem-kiln", size=(FULL, 3.0), kind="graph",
        alt="The pressure of carbon dioxide in powers of ten over the temperature from 850 to 1650 K. Three unnamed lines rise side by side. They reach 0.1 bar at 992, 1234 and 1408 K, and 1 bar "
            "at 1110, 1372 and 1565 K.")
def kiln(c):
    page(c, FULL, 3.0)
    log = lambda m, t: (HEAT[m][1] - 1000 * HEAT[m][0] / t) / 8.314 / math.log(10)
    ts = (900, 1000, 1100, 1200, 1300, 1400, 1500, 1600)
    X, Y = frame(c, 1.5, 1.35, 13.0, 6.95, (850, 1650), (-2.4, 0.7), ts, (-2, -1, 0), xname="temperature (K)", yname=r"pressure of $\mathrm{CO_2}$ (bar)", yl=["0.01", "0.1", "1"])
    for d in (-2, -1):
        for v in range(2, 10):
            c.segment((1.5, Y(d + math.log10(v))), (1.42, Y(d + math.log10(v))), width=0.6)
    c.segment((X(850), Y(-1)), (X(1650), Y(-1)), color="muted", width=1.0, dash="dashed")
    for m, zero in (("Ca", 992), ("Sr", 1234), ("Ba", 1408)):
        assert abs(log(m, zero) + 1) < 0.01
        pts = [(t, log(m, t)) for t in np.linspace(850, 1650, 200)]
        c.path([(X(t), Y(v)) for t, v in pts if -2.4 <= v <= 0.6], width=2.3, color="accent")


THINGS = (("kettle crust", r"CaCO_3", ("two charges on both sides:", "the crystal wins")), ("chalk", r"CaCO_3", ("the same salt, and an acid", "makes it fizz")),
          ("plaster", r"CaSO_4\cdot 2\,H_2O", ("large anion: 2 g dissolve", "in a litre")), ("eggshell", r"CaCO_3", ("the same salt, with protein", "that stops cracks")),
          ("bone", r"Ca_{10}(PO_4)_6(OH)_2", ("phosphate, three charges:", "it lasts at pH 7")), ("limestone cliff", r"CaCO_3", ("gives way at 900 °C,", "and in acid")))


@figure("i1-06-summary-earths", size=(FULL, 2.7), kind="drawing",
        alt="Six cards. Kettle crust, chalk, eggshell and limestone cliff: calcium carbonate. Plaster: calcium sulfate with two waters. Bone: apatite. Each card has the reason why it stays.")
def summary(c):
    page(c, FULL, 2.7)
    for i, (name, f, why) in enumerate(THINGS):
        x, y = 0.1 + 4.5 * (i % 3), 3.5 - 3.3 * (i // 3)
        colour = CATION["Ca"] if "CO_3" in f else (PUSH if "SO_4" in f else MARK)
        card(c, x, y, x + 4.35, y + 3.1, fill="white", color=colour, width=1.2)
        c.polygon([(x + 0.02, y + 2.45), (x + 4.33, y + 2.45), (x + 4.33, y + 2.97), (x + 4.22, y + 3.08), (x + 0.13, y + 3.08), (x + 0.02, y + 2.97)], fill=tint(colour, 0.8), color=None)
        c.text((x + 0.2, y + 2.76), STRUT + name, pos="right", gap=0)
        c.label((x + 0.2, y + 1.85), rf"\mathrm{{{f}}}", pos="right", gap=0)
        words(c, x + 0.2, y + 1.0, why)
