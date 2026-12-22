"""F2, Chapter 3, fig:eha-problem-from-above. A hood from above, for the problem that asks for the view from the side."""

from _f2_03 import GLASS, LIQUID, SKIN, STEEL

from chb.figlib import WIDE, figure, tint


@figure("f2-03-problem-from-above", size=(WIDE, 2.5), kind="drawing",
        alt="A hood seen from above. At the bottom a person stands with both hands in the opening. A beaker stands right behind the opening, much nearer than a dashed line at 15 "
            "centimetres. A wide box stands at the back wall and takes nearly the whole width. An arrow beside the hood says: look from here.")
def above(c):
    c.view(0, 10.7, 0, 6.3)
    x0, x1, y0, y1 = 1.6, 8.0, 1.9, 5.9
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GLASS, 0.93), color=None)
    c.path([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], width=1.8)
    c.segment((x0, y0), (x1, y0), color=GLASS, width=2.4)
    c.segment((x0, y0 + 0.9), (x1, y0 + 0.9), color=STEEL, width=0.9, dash="dashed")
    c.text((x1 - 0.1, y0 + 0.9), "15 cm", pos="above left", gap=2)
    c.polygon([(x0 + 0.4, y1 - 1.35), (x1 - 0.5, y1 - 1.35), (x1 - 0.5, y1 - 0.15), (x0 + 0.4, y1 - 0.15)], fill=tint(STEEL, 0.55), width=1.0)
    c.text(((x0 + x1) / 2, y1 - 0.75), "box, 40 cm high", gap=0)
    c.circle((4.5, y0 + 0.42), 0.3, fill=tint(LIQUID, 0.5), width=1.0)
    c.path([(4.85, y0 + 0.42), (5.5, y0 + 0.42)], width=0.6, color="muted")
    c.text((5.5, y0 + 0.42), "beaker", pos="right", gap=2)
    # the person: shoulders, arms and head
    for s in (-1, 1):
        c.polygon([(4.5 + s * 1.0, 0.95), (4.5 + s * 0.62, 0.95), (4.5 + s * 0.42, 2.15), (4.5 + s * 0.64, 2.2)], fill="white", width=0.9)
        c.circle((4.5 + s * 0.52, 2.25), 0.17, fill=tint(SKIN, 0.4), width=0.7)
    c.polygon([(4.5 + 1.15 * u, 0.75 + 0.42 * v) for u, v in ((-1, 0), (-0.8, 0.8), (0, 1), (0.8, 0.8), (1, 0), (0.8, -0.8), (0, -1), (-0.8, -0.8))], fill="white", width=1.0)
    c.circle((4.5, 0.85), 0.42, fill=tint(STEEL, 0.35), width=0.9)
    c.path([(10.2, 3.6), (8.6, 3.6)], color=LIQUID, width=1.6, arrow="->")
    c.text((9.45, 4.3), "look from", gap=0, color=LIQUID)
    c.text((9.45, 3.95), "this side", gap=0, color=LIQUID)
