"""F6, Chapter 6, fig:atw-cooling. Two cooling curves for equal masses, computed with the specific heats of 1819 for iron and lead."""

from _f6_06 import FULL, GREY, HEAT, INK, SOURCE, STONE, figure, math, page, say, tint


IRON, LEAD = HEAT["iron"][0], HEAT["lead"][0]
RATIO = IRON / LEAD
FALL = math.log(2)                                               # the time in which lead falls to one half is one step of the axis
assert round(RATIO, 2) == 3.75 and round(math.exp(-FALL), 6) == 0.5


@figure("f6-06-cooling-curves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph. Along the foot the time without a unit, from 0 to 6 steps. Upward the part of the first warmth that is left, "
            "from 0 to 1. The curve of lead falls fast and is at one half after 1 step. The curve of iron falls slowly and is at "
            "one half after 3.75 steps.")
def cooling_curves(c):
    page(c, FULL, 2.6)
    X = lambda t: 1.4 + 1.8 * t
    Y = lambda p: 1.25 + 4.7 * p
    for p, words in ((0, "0"), (0.5, "1/2"), (1, "1")):
        c.segment((X(0), Y(p)), (X(6), Y(p)), color=tint(GREY, 0.7), width=0.6)
        say(c, X(0) - 0.15, Y(p), words, pos="left", color=GREY)
    for tau, ink, name, at in ((1, STONE, "lead", 2.1), (RATIO, SOURCE, "iron", 5.0)):
        c.path([(X(t / 20), Y(math.exp(-FALL * t / 20 / tau))) for t in range(121)], color=ink, width=2.2)
        c.segment((X(tau), Y(0)), (X(tau), Y(0.5)), color=ink, width=1.0, dash="dashed")
        c.circle((X(tau), Y(0.5)), 0.1, n=24, color=ink, fill=ink)
        say(c, X(at) + 0.1, Y(math.exp(-FALL * at / tau)) + 0.3, rf"\textbf{{{name}}}", pos="right", color=INK if name == "lead" else ink)
        say(c, X(tau), Y(0) - 0.35, f"{tau:g}" if tau == 1 else f"{tau:.2f}", color=INK)
    c.path([(X(0), Y(1.08)), (X(0), Y(0)), (X(6) + 0.3, Y(0))], color=GREY, width=1.2)
    say(c, X(6) + 0.3, Y(0) - 0.35, "time", pos="left", color=GREY)
    say(c, X(0) + 0.2, Y(1) + 0.35, "how much of the first warmth is left", pos="right", color=GREY)
    say(c, X((1 + RATIO) / 2), 0.35, "down to one half: 3.75 times as long", color=INK)
