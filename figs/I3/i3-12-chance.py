"""I3, Chapter 12: lengths, faces and speeds as numbers of chance. fig:zng-spread, fig:zng-check-single, fig:zng-energy, fig:zng-race,
fig:zng-check-shorter, fig:zng-two-curves. All curves are computed here."""

import math

from _i3 import GIFT, HYDROGEN, METAL, SHORE, WRONG, bold, page, panel, say
from _i3_01 import table
from _i3_12 import BAD, CHAIN, GOOD, axes, by_mass, core, dispersity, right_share, wave

from chb.figlib import FULL, figure

LOW, HIGH = 1.0, 5.4


def spread(means, x):
    """The share of the mass for each step of the logarithm: a mixture of kinds in equal masses."""
    n = 10 ** x
    return sum(n * math.log(10) * by_mass(n, m) for m in means) / len(means)


def line(c, fx, fy, f, a, b, hue, width=2.0, dash="solid", n=160):
    c.path([(fx(a + (b - a) * k / n), fy(f(a + (b - a) * k / n))) for k in range(n + 1)], color=hue, width=width, dash=dash)


@figure("i3-12-spread-of-lengths", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs of the share of the mass against the number of units, from 10 to 100,000. Left one narrow hump with its middle near 1000 and Mw/Mn 2. Right one low and wide hump, "
            "the sum of three narrow ones, with Mw/Mn 6.1.")
def lengths(c):
    page(c, FULL, 2.6)
    ticks, names = (1, 2, 3, 4, 5), ("10", "100", "1000", "10,000", "100,000")
    kinds = (250, 1000, 4000)
    for k, means in enumerate(((1000,), kinds)):
        fx, fy = axes(c, (0.75 + 6.75 * k, 1.25, 6.35 + 6.75 * k, 5.2), (LOW, HIGH), (0, 1.35), ticks, (), "units in a chain", "share of the mass", xl=names)
        if k:
            for m in means:
                line(c, fx, fy, lambda x, m=m: spread((m,), x) / 3, LOW, HIGH, SHORE, 1.3, "dashed")
        line(c, fx, fy, lambda x, means=means: spread(means, x), LOW, HIGH, METAL if k else GOOD)
        say(c, 3.55 + 6.75 * k, 6.15, bold(("one kind of place", "three kinds of places")[k]))
        ratio = f"{dispersity(means):.1f}" if k else "2"
        say(c, fx(1.1), 4.55, rf"$M_\mathrm{{w}}/M_\mathrm{{n}} = {ratio}$", pos="right")
    say(c, 6.75, 0.15, "computed", size="footnotesize", color="mutedtext")


@figure("i3-12-check-single-site", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Three graphs A, B and C of the share of the mass against the number of units, with the same axis. A has one hump. B has two humps, far apart. C has one hump that is about twice "
            "as wide as that of A.")
def single(c):
    page(c, FULL, 2.0)
    for k, means in enumerate(((1000,), (120, 9000), (120, 420, 1500, 5200, 18000))):
        fx, fy = axes(c, (0.4 + 4.5 * k, 1.15, 4.2 + 4.5 * k, 3.9), (LOW, HIGH), (0, 1.35), (1, 3, 5), (), "units in a chain", "", xl=("10", "1000", "100,000"))
        line(c, fx, fy, lambda x, means=means: spread(means, x), LOW, HIGH, CHAIN)
        say(c, 0.75 + 4.5 * k, 4.4, bold("ABC"[k]))


@figure("i3-12-energy-of-a-choice", size=(4.6, 2.75), aspect="auto", kind="graph",
        alt="The share of right units against the difference of the two passes from 0 to 16 kilojoules for each mole. Both curves begin at 50 percent and rise to near 100. At 25 degrees, 95 "
            "percent needs 7.3 and 99 percent needs 11.4. The curve for 70 degrees lies a little lower.")
