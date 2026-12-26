"""T1, Chapter 7, Section 2. The pressure in a cartridge at 0 degrees Celsius while it empties."""

from _t1 import page, words
from _t1_07 import B, GREY, LIQ, SEA, big_steps, plot, ring, tiny_steps

from chb.figlib import FULL, figure

H = 2.9
SMOOTH = tiny_steps()
DOTS = big_steps()
_at = {round(k / 10, 1): min(SMOOTH, key=lambda r: abs(r[0] - k / 10))[1] for k in range(1, 11)}
assert [round(_at[k / 10], 2) for k in (10, 5, 4, 2)] == [2.14, 1.34, 1.2, 1.05]


@figure("t1-07-cartridge-empties", size=(FULL, H), kind="graph",
        alt="Pressure in bar at 0 degrees Celsius against the part of the liquid that is still there, from 100 percent on the left to 0 on the right. The line falls from 2.14 bar to 1.34 at one half and 1.05 at a fifth, and then runs almost level. Seven dots stand near it or a little below it. A dashed line at 1.01 bar is the air at the sea.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 11.6, 6.2), (-100, 0), (0.8, 2.3), (-100, -80, -60, -40, -20, 0), (1, 1.5, 2), "Liquid that is still in the cartridge, percent", "Pressure, bar", tick=lambda v: f"{-v}",
              ytick=lambda v: f"{v:.1f}")
    c.path([at(-100 * n, p) for n, p, _ in SMOOTH[::40]] + [at(-0.5, SMOOTH[-1][1])], color=LIQ, width=2.0)
    for liquid, _, _, p, _ in DOTS:
        c.circle(at(-10 * liquid, p), 0.09, color="ink", fill="ink")
    c.segment(at(-100, SEA), at(0, SEA), color=GREY, width=1.1, dash="dashed")
    words(c, at(-98, 0)[0], at(0, SEA)[1] - 0.3, "air at the sea, 1.01 bar", pos="right", colour=GREY)
    ring(c, at(-20, _at[0.2]), LIQ)
    words(c, at(-20, 0)[0], at(0, 1.05)[1] + 0.5, ["a fifth is left:", "the flame dies"])
    words(c, at(-62, 0)[0], at(0, 1.92)[1], "propane leaves first", colour=LIQ, pos="right")
    assert B[0] < _at[0.2]
