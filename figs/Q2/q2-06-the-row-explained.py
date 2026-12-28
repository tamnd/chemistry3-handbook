"""Q2, Chapter 6, fig:ens-the-row. The misfit of ethane with three treatments of its twist: a spring, the mixing rule, the levels in the true curve."""

from _q2_06 import FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, graph, num, page, rect, solid, words
from _q2_06_gases import GASES, WELL, climb

H = 3.0
S = climb("ethane")
REST = S["S"] - num.shake(289) - S["book"]
BARS = (("a spring", "of 289 cm$^{-1}$", num.shake(289), SHAKE), ("the mixing", "rule", num.mixed(289), HYBRID), ("levels in the", "true curve", WELL, TURN))
assert [f"{REST + v:+.2f}" for *_, v, _ in BARS] == ["-0.75", "-0.73", "-0.02"], [REST + v for *_, v, _ in BARS]


def of_places():
    """The table of sec:ens-the-row: ethane from the places of its atoms (in Å, from the same page), beside the three constants that the page prints."""
    carbon, out, along = 0.7680, 1.0192, 1.1573             # carbon on the long axis; hydrogen from the long axis, and along it
    long_ = 6 * 1.00783 * out**2
    cross = 2 * 12 * carbon**2 + 6 * 1.00783 * (out**2 / 2 + along**2)
    turns = (16.857629 / long_, 16.857629 / cross, 16.857629 / cross)
    _, printed, same, _, _ = GASES["ethane"]
    rows = []
    for b in (printed, turns):
        turn, twist = num.turn(b, same, num.ROOM), num.in_a_well(1024, 4 * b[0])
        rows.append((100 * (16.857629 / (6 * 1.00783 * b[0])) ** 0.5, 4 * b[0], turn, twist, REST + turn - S["turn"] + twist))
    return turns, rows


TURNS, ROWS = of_places()
assert [f"{b:.3f}" for b in TURNS] == ["2.684", "0.664", "0.664"]
assert [tuple(f"{v:.{d}f}" for v, d in zip(r, (1, 2, 2, 2, 2), strict=True)) for r in ROWS] == [("105.2", "10.08", "68.18", "7.14", "0.20"), ("101.9", "10.73", "68.16", "6.92", "-0.04")], ROWS


@figure("q2-06-the-row-explained", size=(FULL, H), kind="graph",
        alt="Three bars for our sum for ethane minus the table, in joules per kelvin and mole. With the twist as a spring of 289 per centimetre minus 0.75. With the mixing rule minus 0.73. With the levels in the true curve minus 0.02. "
            "Beside the bars an ethane molecule with an arrow that turns one end.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.9, 9.0, 6.5), (0, 3), (-1, 0.2), [], [-1, -0.8, -0.6, -0.4, -0.2, 0, 0.2], "", "our sum minus the table, in J/(mol K)")
    c.segment(g(0, 0), g(3, 0), width=1.2)
    for i, (one, two, v, color) in enumerate(BARS):
        v = REST + v
        a, b = g(i + 0.25, 0), g(i + 0.75, v)
        rect(c, a[0], b[1], b[0], a[1], color=color, fill=color, k=0.7, width=0.8)
        words(c, (a[0] + b[0]) / 2, b[1] - 0.27, f"{v:+.2f}".replace("-", "$-$"), size=SMALL, color=color)
        words(c, (a[0] + b[0]) / 2, 1.5, [one, two], size=SMALL, color=color, step=0.38)
    solid(c, "ethane", 11.2, 4.4, scale=0.75, turn=12, tilt=10)
    words(c, 11.2, 2.75, "one end turns", size=SMALL)
    words(c, 11.2, 2.37, "against the other", size=SMALL)
    words(c, 6.73, 0.45, "ethane at 298.15 K and 1 bar, three constants from a structure, bands measured", size=SMALL, color=GREY)
