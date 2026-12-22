"""F3, Chapter 1, fig:val-step-or-scatter. The four results of B. G. beside what the step of her ruler can explain."""

from _f3_01 import LATER, MEAN, READ, SHEET_MM, U_STEP, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MM, TENTH = U_STEP / 160, 0.1 * U_STEP / 160
assert f"{MM:.4f}" == "0.0018" and f"{TENTH:.5f}" == "0.00018"
WIDTH = max(SHEET_MM) - min(SHEET_MM)
assert f"{WIDTH:.4f}" == "0.0025" and round(WIDTH / 0.00018) == 14
CENTRE = 0.0770


@figure("f3-01-step-or-scatter", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A line of thicknesses from 0.0745 to 0.0795 millimetres. Four dots, at 0.0775, 0.0785, 0.0760 and 0.0761. Under them two bars "
            "round 0.0770. The one for a step of 1 millimetre reaches 0.0018 to each side. The one for a step of 0.1 millimetre "
            "reaches 0.00018 to each side and is narrower than the gaps between most of the dots.")
def step_or_scatter(c):
    f = ph.Frame(c, (0.0745, 0.0795), (0, 4))
    ticks = [0.075, 0.076, 0.077, 0.078, 0.079]
    c.segment(f(0.0745, 0), f(0.0795, 0), width=0.8)
    for t in ticks:
        c.segment(f(t, 0), f(t, -0.14), width=0.7)
        c.text(f(t, -0.42), f"{t:.3f}", pos="center", size="footnotesize")
    for k, v in enumerate(SHEET_MM):
        c.point(f(v, 3.0), color=MEAN, r=3.0)
        c.text(f(v + (0.00012 if k == 3 else -0.00012 if k == 2 else 0), 3.45), str(k + 1), pos="center", color=MEAN)
    c.text(f(0.0768, 3.0), "four stacks", pos="center", color=MEAN)
    for y, u, colour, words in ((1.95, MM, READ, "step 1 mm"), (0.9, TENTH, LATER, "step 0.1 mm")):
        c.polygon([f(CENTRE - u, y - 0.25), f(CENTRE + u, y - 0.25), f(CENTRE + u, y + 0.25), f(CENTRE - u, y + 0.25)], color=colour,
                  width=0.9, fill=tint(colour, 0.65))
        c.text(f(CENTRE + (0 if u == MM else u + 0.0001), y), words, pos="center" if u == MM else "right", gap=0,
               color="ink" if u == MM else colour)
    c.text(f(0.077, -1.0), "Thickness of one sheet (mm)", pos="center")
