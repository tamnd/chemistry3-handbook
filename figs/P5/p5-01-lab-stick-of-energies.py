"""P5, Chapter 1, fig:wlt-lab-stick-of-energies. The strip of the lab, and one part of it enlarged."""

from _p5_01 import BACK, FULL, GREY, WRONG, figure, math, page, say, tint

H = 2.8
NAMES = ("0.1", "1", "10", "100", "1000", "$10^4$", "$10^5$", "$10^6$")
SMALL = ((2, 1.2), (3, 1.9), (5, 2.8))


@figure("p5-01-lab-stick-of-energies", size=(FULL, H), kind="drawing",
        alt="Above, a strip with a line of 28 centimetres in seven parts and eight numbers from 0.1 to a million. Below, the part from 10 to 100 enlarged: small marks stand 1.2, 1.9 and 2.8 centimetres after its start and belong to 20, 30 and 50. The whole part is 4 centimetres long.")
def draw(c):
    page(c, FULL, H)
    assert all(abs(4 * math.log10(v) - cm) < 0.05 for v, cm in SMALL)

    def x(cm):
        return 0.55 + 12.5 * cm / 28
    c.polygon([(0.1, 4.6), (13.4, 4.6), (13.4, 6.5), (0.1, 6.5)], color=GREY, width=0.8, fill="white", layer=BACK)
    c.segment((x(0), 5.6), (x(28), 5.6), width=1.4)
    for k, words in enumerate(NAMES):
        c.segment((x(4 * k), 5.42), (x(4 * k), 5.85), width=1.2)
        say(c, x(4 * k), 5.05, words, pos="center")
        for v, _ in SMALL:
            if k < 7:
                c.segment((x(4 * (k + math.log10(v))), 5.6), (x(4 * (k + math.log10(v))), 5.75), width=0.8)
    say(c, 13.4, 6.8, r"$\text{cm}^{-1}$", pos="left", color="mutedtext")
    say(c, 0.1, 6.8, "28 cm in seven parts", color="mutedtext")

    def z(cm):
        return 1.5 + 2.65 * cm
    c.polygon([(x(8), 4.55), (x(12), 4.55), (z(4) + 0.6, 3.3), (z(0) - 0.6, 3.3)], color=tint(GREY, 0.8), width=0.4, fill=tint(GREY, 0.92), layer=BACK)
    c.polygon([(z(0) - 0.6, 0.3), (z(4) + 0.6, 0.3), (z(4) + 0.6, 3.3), (z(0) - 0.6, 3.3)], color=GREY, width=0.8, fill="white", layer=BACK)
    c.segment((z(0) - 0.6, 1.5), (z(4) + 0.6, 1.5), width=1.4)
    for v, cm, tall in ((10, 0, 0.6), *((10 * v, cm, 0.35) for v, cm in SMALL), (100, 4, 0.6)):
        c.segment((z(cm), 1.5), (z(cm), 1.5 + tall), width=1.3)
        say(c, z(cm), 1.05, f"{v}", pos="center")
    for row, (_, cm) in enumerate(SMALL):
        y = 2.05 + 0.35 * row
        c.arrow((z(0), y), (z(cm), y), color=WRONG, width=0.9)
        say(c, z(cm) + 0.12, y, f"{cm} cm", color=WRONG, size="footnotesize")
    say(c, z(2), 0.58, "one part, 4 cm", pos="center", color="mutedtext", size="footnotesize")
