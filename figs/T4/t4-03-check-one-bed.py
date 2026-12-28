"""T4, Chapter 3, check of Section 3. What one bed leaves of the carbon monoxide, against its last temperature."""

from _t4_03 import FULL, GREY, SHIFT, TUBE, bed, curve, dry, figure, page, plot, says, words

H = 2.7


@figure("t4-03-check-one-bed", size=(FULL, H), kind="graph",
        alt="A graph of the carbon monoxide in the dry gas after a bed at equilibrium, in percent, against the temperature at the end of the bed from 200 to 500 degrees Celsius. The curve rises from 0.2 percent at 200 degrees through 0.5 at 250, 1.0 at 300, 1.8 at 350, 2.8 at 400 and 4.0 at 450 to 5.4 percent at 500 degrees. A dashed line marks the 13.2 percent of the gas that comes in.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 11.2, 5.8), (200, 500), (0, 16), (200, 250, 300, 350, 400, 450, 500), (0, 4, 8, 12, 16), "temperature at the end of the bed, °C", "CO that is left, percent of the dry gas", grid=True)
    c.segment(at(200, dry(TUBE, "CO")), at(500, dry(TUBE, "CO")), color=GREY, dash="dashed", width=1.2)
    words(c, 11.35, at(0, dry(TUBE, "CO"))[1], "comes in", pos="right", colour=GREY)
    curve(c, at, lambda t: dry(bed(TUBE, t), "CO"), 200, 500, SHIFT, width=2.0)
    words(c, 11.35, at(0, dry(bed(TUBE, 500), "CO"))[1], "is left", pos="right", colour=SHIFT)
    says(c, 13.3, 6.35, "model: the gas of the tube, equilibrium")
