"""T3, Chapter 3, fig:cta-wrong-byproduct. The same salt in the bin and in a sack."""

from _t3 import GONE, GREY, MASS, page, says, square, tint, words

from chb.figlib import figure


@figure("t3-03-error-byproduct-is-waste", size=(5.3, 2.8), kind="drawing",
        alt="Left a bin with ten hatched squares, one for each 0.1 kilogram and a little more of the calcium chloride that comes with a kilogram of soda. E is 1.05. Right the same squares without hatching in a sack with a price tag. E is 0, if the whole sack is sold.")
def sack(c):
    page(c, 5.3, 2.8)
    a = 0.42
    for x, colour, hatch in ((3.4, GONE, True), (9.8, MASS, False)):
        for i in range(11):
            square(c, x - 2 * a + (i % 4) * a, 2.35 + (i // 4) * a, a, colour, 0.5 if i == 10 else 1.0, hatch)
    c.path([(2.2, 4.6), (2.45, 2.25), (4.35, 2.25), (4.6, 4.6)], color="ink", width=1.4)
    c.segment((2.0, 4.6), (4.8, 4.6), width=1.4)
    c.path([(8.9, 4.35), (8.65, 3.3), (8.75, 2.25), (10.85, 2.25), (10.95, 3.3), (10.7, 4.35)], color="ink", width=1.4)
    c.path([(8.9, 4.35), (9.35, 4.75), (10.25, 4.75), (10.7, 4.35), (8.9, 4.35)], color="ink", width=1.4, fill=tint(GREY, 0.85))
    c.segment((10.95, 3.6), (11.5, 3.9), color=GREY, width=0.8)
    c.polygon([(11.5, 3.6), (12.8, 3.6), (12.8, 4.2), (11.5, 4.2)], fill="white", color=GREY, width=0.8)
    words(c, 12.15, 3.9, "price")
    words(c, 3.4, 5.5, "nobody takes it", colour=GONE)
    words(c, 9.8, 5.5, "a town buys all of it", colour=MASS)
    words(c, 3.4, 1.7, "E = 1.05")
    words(c, 9.8, 1.7, "E = 0, and the report must say why")
    says(c, 13.2, 0.4, "computed for 1 kg of soda")
