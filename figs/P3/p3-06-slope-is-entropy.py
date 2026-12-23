"""P3, Chapter 6, fig:gib-slope-is-entropy. The lowest line of G and its steepness, with the two jumps."""

from _p3_06 import BOIL, ENTROPY, G_ICE, G_LIQUID, G_STEAM, GREY, HEAT, ICE, LIQUID, STEAM, WORK, ZERO, page, ph, say

from chb.figlib import FULL, figure

H = 3.0
COLD_BLUE = "#0E7490"
PARTS = ((G_ICE, ICE, COLD_BLUE, 240, ZERO), (G_LIQUID, LIQUID, WORK, ZERO, BOIL), (G_STEAM, STEAM, HEAT, BOIL, 400))
for g, s, _, a, b in PARTS:
    m = (a + b) / 2
    assert abs(-1000 * (g(m + 0.01) - g(m - 0.01)) / 0.02 - s(m)) < 1e-3                 # the slope is minus the entropy
MELT, STEAMS = LIQUID(ZERO) - ICE(ZERO), STEAM(BOIL) - LIQUID(BOIL)
assert round(MELT) == 22 and round(STEAMS) == 109 and round(STEAMS / MELT) == 5


@figure("p3-06-slope-is-entropy", size=(FULL, H), kind="graph",
        alt="(a) The lowest line of the Gibbs energy from 240 to 400 kelvin. It falls, and it bends down at 273 and at 373 kelvin. (b) The entropy, which is the steepness of this line: it climbs slowly "
            "from 36 to 41 joules per kelvin, jumps by 22 to 63, climbs to 87, jumps by 109 to 196 at 373 kelvin.")
def steepness(c):
    page(c, FULL, H)
    f = ph.Frame(c, (240, 400), (-14, 2), box=(1.1, 0.7, 5.6, 6.3))
    f.axes("T", "G", "K", "kJ", xticks=(280, 320, 360, 400), yticks=(-10, -5, 0), over=0.25, grid=False)
    h = ph.Frame(c, (240, 400), (0, 220), box=(8.6, 0.7, 12.7, 6.3))
    h.axes("T", "S", "K", "J/K", xticks=(280, 320, 360, 400), yticks=(0, 50, 100, 150, 200), over=0.25, grid=False)
    for g, s, col, a, b in PARTS:
        f.curve(g, a, b, color=col, width=1.8)
        h.curve(s, a, b, color=col, width=1.8)
    for t, lo, hi, words in ((ZERO, ICE(ZERO), LIQUID(ZERO), "22"), (BOIL, LIQUID(BOIL), STEAM(BOIL), "109")):
        c.segment(h(t, lo), h(t, hi), color=ENTROPY, width=1.2, dash="dashed")
        say(c, *h(t, (lo + hi) / 2), words, ENTROPY, "left", gap=4)
        c.segment(f(t, -14), f(t, 2), color=GREY, width=0.5, dash="dashed")
    say(c, *h(256, 38), "ice", COLD_BLUE, "below", gap=4)
    say(c, *h(330, 77), "water", WORK, "below", gap=6)
    say(c, *h(386, 197), "steam", HEAT, "above", gap=5)
    for t, y, words, col, pos in ((256, 0.75, "ice", COLD_BLUE, "below"), (322, -3.7, "water", WORK, "below left"), (371, -10.2, "steam", HEAT, "left")):
        say(c, *f(t, y), words, col, pos, gap=5)
    say(c, 0.0, 6.95, "(a)", pos="right", gap=0)
    say(c, 7.2, 6.95, "(b)", pos="right", gap=0)
