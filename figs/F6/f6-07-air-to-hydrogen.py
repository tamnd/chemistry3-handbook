"""F6, Chapter 7, fig:krl-air-to-hydrogen. The straight line from the density against air to the weight of the molecule."""

from _f6_07 import AIR, GREY, INK, MOLECULE, SLIP, dot, figure, page, say, tint


GASES = (("hydrogen", "hydrogen", (0.65, 0.14, "right")), ("ammonia", "ammonia", (-0.2, 0.18, "left")), ("carbon monoxide", "carbon monoxide", (0.25, -0.15, "right")),
         ("carbon dioxide", "carbon dioxide", (0.25, -0.15, "right")), ("chlorine", "chlorine", (0.25, -0.15, "right")), ("diethyl ether", "ether", (-0.25, 0.15, "left")))
assert round(AIR * 1.247, 1) == 36.0


@figure("f6-07-air-to-hydrogen", size=(4.77, 3.0), aspect="auto", kind="graph",
        alt="A graph. Across the density against air from 0 to 3, up the weight of the molecule from 0 to 90. A straight line through "
            "zero goes through 28.87 at the density 1. On it stand hydrogen 2, ammonia 17, carbon monoxide 28, carbon dioxide 44, "
            "chlorine 71 and ether 74. A ring at the density 1.247 is the old measurement for hydrogen chloride.")
def air_to_hydrogen(c):
    page(c, 4.77, 3.0)
    X = lambda d: 1.5 + 3.35 * d
    Y = lambda m: 1.25 + 0.066 * m
    for m in range(0, 91, 10):
        c.segment((X(0), Y(m)), (X(3), Y(m)), color=tint(GREY, 0.78), width=0.6)
        if m % 20 == 0:
            say(c, X(0) - 0.15, Y(m), str(m), pos="left", color=GREY)
    for k in range(7):
        c.segment((X(k / 2), Y(0) - 0.08), (X(k / 2), Y(90)), color=tint(GREY, 0.78), width=0.6)
        say(c, X(k / 2), Y(0) - 0.38, f"{k / 2:g}", color=GREY)
    c.path([(X(0), Y(93)), (X(0), Y(0)), (X(3.08), Y(0))], color=GREY, width=1.2)
    c.segment((X(0), Y(0)), (X(3), Y(3 * AIR)), color=INK, width=1.6)
    c.path([(X(1), Y(0)), (X(1), Y(AIR)), (X(0), Y(AIR))], color=INK, width=1.0, dash="dashed")
    say(c, X(0) + 0.12, Y(AIR) + 0.25, "air 28.87", pos="right")
    for name, words, (dx, dy, pos) in GASES:
        m = MOLECULE[name]
        dot(c, X(m / AIR), Y(m), r=0.1)
        say(c, X(m / AIR) + dx, Y(m) + dy, words, pos=pos)
    c.circle((X(1.247), Y(AIR * 1.247)), 0.14, n=30, color=SLIP, fill="white", width=1.8)
    say(c, X(1.247) + 0.25, Y(AIR * 1.247) - 0.2, "hydrogen chloride, 1.247", pos="right", color=SLIP)
    say(c, X(1.5), 0.3, "density against air", color=GREY)
    say(c, 0.05, Y(93) + 0.35, "weight of the molecule, hydrogen = 2", pos="right", color=GREY)
