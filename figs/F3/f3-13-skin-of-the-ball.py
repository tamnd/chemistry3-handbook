"""F3, Chapter 13, fig:con-skin-of-the-ball. A section through the skin of a ball of silicon, with the layers of Azuma and others."""

from _f3_13 import EDGE, OTHER, READ, tint

from chb.figlib import FULL, figure

LAYERS = (("oxide", 0.88, "0.88(12)", 53.4, "53.4(7.7)", OTHER), ("water, bound", 0.28, "0.28(8)", 7.7, "7.7(2.2)", "#2F6FA8"),
          ("carbon compounds", 0.60, "0.60(18)", 16.6, "16.6(5.7)", "#3F4550"))
assert abs(sum(r[1] for r in LAYERS) - 1.76) < 1e-9 and abs(sum(r[3] for r in LAYERS) - 77.7) < 1e-9


@figure("f3-13-skin-of-the-ball", size=(FULL, 2.5), kind="drawing",
        alt="A section through the edge of the ball. Below are rows of silicon atoms. On them lies the oxide, 0.88 nanometres thick, then "
            "bound water of 0.28 and compounds of carbon of 0.60 nanometres. A table beside it gives the thickness and the mass of each layer.")
def skin_of_the_ball(c):
    s, wide, y = 1.75, 4.6, 2.35
    c.polygon([(0, 0), (wide, 0), (wide, y), (0, y)], fill=tint("#475569", 0.85), color="none", width=0)
    a = s * EDGE / 1000
    for i in range(-1, 6):
        for j in range(4):
            for u, v in ((0, 0), (0.5, 0.5), (0.5, 0), (0, 0.5), (0.25, 0.25), (0.75, 0.75), (0.25, 0.75), (0.75, 0.25)):
                px, py = a * (i + u) + 0.15, y - 0.12 - a * (j + v)
                if 0.05 < px < wide - 0.05 and py > 0.06:
                    c.point((px, py), color=READ, r=1.7)
    c.text((5.0, y / 2), "silicon", pos="right", gap=0)
    c.text((9.0, 6.0), "thickness, nm", pos="center")
    c.text((11.9, 6.0), "mass, µg", pos="center")
    h, rows = y, (3.1, 3.85, 4.6)
    for (name, thick, t_text, _, m_text, colour), ty in zip(LAYERS, rows, strict=True):
        c.polygon([(0, h), (wide, h), (wide, h + s * thick), (0, h + s * thick)], fill=tint(colour, 0.55), color=colour, width=0.6)
        c.path([(wide, h + s * thick / 2), (4.95, ty)], color=colour, width=0.6)
        c.text((5.0, ty), name, pos="right", gap=0, color=colour)
        c.text((9.0, ty), t_text, pos="center")
        c.text((11.9, ty), m_text, pos="center")
        h += s * thick
    c.segment((5.0, 5.05), (13.2, 5.05), width=0.5)
    c.text((5.0, 5.4), "the whole skin", pos="right", gap=0)
    c.text((9.0, 5.4), "1.76(23)", pos="center")
    c.text((11.9, 5.4), "77.7(10.0)", pos="center")
