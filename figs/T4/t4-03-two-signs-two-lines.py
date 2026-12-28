"""T4, Chapter 3, Section 2. The standard Gibbs energy of reforming and of the shift against the temperature, as straight lines."""

from _t4_03 import FULL, GREY, REFORM, SHIFT, curve, figure, gibbs, mark, page, plot, says, tint, turning, words, BACK

H = 3.0


@figure("t4-03-two-signs-two-lines", size=(FULL, H), kind="graph",
        alt="A graph of the standard Gibbs energy in kilojoules per mole against the temperature from 25 to 1000 degrees Celsius. The line of reforming falls from plus 142 to minus 67 and crosses zero at 687 degrees. The line of the shift rises slowly from minus 29 to plus 12 and crosses zero at 705 degrees.")
def way(c):
    page(c, FULL, H)
    box = (1.3, 1.2, 9.6, 6.6)
    at = plot(c, box, (0, 1000), (-100, 150), (0, 200, 400, 600, 800, 1000), (-100, -50, 0, 50, 100, 150), "temperature, °C", "ΔG°, kJ for one mole", grid=True)
    c.path([at(0, -100), at(1000, -100), at(1000, 0), at(0, 0)], closed=True, color=None, fill=tint(SHIFT, 0.93), layer=BACK)
    c.segment(at(0, 0), at(1000, 0), width=1.0, color=GREY)
    assert [round(gibbs("reforming", t)) for t in (25, 1000)] == [142, -67] and [round(gibbs("shift", t)) for t in (25, 1000)] == [-29, 12]
    curve(c, at, lambda t: gibbs("reforming", t), 25, 1000, REFORM, width=2.0)
    curve(c, at, lambda t: gibbs("shift", t), 25, 1000, SHIFT, width=2.0)
    for name, colour, dx, dy, side in (("reforming", REFORM, -0.15, -0.35, "left"), ("shift", SHIFT, 0.12, 0.38, "right")):
        t = turning(name) - 273.15
        p = at(t, 0)
        mark(c, *p, colour)
        words(c, p[0] + dx, p[1] + dy, f"{t:.0f} °C", pos=side, colour=colour)
    words(c, 9.75, at(0, -62)[1], ["reforming:", "CH₄ + H₂O to", "CO + 3 H₂"], pos="right", colour=REFORM)
    words(c, 9.75, at(0, 30)[1], ["shift:", "CO + H₂O to", "CO₂ + H₂"], pos="right", colour=SHIFT)
    words(c, at(60, 0)[0], at(0, -80)[1], "below the line: products win", pos="right", colour=GREY)
    says(c, 13.3, 7.2, "computed from two numbers at 25 °C")
