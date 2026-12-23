"""P4, Chapter 8, fig:pas-error-height-is-all. The lines of two invented steps cross: the lower hill wins only in the cold."""

from _p4_08 import BACK, FULL, INK, R, SMALL, USED, frame, math, page, text

from chb.figlib import figure

W, H = 0.9 * FULL, 2.9
STEPS = ((80, 11, USED), (90, 15, BACK))
CROSS = 10e3 / (R * 4 * math.log(10))
assert round(CROSS) == 131 and round(10 ** 4 * math.exp(-10e3 / R / 298.15)) == 177


def lg(e, a, x):
    """The decimal logarithm of the constant at x = 1000/T."""
    return a - e * x / R / math.log(10)


@figure("p4-08-error-height-is-all", size=(W, H), kind="graph",
        alt="The decimal logarithm of the constant against 1000 over T from 2 to 10. Two falling lines cross at 7.6, that is at 131 kelvin. Left of the crossing, in the warm, the steeper line "
            "of step 2 is higher. Right of it, in the cold, the flatter line of step 1 is higher.")
def cross(c):
    page(c, W, H)
    f = frame(c, (2, 10), (-32, 8), (1.2, 0.95, 9.7, 6.4))
    f.axes("1000/T", r"\log_{10} k", r"\mathrm{K}^{-1}", "", xticks=range(2, 11, 2), yticks=(-30, -20, -10, 0), over=0.25)
    for e, a, k in STEPS:
        end = min(10, (a + 32) * R * math.log(10) / e)
        f.curve(lambda x, e=e, a=a: lg(e, a, x), 2, end, color=k, width=1.8)
    x = 1e3 / CROSS
    c.circle(f(x, lg(80, 11, x)), 0.13, n=30, color=INK, fill="white", width=1.3)
    c.text(f(x, lg(80, 11, x)), "equal at 131 K", pos="above right", gap=7, color=INK)
    c.segment(f(3.354, -6), f(3.354, 5), color="muted", width=0.8, dash="dashed")
    c.text(f(3.354, 5), r"25\,°C: step 2 is 177 times as fast", pos="right", gap=4, size=SMALL, color=INK)
    lines_at = ((USED, "step 1: 80 kJ/mol, $A = 10^{11}$/s", -23.5), (BACK, "step 2: 90 kJ/mol, $A = 10^{15}$/s", -27.0))
    for k, words, y in lines_at:
        c.segment(f(2.3, y), f(2.75, y), color=k, width=1.8)
        c.text(f(2.8, y), words, pos="right", gap=3, size=SMALL, color=k)
