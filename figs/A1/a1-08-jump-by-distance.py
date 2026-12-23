"""A1, Chapter 8, fig:rdx-jump. Four distances between the two pairs and the jump of each. The still twin of
interactive/jump-by-distance."""

from _a1_08 import ANALYTE, INDICATOR, STRUT, TITRANT, W, curve, page, volts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.35
FAR = (0.93, 0.60, 0.40, 0.30)
LEAP = [volts(50.1, 50, 0, d) - volts(49.9, 50, 0, d) for d in FAR]
assert [f"{x:.2f}" for x in LEAP] == ["0.61", "0.28", "0.08", "0.02"], LEAP


@figure("a1-08-jump-by-distance", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four curves of the potential against the volume. The pairs lie 0.93, 0.60, 0.40 and 0.30 volts apart, and the jumps at the end are 0.61, 0.28, "
            "0.08 and 0.02 volts. The first curve has a high cliff, and the last one only a slope.")
def jump(c):
    page(c, FULL, H)
    left, wide, room = 1.15, 2.75, 0.28
    for k, (d, leap) in enumerate(zip(FAR, LEAP, strict=True)):
        x = left + k * (wide + room)
        f = ph.Frame(c, (0, 100), (-0.2, 1.1), box=(x, 1.65, x + wide, 5.15))
        f.axes("", "", "", "", xticks=(0, 50), yticks=(0, 0.5, 1.0), yticklabels=["0", "0.5", "1.0"] if k == 0 else ["", "", ""], over=(0.0, 0.2))
        c.segment(f(0, 0), f(100, 0), color=ANALYTE, width=1.1, dash="dashed")
        c.segment(f(0, d), f(100, d), color=TITRANT, width=1.1, dash="dashed")
        f.curve(curve(50, 0, d, 100, 0.3), color="ink", width=1.7)
        c.segment(f(50, volts(49.9, 50, 0, d)), f(50, volts(50.1, 50, 0, d)), color=INDICATOR, width=3.6)
        c.text((x + wide / 2, 0.75), STRUT + f"{d:.2f} V apart")
        c.text((x + wide / 2, 0.28), STRUT + f"jump {leap:.2f} V", color=INDICATOR)
    c.text((0.2, 5.65), STRUT + "potential above the pair in the flask, V", pos="right")
    c.text((W - 0.2, 5.65), STRUT + "volume, mL", pos="left", color="mutedtext")
