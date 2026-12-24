"""I2, Chapter 4, fig:cfs-balance. Two weights at the arm 3 and three weights at the arm 2 keep a beam level."""

from _i2_04 import AIMS, BETWEEN, page, tint

from chb.figlib import FULL, figure


@figure("i2-04-why-the-mean-stays", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A level beam on a wedge. Two equal weights hang three marks to the right of the wedge, and three equal weights hang two marks to the left. Two times three is three times two.")
def why_the_mean_stays(c):
    page(c, FULL, 1.85)
    x0, y, u = 6.7, 3.3, 1.35
    c.segment((x0 - 3.6 * u, y), (x0 + 3.6 * u, y), width=2.6)
    c.polygon([(x0, y - 0.05), (x0 - 0.35, y - 0.75), (x0 + 0.35, y - 0.75)], fill="#CBD5E1", width=1.0)
    for k in range(-3, 4):
        c.tick((x0 + k * u, y), (0, 1))
        c.text((x0 + k * u, y + 0.35), str(abs(k)), gap=0, color="muted")
    assert 2 * 3 == 3 * 2
    for k, n, hue, words in ((3, 2, AIMS, "two weights, arm 3"), (-2, 3, BETWEEN, "three weights, arm 2")):
        x = x0 + k * u
        c.segment((x, y), (x, y - 0.55), width=1.0)
        for i in range(n):
            top = y - 0.55 - 0.55 * i
            c.rounded_rect(x - 0.45, top - 0.5, x + 0.45, top, 0.06, fill=tint(hue, 0.6), color=hue, width=1.0)
        c.text((x, 0.45), r"\strut " + words, gap=0, color=hue)
