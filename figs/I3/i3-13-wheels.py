"""I3, Chapter 13: the door of the ruthenium catalyst and the wheel of palladium. fig:mts-lose-one, fig:mts-wheel, fig:mts-count, fig:mts-check-step."""

from _i3 import CHLORINE, EDGE, GIFT, METAL, OTHER, PHOSPHINE, bold, ce, curl, page, say
from _i3_halves import HUE
from _i3_wheel import partner, station, wheel
from chb.figlib import FULL, figure, tint

PALLADIUM = (("PdL2", 14, "0"), ("PdL2(R)(X)", 16, "II"), ("PdL2(R)(R')", 16, "II"))
ONE, TWO = HUE["R"], HUE["R′"]                                            # the group from the halide, the group from the second metal


def check():
    """Palladium brings 10, L brings 2, a carbon group or a halogen brings 1."""
    worth = {"PdL2": (0, 0), "PdL2(R)(X)": (2, 2), "PdL2(R)(R')": (2, 2)}
    for name, n, ox in PALLADIUM:
        more, charge = worth[name]
        assert 10 + 4 + more == n and {0: "0", 2: "II"}[charge] == ox
    assert 8 + 2 + 2 + 4 == 16


check()


@figure("i3-13-must-lose-one-first", size=(FULL, 2.15), aspect="auto", kind="mechanism",
        alt="From left to right: RuCl2L2(=CHR) with 16 electrons, a double arrow at which L leaves or comes back, then RuCl2L(=CHR) with 14 electrons, then an alkene comes and the complex "
            "with the alkene has 16. A bent arrow leads back from 14 to 16 when L returns.")
def door(c):
    page(c, FULL, 2.15)
    y, w = 2.75, 3.5
    at = (1.9, 6.73, 11.56)
    for k, (x, name, n) in enumerate(zip(at, ("RuCl2L2(=CHR)", "RuCl2L(=CHR)", "RuCl2L(alkene)(=CHR)"), (16, 14, 16), strict=True)):
        station(c, (x, y), (name, n, ""), w, 1.2, "Ru", fill=tint(GIFT, 0.86) if k == 1 else "white", small="normalsize")
    gap = 0.12
    a, b = at[0] + w / 2 + gap, at[1] - w / 2 - gap
    c.arrow((a, y + 0.13), (b, y + 0.13), color=METAL, width=1.8)
    c.arrow((b, y - 0.13), (a, y - 0.13), color=METAL, width=1.8)
    a, b = at[1] + w / 2 + gap, at[2] - w / 2 - gap
    c.arrow((a, y + 0.13), (b, y + 0.13), color=METAL, width=1.8)
    c.arrow((b, y - 0.13), (a, y - 0.13), color=METAL, width=1.8)
    m = (at[0] + at[1]) / 2
    curl(c, (m - 0.1, y + 0.3), (m + 0.55, y + 1.35), -0.12, PHOSPHINE, width=1.6)
    say(c, m + 0.75, y + 1.55, "L leaves", color=PHOSPHINE)
    curl(c, (m + 0.55, y - 1.35), (m - 0.1, y - 0.3), -0.12, PHOSPHINE, width=1.6)
    say(c, m + 0.75, y - 1.55, "L comes back", color=PHOSPHINE)
    m = (at[1] + at[2]) / 2
    curl(c, (m - 0.65, y + 1.35), (m, y + 0.3), 0.12, GIFT, width=1.6)
    say(c, m - 0.75, y + 1.55, "alkene", color=GIFT, pos="center")
    say(c, at[0], y - 1.0, "in the bottle", color="mutedtext")
    say(c, at[2], y - 1.0, "on the way to the square", color="mutedtext")
    say(c, at[0], 4.95, bold("beside the wheel"))
    say(c, at[2], 4.95, bold("on the wheel"))


@figure("i3-13-wheel-of-palladium", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="A wheel with three stations: PdL2 with 14 electrons and palladium zero, PdL2(R)(X) with 16 and palladium two, PdL2(R)(R prime) with 16 and palladium two. R-X comes in by "
            "oxidative addition. R prime-M comes in and M-X leaves by transmetalation. R-R prime leaves by reductive elimination.")
