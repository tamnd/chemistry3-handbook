"""S1, Chapter 4, fig:wet-drop-on-top. One drop on a plastic sheet stays on top, one drop on kitchen paper goes in."""

from _s1 import WATER, WATER_EDGE, Art, card, dense, drop, oval, page, spline

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-drop-on-top-drop-in", size=(FULL, 2.0), kind="drawing",
        alt="Two pictures. On a red plastic sheet with dots a drop of water stands like a small round hill. On white kitchen paper there is no hill. There is a flat wet spot in the paper. Over each sheet one more drop falls.")
def drop_on_top_drop_in(c):
    page(c, FULL, 2.0)
    for k, m in enumerate(("plastic", "kitchen paper")):
        x = 0.1 + 6.73 * k
        a = card(c, x, 0.05, x + 6.53, 5.0, m, fill="#FFF6E3")
        a = Art(c, a.at + (0, 0.95))
        a.made(dense([(-2.8, -0.75), (2.8, -0.75), (2.2, 0.75), (-2.2, 0.75)], 0.2), m)
        drop(a, (0, 2.05), 0.24)
        if k == 0:
            a.shape(oval((0.05, -0.02), 0.92, 0.2), "#000000", None, opacity=0.15)
            a.shape(spline([(-0.85, 0.0), (-0.75, 0.42), (-0.3, 0.72), (0.3, 0.72), (0.75, 0.42), (0.85, 0.0), (0, -0.14)]), WATER, WATER_EDGE, 1.3)
            a.stroke([(-0.5, 0.35), (-0.36, 0.5), (-0.15, 0.58)], "#FFFFFF", 2.4)
        else:
            a.shape(spline([(-1.15, 0.0), (-0.75, 0.33), (0.0, 0.38), (0.8, 0.32), (1.2, 0.02), (0.75, -0.36), (-0.05, -0.4), (-0.85, -0.32)]), "#8FB9D3", None, opacity=0.75)
