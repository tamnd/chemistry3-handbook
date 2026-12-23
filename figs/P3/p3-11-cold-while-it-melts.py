"""P3, Chapter 11, fig:osm-cold. Ice and strong brine at 0, -5 and -10 degrees: the levels come together while the cup gets colder."""

from _p3_11 import BRINE, HEAT, ICE, R, T0, arrowhead, gap, lna, minus, page, panel, thermo, words

from chb.figlib import FULL, figure


@figure("p3-11-cold-while-it-melts", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Three frames at 0, minus 5 and minus 10 degrees. In each a level for ice and a level for strong brine. At 0 degrees ice lies 221 joules per mole higher and melts, at minus 5 degrees 109, and at minus 10 degrees the two are level.")
def cold(c):
    page(c, FULL, 3.0)
    ln, seen = lna(10), []
    for k, t in enumerate((0, -5, -10)):
        x = 0.25 + 4.4 * k
        panel(c, x, 0.3, x + 4.15, 7.3)
        thermo(c, x + 0.55, 1.2, 6.4, 0.85 + 0.06 * t, HEAT)
        words(c, x + 2.1, 6.9, f"{minus(t)} °C", HEAT)
        d = -(gap(T0 + t) + R * (T0 + t) * ln)
        seen.append(round(d))
        d = max(0, round(d))
        y = 5.1
        c.segment((x + 1.1, y), (x + 2.35, y), color=ICE, width=2.6)
        c.segment((x + 2.65, y - d / 70), (x + 3.9, y - d / 70), color=BRINE, width=2.6)
        words(c, x + 1.7, y + 0.4, "ice", ICE)
        words(c, x + 3.3, y - d / 70 - 0.42, "brine", BRINE)
        if d > 5:
            arrowhead(c, (x + 2.2, y - 0.1), (x + 2.85, y - d / 70 + 0.12), "ink", 1.2)
            c.segment((x + 2.35, y), (x + 3.55, y), color="muted", width=0.7, dash="dotted")
            arrowhead(c, (x + 3.5, y - d / 70), (x + 3.5, y), "muted", 0.8)
            words(c, x + 3.4, y + 0.38, f"{d} J/mol", "mutedtext", size="footnotesize")
        words(c, x + 2.45, 0.85, ("ice melts fast", "ice melts", "balance")[k], "ink")
    assert seen[0] == 221 and seen[1] == 109 and abs(seen[2]) <= 1, seen