def energy(c):
    page(c, 4.6, 2.75)
    fx, fy = axes(c, (1.25, 1.25, 11.2, 6.1), (0, 16), (50, 102), (0, 4, 8, 12, 16), (50, 60, 70, 80, 90, 100), "difference of the two passes in kJ/mol", "right units in percent")
    line(c, fx, fy, lambda x: 100 * right_share(x, 70), 0, 16, HYDROGEN)
    line(c, fx, fy, lambda x: 100 * right_share(x, 25), 0, 16, GOOD)
    for x, y, words in ((7.3, 95, "7.3"), (11.4, 99, "11.4")):
        c.segment((fx(x), fy(50)), (fx(x), fy(y)), color="ink", width=0.9, dash="dashed")
        c.circle((fx(x), fy(y)), 0.1, fill="white", color="ink", width=1.3)
        say(c, fx(x) + 0.12, fy(58), words, pos="right", size="footnotesize")
    say(c, fx(1.5), fy(82), "25 °C", color=GOOD, pos="left", size="footnotesize")
    say(c, fx(4.6), fy(76), "70 °C", color=HYDROGEN, pos="right", size="footnotesize")


@figure("i3-12-length-as-a-race", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A metal with a chain stands at a fork. The wide road leads to one unit more, a thousand times in a second, and back to the same fork. The narrow road leads to an end, once in "
            "a second. The mean length is 1000 divided by 1, that is 1000 units.")
def race(c):
    page(c, FULL, 2.3)
    o = (3.6, 2.9)
    wave(c, (0.9, 2.9), (3.3, 2.9), width=2.2)
    core(c, o)
    say(c, 2.0, 2.35, "chain", size="footnotesize")
    c.arrow((4.15, 3.2), (6.4, 4.4), color=GOOD, width=5.0)
    c.arrow((4.15, 2.6), (6.4, 1.5), color=WRONG, width=1.2)
    say(c, 6.7, 4.65, bold("one unit more"), pos="right", color=GOOD)
    say(c, 6.7, 4.15, "1000 in a second", pos="right")
    say(c, 6.7, 1.5, bold("an end"), pos="right", color=WRONG)
    say(c, 6.7, 1.0, "1 in a second", pos="right")
    pts = [(6.6 - 3.0 * k / 24, 4.95 + 0.55 * math.sin(math.pi * k / 24) - 1.35 * (k / 24) ** 2) for k in range(25)]
    c.path(pts, color=SHORE, width=1.3, dash="dashed")
    c.arrow(pts[-2], pts[-1], color=SHORE, width=1.3)
    say(c, 3.4, 5.35, "back to the fork", size="footnotesize", color="mutedtext")
    panel(c, 10.0, 2.0, 13.3, 3.9, fill="#F8FAFC")
    say(c, 11.65, 3.35, "mean length")
    say(c, 11.65, 2.6, "$1000 / 1 = 1000$")


@figure("i3-12-check-shorter-chains", size=(4.2, 1.75), aspect="auto", kind="drawing",
        alt="A table of four metals with units in a second and ends in a second. A 1000 and 0.2, B 4000 and 4, C 1000 and 2, D 2000 and 1.")
def shorter(c):
    page(c, 4.2, 1.75)
    rows = (("metal", "units in a second", "ends in a second"), ("A", "1000", "0.2"), ("B", "4000", "4"), ("C", "1000", "2"), ("D", "2000", "1"))
    table(c, 0.4, 4.1, (2.2, 3.9, 3.8), rows, h=0.74)


@figure("i3-12-problem-two-curves", size=(4.4, 2.7), aspect="auto", kind="graph",
        alt="The share of mmmm against the chance of an error from 0 to 0.5. Both curves begin at 1 and meet again at 0.5 with 0.06. In between curve 1 lies below curve 2.")
def two(c):
    page(c, 4.4, 2.7)
    fx, fy = axes(c, (1.15, 1.25, 10.8, 6.0), (0, 0.5), (0, 1), (0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, 0.2, 0.4, 0.6, 0.8, 1), "chance of an error, $e$", "share of $mmmm$")
    line(c, fx, fy, lambda e: (1 - e) ** 5 + e ** 5, 0, 0.5, BAD)
    line(c, fx, fy, lambda e: (1 - e) ** 4, 0, 0.5, GIFT)
    say(c, fx(0.115), fy(0.47), bold("1"), color=BAD, pos="left")
    say(c, fx(0.165), fy(0.56), bold("2"), color=GIFT, pos="right")
