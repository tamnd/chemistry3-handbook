"""O2, Chapter 14, fig:ser-moment. One hill of 132 kJ/mol without the enzyme, and four low hills with it."""

from _o2_14 import CENTRE, ENZYME, OUT, math, np, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.15
RT = 8.314462618e-3 * 298.15
HALF = 500 * 3.156e7                                    # seconds
PASS = RT * math.log(1.380649e-23 * 298.15 / 6.62607015e-34 * HALF / math.log(2))
BAND = (PASS - RT * math.log(1e10), PASS - RT * math.log(1e9))
END = -12                                                # between 8 and 16 below the start
LOW = [0, 78, 58, 76, 40, 79, 60, 77, END]


def wave(points):
    """A road through hills and valleys: half waves between the points."""
    x, y = [], []
    n = len(points) - 1
    for k, (a, b) in enumerate(zip(points, points[1:], strict=False)):
        t = np.linspace(0, 1, 30, endpoint=False)
        x.append((k + t) / n)
        y.append(a + (b - a) * (1 - np.cos(np.pi * t)) / 2)
    return np.append(np.concatenate(x), 1.0), np.append(np.concatenate(y), points[-1])


@figure("o2-14-centuries-to-a-moment", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A diagram of energy. A high brown hill of 132 kJ per mol leads from the start to an end a little lower. Between the same start and the same end a violet road goes over four low "
            "hills whose tops lie in a pale band from 75 to 81 kJ per mol.")
def two_roads(c):
    page(c, FULL, H)
    assert (round(PASS), round(BAND[0]), round(BAND[1])) == (132, 75, 81)
    x0, x1, y0, s = 2.9, 10.6, 1.45, 5.3 / 140

    def spot(x, y):
        return np.stack([x0 + (x1 - x0) * np.asarray(x), y0 + s * np.asarray(y)], axis=-1)

    c.polygon([spot(-0.1, BAND[0]), spot(1.06, BAND[0]), spot(1.06, BAND[1]), spot(-0.1, BAND[1])], fill=tint(ENZYME, 0.82), color=None, layer=FILL)
    c.path([(1.5, 0.75), (1.5, 7.3)], color="ink", width=1.0, arrow="->")
    words(c, 1.7, 7.5, "energy in kJ/mol", pos="right")
    for v in (0, 50, 100):
        c.path([(1.4, spot(0, v)[1]), (1.5, spot(0, v)[1])], color="ink", width=0.9)
        words(c, 1.3, spot(0, v)[1], str(v), pos="left")
    x, y = wave([0, PASS, END])
    c.path(np.vstack([[spot(-0.1, 0)], spot(x, y), [spot(1.08, END)]]), color=OUT, width=1.8)
    x, y = wave(LOW)
    c.path(spot(x, y), color=ENZYME, width=1.8)
    words(c, spot(0.5, PASS)[0] + 0.1, spot(0.5, PASS)[1] + 0.3, "132, without the enzyme", OUT)
    words(c, 11.35, spot(0, 78)[1], "75 to 81", ENZYME, "right")
    words(c, 11.35, spot(0, 78)[1] - 0.45, "with it", ENZYME, "right")
    words(c, 1.75, 1.05, "chain and water", CENTRE, "right")
    words(c, 11.45, spot(0, END)[1] - 0.05, "8 to 16", CENTRE, "right")
    words(c, 11.45, spot(0, END)[1] - 0.45, "lower", CENTRE, "right")
