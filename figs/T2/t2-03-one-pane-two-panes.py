"""T2, Chapter 3, fig:cdc-one-pane-two-panes. The temperature from the room to the street, through one pane and through two."""

from _t2_03 import BACK, FULL, GREY, HEAT, MARK, ONE, TWO, WATER, degrees, falls, figure, graph, page, rect, says, words


def window(c, x, parts, widths, temps, y0=1.4, y1=6.3):
    up = lambda v: y0 + 0.3 + 4.1 * v / 20                          # noqa: E731
    at = [x]
    for w in widths:
        at.append(at[-1] + w)
    c.path([(x - 0.5, up(20))] + [(a, up(v)) for a, v in zip(at, temps, strict=True)] + [(at[-1] + 0.5, up(0))], color=HEAT, width=2.0)
    for i, name in enumerate(parts):
        if name == "glass":
            rect(c, at[i], y0, at[i + 1], y1, colour=GREY, fill=WATER, k=0.72, width=0.9, layer=BACK)
    return at, up


@figure("t2-03-one-pane-two-panes", size=(FULL, 2.9), kind="graph",
        alt="Two cuts through a window with 20 degrees inside and 0 degrees outside. With one pane the inner face has 5.2 degrees. With two panes "
            "it has 12.9 degrees, and most of the fall is in the gap and in the air of the room.")
def views(c):
    page(c, FULL, 2.9)
    j1, t1 = falls(ONE, 20, 0)
    j2, t2 = falls(TWO, 20, 0)
    a, up = window(c, 1.5, ("", "glass", ""), (1.6, 0.35, 0.8), t1)
    b, up = window(c, 7.7, ("", "glass", "", "glass", ""), (1.6, 0.35, 1.5, 0.35, 0.8), t2)
    for at, k, t, side in ((a, 1, t1, "left"), (a, 2, t1, "right"), (b, 1, t2, "left"), (b, 2, t2, "right"), (b, 3, t2, "left"), (b, 4, t2, "right")):
        c.circle((at[k], up(t[k])), 0.08, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        down = side == "left" and at is a or (at is b and k == 3)
        words(c, at[k] + (-0.12 if side == "left" else 0.12), up(t[k]) + (-0.35 if down else -0.35 if k == 1 else 0.4), f"{t[k]:.1f}", pos=side)
    for x, j, name in ((2.75, j1, "one pane"), (10.0, j2, "two panes")):
        words(c, x, 6.8, name)
        words(c, x, 0.9, f"{j:.0f} W/m²", colour=HEAT)
    words(c, 1.0, up(20) + 0.35, "20 °C", pos="right")
    words(c, 7.2, up(20) + 0.35, "20 °C", pos="right")
    words(c, a[-1] + 0.6, up(0), "0 °C", pos="right")
    words(c, b[-1] + 0.55, up(0), "0 °C", pos="right")
    words(c, (b[2] + b[3]) / 2, 6.05, "gap", colour=WATER)
    says(c, 13.2, 0.25, "computed")
