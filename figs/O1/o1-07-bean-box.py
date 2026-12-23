"""O1, Chapter 7, fig:hil-bean-box. The box of the home lab from the side: a step of 2 cm, a low roof of 1 cm and a high one of 2 cm."""

from _o1_07 import HIGH, HILL, LOW, page, tint

from chb.figlib import FULL, figure

SCALE = 0.42                                                 # cm in the drawing for each cm of the box, 30 cm long
STEP, LOWER, UPPER = 2, 1, 2


@figure("o1-07-bean-box", size=(FULL, 2.4), kind="drawing",
        alt="A shoe box from the side, cut open. A step 2 centimetres high covers the left two thirds. In its middle stands a low roof of 1 centimetre, at its end a roof of 2 "
            "centimetres whose right side goes down to the floor. Left of the low roof is the near hollow, between the roofs the start with beans, at the right the far hollow.")
def box(c):
    page(c, FULL, 2.4)
    x0, y0 = 0.35, 1.0

    def at(x, y):
        return x0 + SCALE * x, y0 + 0.66 * y                 # heights are drawn larger, so that the roofs are seen

    c.polygon([at(0, 0), at(20, 0), at(20, STEP), at(0, STEP)], color="#A16207", width=0.6, fill=tint("#A16207", 0.75))
    for x in (0.45, 0.9, 1.35):
        c.segment(at(0, x + 0.05), at(20, x + 0.05), color="#A16207", width=0.3)
    c.path([at(8.6, STEP), at(10, STEP + LOWER), at(11.4, STEP)], color=LOW, width=2.0)
    c.path([at(17.4, STEP), at(20, STEP + UPPER), at(23.4, 0)], color=HIGH, width=2.0)
    c.path([at(0, 8), at(0, 0), at(30, 0), at(30, 8)], color="ink", width=1.6)
    for x, y in ((12.4, 0), (13.4, 0), (14.4, 0), (15.4, 0), (16.4, 0), (12.9, 1), (13.9, 1), (14.9, 1), (15.9, 1)):
        c.circle((at(x, 0)[0], at(0, STEP)[1] + 0.19 + 0.34 * y), 0.18, color="#854D0E", width=0.7, fill="#FDE9B8")
    c.text(at(10, STEP + LOWER), "low roof, 1 cm", pos="above", gap=5, color=LOW)
    c.text(at(20, STEP + UPPER), "high roof, 2 cm", pos="above", gap=5, color=HIGH)
    for x, t in ((4.3, "near hollow"), (14.4, "start"), (26.7, "far hollow")):
        c.text((at(x, 0)[0], 0.5), t, pos="center", color=HILL)
    c.arrow(at(25.2, 0), at(25.2, STEP + UPPER), color="ink", width=0.7, both=True)
    c.segment(at(20.2, STEP + UPPER), at(25.6, STEP + UPPER), color="muted", width=0.5, dash="dashed")
    c.text(at(25.2, 2), "4 cm", pos="right", gap=3)
    c.arrow(at(2.6, 0), at(2.6, STEP), color="ink", width=0.7, both=True)
    c.text(at(2.8, 1.02), "2 cm", pos="right", gap=2)
