"""E2, Chapter 6: what a doubling of CO2 gives, without and with feedback, in five answers."""

from _e2_06 import BACK, COMPUTED, FINE, FULL, GREY, STUFF, Plot, figure, page, words

H = 3.2


@figure("e2-06-without-and-with-feedback", size=(FULL, H), kind="graph",
        alt="Five rows against the warming from 0 to 7 degrees. Nothing else changes: a dot at 1.0. Arrhenius 1896: a thick bar from 5 to 6. Plass 1956: a dot at 3.6. Manabe and Wetherald 1967: a dot near 2. The group of 2020: a thick line from 2.6 to 3.9 on a thin line from 2.3 to 4.5.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (5.0, 1.25, 13.1, 7.8), (0, 7), (0, 5.6))
    p.axes(range(8), xlabel="warming for twice as much CO₂, in degrees", left=False)
    for v in range(1, 8):
        c.segment(p.at(v, 0), p.at(v, 5.6), color="#D5D8DD", width=0.5, layer=BACK)
    c.segment(p.at(0, 0), p.at(0, 5.6), width=0.8)
    for k, (a, b) in enumerate((("nothing else changes", "a sum"), ("Arrhenius 1896", "water, by hand"), ("Plass 1956", "one sum of the light"), ("Manabe and Wetherald 1967", "water, a computer"), ("Sherwood and 24 others 2020", "all that was known"))):
        y = 5.0 - k * 1.05 - (0.2 if k else 0)
        words(c, 0.15, p.at(0, y)[1] + 0.22, a, pos="right")
        words(c, 0.15, p.at(0, y)[1] - 0.28, b, GREY, pos="right", size=FINE)
    c.segment((0.15, p.at(0, 4.38)[1]), (13.1, p.at(0, 4.38)[1]), color="muted", width=0.6)
    at = lambda k: 5.0 - k * 1.05 - (0.2 if k else 0)
    p.dots([1.0], [at(0)], 4.0, COMPUTED)
    p.text(1.2, at(0), "1.0", COMPUTED, pos="right")
    c.segment(p.at(5, at(1)), p.at(6, at(1)), color=STUFF, width=5.0)
    p.text(6.15, at(1), "5 to 6", STUFF, pos="right")
    p.dots([3.6], [at(2)], 4.0, STUFF)
    p.text(3.8, at(2), "3.6", STUFF, pos="right")
    p.dots([2.0], [at(3)], 4.0, STUFF)
    p.text(2.2, at(3), "about 2", STUFF, pos="right")
    c.segment(p.at(2.3, at(4)), p.at(4.5, at(4)), color=STUFF, width=1.4)
    c.segment(p.at(2.6, at(4)), p.at(3.9, at(4)), color=STUFF, width=5.0)
    p.text(4.65, at(4), "2.6 to 3.9", STUFF, pos="right")
