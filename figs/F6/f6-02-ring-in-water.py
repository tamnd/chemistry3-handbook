"""F6, Chapter 2, fig:alc-ring-in-water. The short form of the test: the scale at zero with the glass on it, then the ring in the
water. The numbers are those of the worked example of the ring."""

from _f6_02 import FULL, GREY, WOOD, figure, glass, page, ring, say, scale


@figure("f6-02-ring-in-water", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two pictures. Left a glass of water stands on a scale, which shows 0.00 grams. Right a ring hangs from a thread in the water of the same glass and touches neither wall nor floor. "
            "The water stands a little higher, and the scale shows 0.40 grams: the mass of the water whose place the ring has taken.")
def test(c):
    page(c, FULL, 2.5)
    for x, words, level in ((3.0, "0.00 g", 1.75), (10.3, "0.40 g", 1.9)):
        top = scale(c, x, 0.75, words)
        glass(c, x, top + 0.07, 2.2, 2.7, level)
    c.segment((10.3, 5.6), (10.3, 3.0), color=GREY, width=1.0)
    c.segment((8.9, 5.65), (11.7, 5.65), color=WOOD, width=3.2)
    ring(c, 10.3, 2.68, 0.42)
    say(c, 3.0, 0.3, "first: set the scale to zero")
    say(c, 10.3, 0.3, "then: hang the ring in the water")
    say(c, 6.65, 5.0, ["a thread holds", "the ring"], color=GREY)
    c.segment((7.75, 4.8), (10.2, 4.6), color=GREY, width=0.7)
    say(c, 6.65, 3.2, ["it touches", "nothing"], color=GREY)
    c.segment((7.45, 3.0), (9.75, 2.6), color=GREY, width=0.7)
