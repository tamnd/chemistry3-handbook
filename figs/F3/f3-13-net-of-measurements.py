"""F3, Chapter 13, fig:con-net-of-measurements. A small adjustment: three constants tied together, pulled by two measurements.

All positions are distances from the numbers of today, in parts in a thousand million. The balls give N_A, the balances give h; the
product N_A h is known, so h goes down when N_A goes up; and e goes with the square root of h. See interactive/net-of-measurements."""

from _f3_13 import FIXED, NA, OTHER, READ, SEVEN, join, tint

from chb.figlib import FULL, figure

PPB = 1e-6 / (NA / 1e23) * 1e9
_b, _k = (join([r[2:] for r in SEVEN if r[1] == road]) for road in ("ball", "balance"))
BALLS, U_BALLS = (_b[0] - 0.76) * PPB, _b[1] * PPB
BALANCES, U_BALANCES = -(_k[0] - 0.76) * PPB, _k[1] * PPB             # for h
assert (round(BALLS), round(U_BALLS), round(BALANCES), round(U_BALANCES)) == (-23, 9, -13, 7)


def adjust(balls=-23.0, u_balls=9.0, balances=-13.0, u_balances=7.0):
    """(N_A, h, e) of the adjustment."""
    p, q = u_balls ** -2, u_balances ** -2
    na = (p * balls - q * balances) / (p + q)
    return na, -na, -na / 2


@figure("f3-13-net-of-measurements", size=(FULL, 2.6), kind="graph",
        alt="Three horizontal scales under each other, for the Avogadro constant, the Planck constant and the elementary charge, from minus 40 "
            "to plus 40 parts in a thousand million. A ring on each scale is the adjusted value, near zero. The balls pull the Avogadro constant to "
            "minus 23, the balances pull the Planck constant to minus 13. Lines tie the three rings together.")
def net_of_measurements(c):
    na, h, e = adjust()

    def x(v):
        return 7.6 + 0.115 * v

    place = {"N": (x(na), 4.6), "h": (x(h), 2.8), "e": (x(e), 1.0)}
    for (y, words) in ((4.6, r"N_\mathrm{A}"), (2.8, "h"), (1.0, "e")):
        c.segment((x(-43), y), (x(43), y), color="muted", width=0.8)
        for t in range(-40, 41, 20):
            c.segment((x(t), y - 0.09), (x(t), y + 0.09), color="muted", width=0.6)
        c.label((2.3, y), words, pos="left", gap=0)
    for t in range(-40, 41, 20):
        c.label((x(t), 0.85), f"{t:+d}" if t else "0", pos="below", size="footnotesize", tick=True)
    c.text((x(0), -0.15), "distance from the number of today, in parts in a thousand million", pos="center")
    for y, v, u, colour, words in ((4.6, -23, 9, READ, "the balls"), (2.8, -13, 7, OTHER, "the balances")):
        c.polygon([(x(v - u), y - 0.17), (x(v + u), y - 0.17), (x(v + u), y + 0.17), (x(v - u), y + 0.17)], fill=tint(colour, 0.6), color=colour, width=0.8)
        c.point((x(v), y), color=colour, r=2.4)
        c.text((x(v), y + 0.45), words, pos="center", color=colour)
    c.path([place["N"], place["h"], place["e"]], color=FIXED, width=1.6)
    for q in place.values():
        c.circle(q, 0.17, fill="white", color=FIXED, width=1.8)
    c.text((x(6), 3.75), "one goes up, the other down", pos="right", gap=0, color=FIXED)
    c.text((x(6), 1.95), "half as far, to the same side", pos="right", gap=0, color=FIXED)


__all__ = ["adjust"]
