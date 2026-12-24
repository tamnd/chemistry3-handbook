"""I2, Chapter 4, fig:cfs-ball. The way from the free ion to the octahedron in two steps: up, then apart."""

from _i2_04 import AIMS, BETWEEN, GREY, SIX, charge, energies, page, seen, stair

from chb.figlib import FULL, figure


@figure("i2-04-ball-of-charge", size=(FULL, 3.1), aspect="auto", kind="energy-profile",
        alt="Three columns. The free ion: five levels at one low height. In a ball of charge: five levels at one height, much higher. With six "
            "charges: two levels above this height and three below it, two marks up and three marks down. Between the last two columns a broken line marks the mean.")
def ball_of_charge(c):
    page(c, FULL, 3.1)
    e = energies(SIX)
    assert abs(e["z2"] - 0.6) < 1e-9 and abs(e["xy"] + 0.4) < 1e-9
    c.arrow((0.4, 0.4), (0.4, 7.4), width=1.0)
    c.text((0.7, 7.35), "energy", pos="right", gap=0)
    free, mean, k = 1.6, 5.0, 2.1
    stair(c, 2.7, free, 1, [(0, 5, GREY, "")])
    stair(c, 7.0, mean, 1, [(0, 5, GREY, "")])
    stair(c, 11.3, mean, k, [(0.6, 2, AIMS, ""), (-0.4, 3, BETWEEN, "")])
    c.arrow((4.25, free + 0.15), (5.45, mean - 0.15), color="muted", width=1.0)
    c.text((5.1, 3.1), "all up", pos="right", gap=0, color="muted")
    c.segment((8.5, mean), (13.0, mean), color="muted", width=0.8, dash="dashed")
    c.text((13.1, mean - 0.02), "", gap=0)
    c.text((12.6, mean + 0.6 * k), r"$+0.6$", pos="right", gap=0, color=AIMS)
    c.text((12.6, mean - 0.4 * k), r"$-0.4$", pos="right", gap=0, color=BETWEEN)
    # small pictures of what stands round the metal
    c.circle((2.7, 2.75), 0.09, fill="ink")
    c.circle((7.0, 6.55), 0.72, color="#1D4ED8", width=2.4, fill="#E8EEFB")
    c.circle((7.0, 6.55), 0.09, fill="ink")
    o = (11.3, 2.55)
    for p in sorted(SIX, key=lambda q: seen(q, 28, 20)[2]):
        x, y, _ = seen(p, 28, 20)
        at = (o[0] + 0.85 * x, o[1] + 0.85 * y)
        c.segment(o, at, color="light", width=0.8)
        charge(c, at, 0.15)
    c.circle(o, 0.09, fill="ink")
    for x, words in ((2.7, "free ion"), (7.0, "six charges, spread over a ball"), (11.4, "six charges on the axes")):
        c.text((x, 0.75), r"\strut " + words, gap=0)
