"""I1, Chapter 10, the opening and Section 2: tubes of liquid sulfur a moment after they were turned upside down."""

import math

from _i1_10 import MARK, ORANGE, RED, YELLOW, page, say, tube, turned, viscosity
from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

RHO, G, D, SIGMA = 1760.0, 9.81, 0.010, 0.05            # kg/m3, m/s2, the inner width of the tube in m, N/m (two rounded values of ours)
FINGER = 0.69                                         # the width of the gas in the tube, so that its rise and the film that falls match


def climb(eta):
    """How fast a long bubble of gas climbs through the liquid that hangs in a closed tube, in mm/s (Wallis, printed in Viana 2003)."""
    eo, r = RHO * G * D ** 2 / SIGMA, RHO * math.sqrt(G * D ** 3) / eta
    assert r < 18                                     # so the constant m of the rule is 25
    return 1000 * math.sqrt(G * D) * 0.345 * (1 - math.exp(-0.01 * r / 0.345)) * (1 - math.exp((3.37 - eo) / 25))


ETA = dict(viscosity())
SLOW, FAST = climb(ETA[187.8]), climb(ETA[171.1])
assert abs(SLOW - 0.13) < 0.005 and abs(FAST - 0.27) < 0.01      # "about a tenth of a millimetre in a second"


def hanging(c, x, y, colour, thick, up, length=4.2, r=0.42):
    """The upper end of a tube with a stiff liquid in it. The gas has climbed `up` into the middle, and the liquid that made room is a
    film at the wall below."""
    top, half = y + length, FINGER * r
    share = FINGER ** 2
    low = top - thick - up * share / (1 - share)
    arc = [(x + r * math.cos(math.radians(a)), top - r + r * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    nose, tip = [], top - thick + up
    for a in range(180, -1, -6):
        nose.append((x + half * math.cos(math.radians(a)), max(tip - half + half * math.sin(math.radians(a)), low)))
    c.path([(x + r, low), *arc, (x - r, low), (x - half, low), *nose, (x + half, low)], color=None, closed=True, fill=colour)


@figure("i1-10-opening-one-tube", size=(FULL, 2.75), kind="drawing",
        alt="Four closed glass tubes in a row, each marked as just turned over. At 20 degrees Celsius a yellow powder has fallen to the lower end. At "
            "120 a thin yellow liquid lies at the bottom. At 188 a thick orange liquid still hangs in the upper end. At 315 a red liquid lies at the bottom, "
            "with a last thin stream from above.")
def opening(c):
    page(c, FULL, 2.75)
    rows = ((1.75, "20", "solid", YELLOW, ()), (5.05, "120", "runs", YELLOW, ((0, 1.7, 1),)),
            (8.35, "188", "creeps", ORANGE, ()), (11.65, "315", "runs", RED, ((0, 1.35, 1), (1.3, 3.75, 0.16), (3.55, 4.2, 1))))
    for x, t, words, colour, liquid in rows:
        if words == "creeps":
            hanging(c, x, 1.35, colour, 1.7, 0.3)
        tube(c, x, 1.35, liquid=liquid, colour=colour)
        turned(c, x, 5.95)
        c.label((x, 0.95), rf"{t}\,^\circ\mathrm{{C}}", pos="center", gap=0, size="normalsize")
        c.text((x, 0.35), words, pos="center", gap=0, size="small", color=MARK if words == "creeps" else "ink")
    # the grains of the powder
    x, k = 1.75, 0
    for row in range(8):
        z = 0.1 + 0.17 * row
        half = math.sqrt(max(0.42 ** 2 - max(0.42 - z, 0) ** 2, 0)) - 0.08
        n = max(int(half / 0.085), 1)
        for i in range(-n, n + 1):
            k += 1
            c.circle((x + half * i / n, 1.35 + z + 0.03 * (k * 7 % 3 - 1)), 0.075, n=12, fill=YELLOW, color="#8A7210", width=0.35)
    for a, b in ((2.75, 4.05), (6.05, 7.35), (9.35, 10.65)):
        c.arrow((a, 3.4), (b, 3.4), color="muted", width=1.2)
        c.text(((a + b) / 2, 3.4), "hotter", pos="above", gap=3, size="small", color="muted")


@figure("i1-10-check-hold-the-tube", size=(0.95 * FULL, 2.6), kind="drawing",
        alt="Four closed tubes with the letters A to D, one minute after they were turned over. A: an orange liquid in the upper end, and the gas has climbed "
            "8 millimetres up into it. B: a yellow liquid at the bottom. C: a red liquid at the bottom. D: an orange liquid in the upper end, and the gas has "
            "climbed 16 millimetres.")
def check(c):
    page(c, 0.95 * FULL, 2.6)
    k = 0.42 / 5                                       # cm on the page for one mm: the tube has an inner radius of 5 mm
    slow, fast = 60 * SLOW * k, 60 * FAST * k
    top, thick = 5.2, 1.9
    for x, name, colour, up in ((2.1, "A", ORANGE, slow), (5.1, "B", YELLOW, None), (8.1, "C", RED, None), (11.1, "D", ORANGE, fast)):
        if up is None:
            tube(c, x, 1.0, liquid=((0, thick, 1),), colour=colour)
        else:
            hanging(c, x, 1.0, colour, thick, up)
            tube(c, x, 1.0)
            y = top - thick
            for z in (y, y + up):
                c.segment((x + 0.5, z), (x + 1.0, z), color="muted", width=0.7)
            c.arrow((x + 0.85, y), (x + 0.85, y + up), color=MARK, width=1.1)
            c.label((x + 0.95, y + up / 2), rf"{say(up / k, 8 if name == 'A' else 16)}\ \mathrm{{mm}}", pos="right", gap=2, size="small", color=MARK)
        c.text((x, 0.45), name, pos="center", gap=0, size="normalsize")
        turned(c, x, 5.5, 0.32)
