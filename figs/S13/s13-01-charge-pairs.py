"""S13, Chapter 1, fig:ray-charge-pairs. The pull of a plus and a minus at one, two and three steps: 1, 1/4 and 1/9.
The still picture of interactive/charge-pairs."""

from _s13_01 import WIDE, electron, figure, page, proton

STEP, LONG = 2.2, 1.9


@figure("s13-01-charge-pairs", size=(WIDE, 2.1), kind="drawing",
        alt="Three rows. In each a plus stands at the left and a minus at one, two or three steps to the right. An arrow over the "
            "minus points to the plus. Its length is 1 in the first row, one quarter in the second and one ninth in the third.")
def distances(c):
    page(c, WIDE, 2.1)
    x0 = 1.0
    for n, words in ((1, "1"), (2, r"\frac{1}{4}"), (3, r"\frac{1}{9}")):
        y = 4.45 - 1.45 * (n - 1)
        x = x0 + n * STEP
        for k in range(4):
            c.segment((x0 + k * STEP, y - 0.5), (x0 + k * STEP, y - 0.38), color="muted", width=0.7)
        c.segment((x0, y - 0.44), (x0 + 3 * STEP, y - 0.44), color="muted", width=0.6)
        proton(c, x0, y, 0.26)
        electron(c, x, y, 0.26)
        w = LONG / n ** 2
        tip = min(0.2, w)
        c.path([(x, y + 0.42), (x, y + 0.54), (x - w + tip, y + 0.54), (x - w + tip, y + 0.6), (x - w, y + 0.48), (x - w + tip, y + 0.36),
                (x - w + tip, y + 0.42)], closed=True, color="ink", width=0.4, fill="ink")
        c.label((9.2, y), words, pos="center", size="large")
    c.text((9.2, 5.1), "pull", pos="center")
    c.text((x0 + 1.5 * STEP, 0.3), "distance in steps", pos="center")
    for k in range(4):
        c.text((x0 + k * STEP, 0.82), str(k), pos="center")
