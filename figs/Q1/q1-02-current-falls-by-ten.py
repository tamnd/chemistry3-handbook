"""Q1, Chapter 2, fig:box-current-falls-by-ten. The current against the change of the gap, for three heights of the wall, and a factor of ten for each 0.1 nm."""

from _q1_02 import HBAR2, INK, KINETIC, PLUS, POTENTIAL, frame, math, page, text

from chb.figlib import figure

W, H = 4.5, 2.9
HEIGHTS = (3.0, 4.5, 6.0)
RULE = HBAR2 * (math.log(10) / 0.2) ** 2
assert round(RULE, 2) == 5.05


@figure("q1-02-current-falls-by-ten", size=(W, H), kind="graph",
        alt="The current on a logarithmic scale against the growth of the gap from 0 to 0.4 nanometres. Three straight lines fall from 1: for a wall of 3 electronvolts to 0.0008, for 4.5 to 0.00017 and for 6 to 0.00004. The dashed "
            "line of a factor of ten for each 0.1 nanometres ends at 0.0001, between the last two.")
def falls(c):
    page(c, W, H)
    f = frame(c, (0, 0.4), (-5, 0), (1.75, 1.0, 8.6, 6.3))
    c.path([f(0, -5), f(0.4, -5) + (0.3, 0)], color=INK, width=0.5, arrow="->")
    c.path([f(0, -5), f(0, 0) + (0, 0.3)], color=INK, width=0.5, arrow="->")
    for x in (0, 0.1, 0.2, 0.3, 0.4):
        c.tick(f(x, -5), (0, 1))
        c.path([f(x, -5), f(x, 0)], color="light", width=0.4)
        text(c, *f(x, -5), f"${x:g}$", INK, "below", gap=3)
    for p in range(-5, 1):
        c.tick(f(0, p), (1, 0))
        c.path([f(0, p), f(0.4, p)], color="light", width=0.4)
        text(c, *f(0, p), "1" if p == 0 else f"$10^{{{p}}}$", INK, "left", gap=3)
    text(c, *f(0.2, -5) - (0, 0.72), "growth of the gap in nm", INK)
    text(c, *f(0, 0) + (0, 0.35), "current, as a share", INK, "right", gap=4)
    for v, col in zip(HEIGHTS, (POTENTIAL, PLUS, KINETIC)):
        slope = 2 * math.sqrt(v / HBAR2) / math.log(10)
        end = 0.4
        c.segment(f(0, 0), f(end, -slope * end), color=col, width=1.8)
        text(c, *f(end, -slope * end), f"{v:g} eV", col, "right", gap=4)
    c.segment(f(0, 0), f(0.4, -4), color=INK, width=1.0, dash="dashed")
    c.segment(f(0.02, -4.5), f(0.055, -4.5), color=INK, width=1.0, dash="dashed")
    text(c, *f(0.06, -4.5), "a tenth for each 0.1 nm", INK, "right", gap=1)