def palladium(c):
    page(c, FULL, 3.0)
    o, rx, ry = (6.73, 3.2), 3.3, 2.75
    wheel(c, o, rx, ry, PALLADIUM, metal="Pd", mark=0, small="normalsize", h=1.16, w=2.9)
    partner(c, o, rx, ry, 42, "R-X", out=1.0, hue=ONE)
    say(c, 10.35, 4.05, "1 oxidative addition", pos="right")
    partner(c, o, rx, ry, -74, "R'-M", out=0.72, turn=16, hue=TWO, gap=0.6)
    partner(c, o, rx, ry, -104, "M-X", leaves=True, out=0.72, turn=14, hue=CHLORINE, gap=0.55)
    say(c, 6.73, 2.8, "2 transmetalation")
    partner(c, o, rx, ry, 142, "R-R'", leaves=True, out=1.0, turn=10, hue=OTHER, gap=0.42)
    say(c, 3.05, 4.05, "3 reductive elimination", pos="left")


@figure("i3-13-count-round-palladium", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Two lines over four stations. The count goes 14, 16, 16, 14. The oxidation number of palladium goes 0, 2, 2, 0.")
def counts(c):
    page(c, FULL, 2.45)
    row = (*PALLADIUM, PALLADIUM[0])
    ox = [{"0": 0, "II": 2}[s[2]] for s in row]
    X = lambda k: 3.6 + 2.85 * k
    N, Q = lambda n: 4.0 + 0.62 * (n - 14), lambda q: 1.45 + 0.55 * q
    for n in (14, 16):
        c.segment((X(0) - 0.4, N(n)), (X(3) + 0.4, N(n)), color="light", width=0.6)
        say(c, X(0) - 0.6, N(n), str(n), pos="left")
    for q, name in ((0, "0"), (2, "II")):
        c.segment((X(0) - 0.4, Q(q)), (X(3) + 0.4, Q(q)), color="light", width=0.6)
        say(c, X(0) - 0.6, Q(q), name, pos="left")
    say(c, 0.1, N(15), "count", pos="right", color=GIFT)
    say(c, 0.1, Q(1), "palladium", pos="right", color=OTHER)
    c.path([(X(k), N(s[1])) for k, s in enumerate(row)], color=GIFT, width=2.0)
    c.path([(X(k), Q(q)) for k, q in enumerate(ox)], color=OTHER, width=2.0)
    for k, s in enumerate(row):
        c.circle((X(k), N(s[1])), 0.1, fill=GIFT, color=GIFT, width=1.0)
        c.circle((X(k), Q(ox[k])), 0.1, fill="white", color=OTHER, width=1.8)
        say(c, X(k), 0.55, ce(s[0]))
    for k, words in enumerate(("1 comes in", "2 changes", "3 goes out")):
        say(c, X(k + 0.5), 5.85, words, color="mutedtext")


STEPS = (("L2Pd(R)(R')", "", "L2Pd", "R-R'"), ("LPd(X)(R)(C2H4)", "", "LPd(X)(CH2CH2R)", ""), ("L2Pd", "R-X", "L2Pd(R)(X)", ""), ("L2Pd(R)(X)", "R'-M", "L2Pd(R)(R')", "M-X"))


@figure("i3-13-check-which-step", size=(FULL, 1.95), aspect="auto", kind="mechanism",
        alt="Four rows with a change at palladium. Row 1: L2Pd(R)(R prime) gives L2Pd and R-R prime. Row 2: LPd(X)(R)(C2H4) gives LPd(X)(CH2CH2R). Row 3: L2Pd and R-X give L2Pd(R)(X). Row 4: "
            "L2Pd(R)(X) and R prime-M give L2Pd(R)(R prime) and M-X.")
def which(c):
    page(c, FULL, 1.95)
    for k, (a, b, p, q) in enumerate(STEPS):
        y = 4.35 - 1.2 * k
        say(c, 0.5, y, bold(str(k + 1)), color=OTHER)
        say(c, 3.0, y, ce(a))
        if b:
            say(c, 4.75, y, "+")
            say(c, 5.65, y, ce(b))
        c.arrow((6.5, y), (7.7, y), color=EDGE, width=1.6)
        say(c, 9.6, y, ce(p))
        if q:
            say(c, 11.35, y, "+")
            say(c, 12.3, y, ce(q))
        if k < 3:
            c.segment((0.1, y - 0.6), (13.36, y - 0.6), color="light", width=0.7)


