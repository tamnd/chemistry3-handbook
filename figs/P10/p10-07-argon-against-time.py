"""P10, Chapter 7, section 6. The argon of a lava against its age, clean and with a little air."""

import math

from _p10_07 import ARGON, CAPTURE, page, plot, says, words

from chb.figlib import FULL, figure

H = 3.3
MEAN = 1248 / math.log(2)
AIR = 1e-4


def argon(t):
    """Atoms of argon-40 for each atom of potassium-40 after t million years."""
    return 0.107 * (math.exp(t / MEAN) - 1)


assert abs(argon(64.4) - 0.0039) < 5e-5 and abs(MEAN * math.log(1 + AIR / 0.107) - 1.68) < 0.01


@figure("p10-07-argon-against-time", size=(FULL, H), kind="graph",
        alt="Argon-40 for each potassium-40 against the age, both on powers of ten from ten thousand years to 4.5 thousand million. The clean lava gives a straight line that bends up at the end. The lava with a little argon from the air starts level at one ten-thousandth and joins the line beyond a hundred million years. A dot marks 64 million years and 0.0039.")
def draw(c):
    page(c, FULL, H)
    names = {4: "10 thousand", 6: "1 million", 8: "100 million"}
    at = plot(c, (1.9, 1.35, 12.9, 7.3), (4, 9.8), (-7, 0.4), (4, 6, 8), (-6, -4, -2, 0), "age, in years", "argon-40 for each potassium-40", grid=True, tick=names.get, ytick=lambda k: "1" if k == 0 else rf"$10^{{{k}}}$", drop=0.85)
    ts = [4 + i * (9.653 - 4) / 160 for i in range(161)]
    c.path([at(t, math.log10(argon(10 ** (t - 6)) + AIR)) for t in ts], color=ARGON, width=2.0, dash="dashed")
    c.path([at(t, math.log10(argon(10 ** (t - 6)))) for t in ts], color=CAPTURE, width=2.0)
    x, y = at(math.log10(64e6), math.log10(0.0039))
    c.circle((x, y), 0.1, fill="#ffffff", color="ink", width=1.4, layer=4)
    words(c, x - 0.2, y + 0.55, ["64 million", "years"], pos="left")
    words(c, *at(5.15, -3.5), "with a little air", colour=ARGON)
    words(c, *at(6.55, -5.55), "only from decay", colour=CAPTURE)
    says(c, 13.35, 0.2, "model")
