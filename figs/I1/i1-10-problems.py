"""I1, Chapter 10, the problems: an ion with four sulfur atoms, three gases, the length of the chains, and a chart to judge."""

from _i1_10 import MARK, RED, SULFUR, YELLOW, Axes, lengths_of_chains, page, ten, viscosity
from chb.figlib import FULL, figure, molecules, tint

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-10-problem-tetrathionate", size=(0.85 * FULL, 1.8), kind="structure",
        alt="The tetrathionate ion. Four sulfur atoms in a row, joined by single bonds. The two at the ends carry three oxygen atoms each and one of the two charges, the two in "
            "the middle carry none.")
def tetrathionate(c):
    page(c, 0.85 * FULL, 1.8)
    mol = molecules.structure("structures/tetrathionate.yaml")
    first = mol.xy[0]
    k = 1.15
    molecules.lewis(c, mol, at=(5.72 + k * first[0], 2.28 + k * first[1]), bond=k)


@figure("i1-10-problem-unknown-gas", size=(0.85 * FULL, 2.4), kind="particles",
        alt="Three flasks with invented readings at 101.3 kilopascals. A, vapour of sulfur at 450 degrees Celsius, 4.00 grams in a litre. B, vapour of sulfur at 900 degrees, 0.666. C, "
            "a gas of sulfur and oxygen at 25 degrees, 2.62, half of its mass sulfur.")
def gases(c):
    page(c, 0.85 * FULL, 2.4)
    # the readings belong to a mean molecule of 7.4 atoms, to S2 and to SO2
    for t, rho, m in ((723.15, 4.00, 237), (1173.15, 0.666, 64.12), (298.15, 2.62, 64.06)):
        assert abs(rho * 8.314 * t / 101.3 - m) < 0.6, rho * 8.314 * t / 101.3
    rows = (("A", "sulfur vapour", r"450\,^\circ\mathrm{C}", r"4.00\ \mathrm{g/L}", tint(RED, 0.45)),
            ("B", "sulfur vapour", r"900\,^\circ\mathrm{C}", r"0.666\ \mathrm{g/L}", tint(YELLOW, 0.65)),
            ("C", "sulfur and oxygen", r"25\,^\circ\mathrm{C}", r"2.62\ \mathrm{g/L}", "white"))
    for i, (name, what, t, rho, colour) in enumerate(rows):
        x = 1.95 + 3.77 * i
        c.circle((x, 4.05), 0.95, fill=colour, color="#5B6B7A", width=1.6)
        c.polygon([(x - 0.22, 4.95), (x + 0.22, 4.95), (x + 0.22, 5.55), (x - 0.22, 5.55)], fill=colour, color="#5B6B7A", width=1.4)
        c.polygon([(x - 0.27, 5.45), (x + 0.27, 5.45), (x + 0.22, 5.8), (x - 0.22, 5.8)], fill="#43474D", color=None)
        c.text((x, 4.05), name, pos="center", gap=0, size="Large", color="white" if name == "A" else "ink")
        c.text((x, 2.65), what, pos="center", gap=0, size="small")
        c.label((x, 2.1), t, pos="center", gap=0, size="small")
        c.label((x, 1.5), rho, pos="center", gap=0, size="normalsize", color=MARK)
    c.text((5.72, 0.8), "C: half of the mass is sulfur", pos="center", gap=0, size="small")
    c.text((5.72, 0.3), "all at 101.3 kPa, invented readings", pos="center", gap=0, size="small", color="muted")


@figure("i1-10-problem-chain-length", size=(0.95 * FULL, 3.3), kind="graph",
        alt="A graph with a scale in powers of ten: the mean number of rings in a chain of liquid sulfur over the temperature. It climbs steeply near 432 kelvin to a top of about a "
            "hundred thousand near 450 and falls slowly after it, to a few thousand near 580.")
def chain_length(c):
    page(c, 0.95 * FULL, 3.3)
    rows = [r for r in lengths_of_chains() if 390 <= r[0] <= 610]
    low, high = min(r[1] for r in rows), max(r[1] for r in rows)
    assert low >= 1 and high < 1e6
    a = Axes(c, (1.9, 1.1, 12.3, 7.6), (min(395, rows[0][0]), max(585, rows[-1][0])), (1, 1e6), [(t, str(t)) for t in range(400, int(rows[-1][0]) + 1, 20)],
             [(10 ** k, ten(k)) for k in range(7)], xlog=False, ylog=True)
    for k in range(6):                                 # thin lines at 2 and 5, so that a point can be read
        for m in (2, 5):
            y = a(400, m * 10 ** k)[1]
            c.segment((1.9, y), (12.3, y), color="light", width=0.25)
    c.path([a(*r) for r in rows], color=MARK, width=2.0)
    for r in rows:
        c.circle(a(*r), 0.09, fill=SULFUR, width=0.6)
    c.text((1.9, 7.95), "rings in a mean chain", pos="right", gap=0, size="small")
    c.label((12.3, 0.25), r"T\ \text{in K}", pos="left", gap=0, size="small")


@figure("i1-10-problem-judge-axis", size=(0.9 * FULL, 3.3), kind="graph",
        alt="An invented chart with the title Sulfur becomes solid again at 188 degrees. The upright scale runs in even steps from 0 to 100 pascal seconds. Eight temperatures from 116 "
            "to 316 stand at equal distances. The first three points lie on the lower line, then the line climbs to 93 at 188 and falls to 2 at 316.")
def judge(c):
    page(c, 0.9 * FULL, 3.3)
    marks = (116, 132, 149, 163, 171, 188, 227, 316)
    table = {round(t): eta for t, eta in viscosity()}
    c.text((6.05, 7.95), "Sulfur becomes solid again at 188 °C", pos="center", gap=0, size="normalsize")
    a = Axes(c, (1.6, 1.1, 11.6, 6.9), (-0.4, 7.4), (0, 100), [(i, str(t)) for i, t in enumerate(marks)], [(v, str(v)) for v in range(0, 101, 20)])
    pts = [a(i, table[t]) for i, t in enumerate(marks)]
    c.path(pts, color=RED, width=2.4)
    for p in pts:
        c.circle(p, 0.12, fill=RED, width=0.6)
    c.label((1.6, 7.25), r"\text{viscosity in Pa s}", pos="right", gap=0, size="small")
    c.label((11.6, 0.25), r"\text{temperature in }{}^\circ\mathrm{C}", pos="left", gap=0, size="small")
