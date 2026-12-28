"""T6, Chapter 12, Section 12.2. Oxygen from the middle of a bubble into the water."""

# names
from _t6 import A, GREY, LINE, curve, page, plot, rect, says, tint, words
from _t6_12 import SKIN, liquid

from chb.figlib import FULL, figure
# end

H = 2.85


@figure("t6-12-edge-of-a-bubble", size=(FULL, H), kind="graph",
        alt="Two graphs of the concentration of oxygen across the skin of a bubble. On the left, on one scale, the gas stands at 8.3 moles for each cubic metre and the water beside it close to zero. On the right the water enlarged about thirty times: it starts at 0.26 at the skin, falls in a straight line through the film and stays level in the bulk.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.0, 1.35, 4.7, 5.9), (0, 10), (0, 10), (), (0, 5, 8.3), ylabel=r"mol/m³")
    liquid(c, at(5, 0)[0], 1.35, 4.7, 5.9)
    c.segment(at(5, 0), at(5, 10), color=SKIN, width=1.6)
    c.path([at(0, 8.3), at(5, 8.3)], color=A, width=2.4)
    c.path([at(5, 0.26), at(10, 0.26)], color=A, width=2.4)
    words(c, at(2.5, 0)[0], 5.55, "gas")
    words(c, at(7.5, 0)[0], 5.55, "water")
    words(c, at(7.5, 0)[0], 2.6, ["only 0.26", "fits in"])
    words(c, 2.85, 0.85, "both on one scale")
    # the water enlarged
    at = plot(c, (6.6, 1.35, 13.0, 5.9), (-6, 50), (0, 0.3), (0, 20, 40), (0, 0.1, 0.2, 0.26), xlabel="way into the water, µm", ylabel=r"mol/m³")
    x0, x1 = at(0, 0)[0], at(20, 0)[0]
    liquid(c, x1, 1.35, 13.0, 5.9)
    rect(c, x0, 1.35, x1, 5.9, colour=None, width=0, fill=tint(A, 0.9))
    c.segment((x0, 1.35), (x0, 5.9), color=SKIN, width=1.6)
    c.path([at(0, 0.26), at(20, 0.1), at(50, 0.1)], color=A, width=2.4)
    words(c, (x0 + x1) / 2, 5.55, "film")
    words(c, (x1 + 13.0) / 2, 5.55, "bulk")
    words(c, x0 + 0.15, at(0, 0.272)[1], r"$c_\mathrm{s}$", pos="right")
    words(c, at(42, 0)[0], at(0, 0.115)[1], r"$c_\mathrm{b}$")
    words(c, at(24, 0)[0], at(0, 0.2)[1], ["a slope only", "in the film"], pos="right")
    c.segment((4.8, 1.47), (6.3, 1.9), color=GREY, width=0.8, dash="dashed")
    words(c, 5.5, 2.35, ["enlarged"], colour="mutedtext")
    says(c, 13.35, 0.2, "model of air at 25 °C; the film and the bulk are invented")
