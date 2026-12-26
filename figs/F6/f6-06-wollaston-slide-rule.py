"""F6, Chapter 6, fig:atw-slide-rule. The idea of the scale of 1814: names on a fixed logarithmic scale, and a slider with numbers."""

from _f6_06 import CREAM, FULL, GREY, INK, SOURCE, WOOD, box, figure, math, page, say, tint


FIXED = (("oxygen", 10.0), ("water", 11.32), ("sulfur", 20.0), ("copper", 40.0), ("chlorine", 44.1), ("common salt", 73.2))
SODIUM = 73.2 - 44.1
assert round(100 * 44.1 / 73.2, 1) == 60.2 and round(100 * SODIUM / 73.2, 1) == 39.8 and round(10 + 1.32, 2) == 11.32


def rule(c, x, factor, lit):
    """Names at the left of x, the slider at the right of x; the number beside a name is its fixed number times the factor."""
    low, high = 9.0, 82.0
    y = lambda v: 7.75 - 6.75 * math.log(v / low) / math.log(high / low)
    box(c, x - 2.6, y(high), x, y(low), CREAM, WOOD, 0.9)
    box(c, x, y(high) - 0.25, x + 1.45, y(low) + 0.25, tint(SOURCE, 0.9), SOURCE, 0.9)
    for n in [*range(9, 20), *range(20, 100, 2), *range(100, 121, 5)]:
        v = n / factor
        if low <= v <= high:
            big = n in (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
            c.segment((x, y(v)), (x + (0.5 if big else 0.22), y(v)), color=SOURCE, width=1.1 if big else 0.6)
            if big and n not in (70, 90):
                say(c, x + 0.6, y(v), str(n), pos="right", color=SOURCE)
    for name, v in FIXED:
        c.segment((x - 0.25, y(v)), (x, y(v)), color=INK, width=1.1)
        up = 0.13 if name == "copper" else -0.13 if name == "chlorine" else 0
        say(c, x - 0.35, y(v) + up, rf"\textbf{{{name}}}" if name == lit else name, pos="left")
    return y


@figure("f6-06-wollaston-slide-rule", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Twice the same scale with six names from the top down: oxygen, water, sulfur, copper, chlorine, common salt. Beside "
            "it a slider with numbers from 10 on, closer and closer. On the left 10 stands beside oxygen, and one reads water "
            "11.3, sulfur 20, copper 40, chlorine 44.1, common salt 73.2. On the right the slider is moved, 100 stands beside "
            "common salt, and one reads chlorine 60.2 and oxygen 13.7.")
def wollaston_slide_rule(c):
    page(c, FULL, 3.55)
    for x, factor, lit, head in ((2.75, 1.0, "oxygen", "oxygen at 10"), (9.65, 100 / 73.2, "common salt", "common salt at 100")):
        y = rule(c, x, factor, lit)
        say(c, x - 0.6, 8.65, head, size="normalsize")
        for name, v in FIXED:
            if name in ("chlorine", "common salt") or (name in ("copper", "oxygen", "sulfur") and factor == 1) or (name == "oxygen"):
                at = y(v) + (0.12 if name == "chlorine" else -0.12 if name == "copper" and factor == 1 else 0) * (-1 if factor == 1 else 0)
                c.segment((x + 1.5, y(v)), (x + 1.75, at), color=GREY, width=0.6)
                say(c, x + 1.85, at, rf"\textbf{{{v * factor:.1f}}}".replace(".0", ""), pos="right")
    say(c, 6.73, 0.45, "the slider moves, and the names stay", color=GREY)
