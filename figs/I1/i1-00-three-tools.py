"""I1, What this book is for, fig:i1-three-tools. The map, the ladder and the line of potentials, each with its question."""

from _i1_00 import DOWN, MARK, STRUT, UP
from _i1_02 import HEAT, ION
from _i1_03 import GOLD, height
from chb.figlib import FULL, figure, tint

METAL, HALF, OTHER = "#A9C3D9", "#F0CF7A", "#F6E3D3"      # the colours of the table of Chapter 1
ROWS = ("H . . . . . . He", "Li Be B C N O F Ne", "Na Mg Al Si P S Cl Ar", "K Ca Ga Ge As Se Br Kr", "Rb Sr In Sn Sb Te I Xe", "Cs Ba Tl Pb Bi Po At Rn")
METALS = set("Li Be Na Mg Al K Ca Ga Rb Sr In Sn Cs Ba Tl Pb Bi Po".split())
HALVES = set("B Si Ge As Sb Te".split())
SIDE, TALL = 4.3, 5.7                                    # one panel in centimetres


def words(c, one, two):
    c.view(0, SIDE, 0, TALL)
    c.text((SIDE / 2, 0.68), STRUT + one, gap=0, size="small", color=MARK)
    c.text((SIDE / 2, 0.24), STRUT + two, gap=0, size="small", color=MARK)


@figure("i1-00-three-tools", size=(FULL, 2.45), panels=3, kind="drawing",
        alt="Three tools side by side. The map: the main groups of the table with metals, half-metals and non-metals in three colours; what does this place say? The ladder: three steps up, one down and a long one down that ends below the line of the elements; "
            "is there such a salt? The redox chart: oxygen in acid, with water low, hydrogen peroxide on a hill and oxygen at zero, and two arrows from the hill to its neighbours; what falls apart into what?")
def tools(table, ladder, chart):
    words(table, "What does", "this place say?")
    s, x0, y0 = 0.5, 0.15, 4.95
    for i, row in enumerate(ROWS):
        for j, name in enumerate(row.split()):
            if name == ".":
                continue
            x, y = x0 + s * j, y0 - 0.58 * i
            table.polygon([(x, y - 0.58), (x + s, y - 0.58), (x + s, y), (x, y)], fill=METAL if name in METALS else HALF if name in HALVES else OTHER, color="white", width=0.8)
            table.text((x + s / 2, y - 0.29), STRUT + name, gap=0, size="scriptsize")
    x, y = x0 + 3 * s, y0 - 0.58 * 3
    table.polygon([(x, y - 0.58), (x + s, y - 0.58), (x + s, y), (x, y)], fill=None, color="ink", width=1.8)
    words(ladder, "Is there", "such a salt?")
    k, zero, w, at, x = 0.0034, 3.0, 0.6, 0.0, 0.85
    ladder.segment((0.2, zero), (x, zero), width=1.5)
    ladder.segment((x, zero), (4.15, zero), width=0.7, color="muted", dash="dashed")
    for e in (HEAT["Na(g)"], HEAT["Cl(g)"], ION["Na+"] - HEAT["Na(g)"], ION["Cl-"] - HEAT["Cl(g)"]):
        ladder.arrow((x, zero + k * at), (x, zero + k * (at + e)), color=UP if e > 0 else DOWN, width=2.0)
        at += e
        ladder.segment((x, zero + k * at), (x + w, zero + k * at), width=1.3)
        x += w
    low = zero + k * HEAT["NaCl(cr)"]
    ladder.arrow((x + 0.2, zero + k * at), (x + 0.2, low), color=DOWN, width=2.8)
    ladder.segment((x, zero + k * at), (x + 0.4, zero + k * at), width=1.3)
    ladder.segment((x - 0.5, low), (x + 0.7, low), width=2.0)
    ladder.text((0.2, zero), STRUT + "elements", pos="below right", gap=2, size="small")
    ladder.text((x - 0.6, low), STRUT + "salt", pos="left", gap=0, size="small")
    words(chart, "What falls apart", "into what?")
    at = {z: (3.6 + 1.45 * z, 4.75 + 1.3 * height("O", "acid", z)) for z in (0, -1, -2)}
    chart.path([at[-2], at[-1], at[0]], color="#1D4ED8", width=1.8)
    chart.segment(at[-2], at[0], color="muted", width=0.8, dash="dashed")
    hill = at[-1]
    chart.circle(hill, 0.3, fill=tint(GOLD, 0.35), color=None)
    for z, name, pos in ((-2, r"\mathrm{H_2O}", "right"), (-1, r"\mathrm{H_2O_2}", "above left"), (0, r"\mathrm{O_2}", "above")):
        chart.point(at[z], r=3.0, color="#B3471B" if z == -1 else MARK)
        chart.label(at[z], name, pos=pos, gap=6, size="small")
    for (px, py), (qx, qy), (ex, ey) in ((hill, at[-2], (0.32, -0.12)), (hill, at[0], (0.05, -0.55))):      # the roads down and up from the hill
        start, end = (px + 0.16, py - 0.3) if qy < py else (px + 0.33, py - 0.02), (qx + 0.12, qy + 0.3) if qy < py else (qx - 0.05, qy - 0.2)
        mid = ((start[0] + end[0]) / 2 + ex, (start[1] + end[1]) / 2 + ey)
        pts = [tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * m + u * u * b for a, m, b in zip(start, mid, end, strict=True)) for u in (k / 24 for k in range(25))]
        chart.path(pts[:-2], color=DOWN, width=1.5)
        chart.arrow(pts[-3], end, color=DOWN, width=1.5)
    table.caption, ladder.caption, chart.caption = "the map", "the ladder", "the redox chart"
