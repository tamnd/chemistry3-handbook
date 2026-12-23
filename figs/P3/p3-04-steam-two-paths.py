"""P3, Chapter 4, fig:one-steam-two-paths. Two paths for a mole of steam, with heat and entropy of each leg."""

from _p3_04 import COLD, ENTROPY, HEAT, page, ph, say, signed

from chb.figlib import FULL, figure

H = 2.75
LEGS = {"A1": (2139, 4.834), "A2": (-2794, -5.905), "B1": (-2502, -6.056), "B2": (2205, 4.984)}
Q = {k: LEGS[k + "1"][0] + LEGS[k + "2"][0] for k in "AB"}
S = {k: LEGS[k + "1"][1] + LEGS[k + "2"][1] for k in "AB"}
assert Q == {"A": -655, "B": -297} and all(round(v, 2) == -1.07 for v in S.values())


@figure("p3-04-steam-two-paths", size=(FULL, H), kind="graph",
        alt="The plane of temperature and pressure with four corners. Path A goes right from 140 to 200 degrees at 1 bar, with 2139 joules and 4.834 joules per kelvin, then up to 2 "
            "bar with minus 2794 joules and minus 5.905. Path B goes up first with minus 2502 joules and minus 6.056, then right with 2205 joules and 4.984.")
def paths(c):
    page(c, FULL, H)
    f = ph.Frame(c, (128, 212), (0.72, 2.25), box=(1.1, 0.85, 12.1, 6.1))
    f.axes("t", "p", "°C", "bar", xticks=(140, 160, 180, 200), yticks=(1, 2), over=0.2, grid=False)
    a, b, d, e = f(140, 1), f(200, 1), f(140, 2), f(200, 2)
    for p, q, col in ((a, b, HEAT), (b, e, HEAT), (a, d, COLD), (d, e, COLD)):
        t = 0.03
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), color=col, width=2.0)
    for p in (a, b, d, e):
        c.circle(p, 0.1, color=None, fill="ink")

    def leg(x, y, name, pos):
        q, s = LEGS[name]
        say(c, x, y, f"${signed(q, 0)}$ J", HEAT, pos, gap=0)
        say(c, x, y - 0.45, f"${signed(s, 3)}$ J/K", ENTROPY, pos, gap=0)
    mid = (a[0] + b[0]) / 2
    leg(mid, a[1] + 0.85, "A1", "center")
    leg(b[0] - 0.25, (b[1] + e[1]) / 2 + 0.2, "A2", "left")
    leg(a[0] + 0.25, (a[1] + d[1]) / 2 + 0.2, "B1", "right")
    leg(mid, d[1] - 0.35, "B2", "center")
    say(c, mid, a[1] - 0.3, "path A: warm first", HEAT)
    say(c, mid, d[1] + 0.3, "path B: press first", COLD)
    say(c, a[0] - 0.12, a[1], "start", pos="left")
    say(c, e[0], e[1] + 0.1, "end", pos="above")
