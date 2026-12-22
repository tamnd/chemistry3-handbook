"""F2, Chapter 3, fig:eha-sash-up-sash-down. The hood of the example at three heights of the sash; the fan moves the same air each time."""

from _f2_03 import LIQUID, STEEL, air, hood

from chb.figlib import FULL, figure

FLOW, WIDTH = 1.5 * 0.45 * 0.51, 1.5
ROWS = [(0.45, 0.51), (0.30, 0.76), (0.15, 1.53)]
for h, v in ROWS:
    assert abs(FLOW / (WIDTH * h) - v) < 0.006
UNIT = 0.45 / 1.7


@figure("f2-03-sash-up-sash-down", size=(FULL, 2.5), kind="drawing",
        alt="Three hoods in section with the sash at 45 cm, 30 cm and 15 cm above the floor. Arrows in the opening are longest at the smallest opening. The face speeds are "
            "0.51, 0.76 and 1.53 metres in a second. The flow is 0.34 cubic metres in a second in all three.")
def sashes(c):
    c.view(0, 13.4, 0, 6.3)
    s = 0.86
    for i, (h, v) in enumerate(ROWS):
        at = (1.6 + 4.4 * i, 1.45)
        u = h / UNIT
        hood(c, at, s, sash=u, duct=0.55)
        n = max(1, round(h / 0.15))
        for k in range(n):
            y = u * (k + 0.5) / n
            air(c, at, s, [(-0.35 - 0.75 * v, y), (-0.18, y)], width=1.1)
        air(c, at, s, [(1.9, 0.24), (2.2, 0.2), (2.5, 0.18), (2.9, 0.5), (2.92, 2.4), (2.75, 4.2), (2.6, 4.95)], width=0.8)
        x = at[0] + 0.42 * s
        c.segment((x, at[1] + 0.05), (x, at[1] + u * s), color=STEEL, width=0.8, arrow="<->")
        c.text((x, at[1] + max(0.5 * u * s, 0.3)), f"{100 * h:.0f} cm", pos="right", gap=3, size="small")
        c.text((at[0] + 1.35, 0.95), f"{v:.2f} m/s", pos="below", gap=2, color=LIQUID)
