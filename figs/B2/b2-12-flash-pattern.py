"""B2, Chapter 12: oxygen for each flash, computed by the four steps with one miss in ten."""

from _b2_12 import GREY, OXYGEN, bars, flashes, graph, page, tint, words

from chb.figlib import FULL, MARK, figure

H = 2.7
GAS, _ = flashes(16)
BOTH, _ = flashes(16, twice=0.05)


def tops(g):
    return [k + 1 for k in range(1, 16) if g[k] > g[k - 1] and (k == 15 or g[k] > g[k + 1])]


assert tops(GAS) == [3, 7, 12, 16] and tops(BOTH) == [3, 7, 11, 15]
assert [round(GAS[k - 1], 3) for k in (3, 7, 12, 16)] == [0.729, 0.479, 0.347, 0.318]


@figure("b2-12-flash-pattern", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars for the oxygen of sixteen flashes. The first two are zero. The tallest is flash 3. Smaller tops follow at flashes 7, 12 and 16. Open dots for the case with double hits have their tops at 3, 7, 11 and 15. A grey line at 0.225 shows the level "
            "after many flashes.")
def pattern(c):
    page(c, FULL, H)
    f = graph(c, (0.3, 16.7), (0, 0.8), (1.35, 1.2, 13.2, 5.9), tuple(range(1, 17)), (0, 0.2, 0.4, 0.6, 0.8), "number of the flash", "O₂ for one centre",
              yl=("0", "0.2", "0.4", "0.6", "0.8"))
    bars(c, f, GAS, OXYGEN)
    a, b = f(0.3, 0.225), f(16.7, 0.225)
    c.segment(a, b, color=GREY, width=1.4, dash="dashed")
    for k in range(16):
        c.circle(f(k + 1, BOTH[k]), 0.1, fill="white", color="ink", width=1.2, layer=MARK)
    x = f(9.6, 0)[0]
    c.polygon([(x - 0.15, 5.35), (x + 0.15, 5.35), (x + 0.15, 5.65), (x - 0.15, 5.65)], fill=tint(OXYGEN, 0.35), color=OXYGEN, width=0.7)
    words(c, x + 0.3, 5.5, "one in ten misses", pos="right")
    c.circle((x, 5.0), 0.1, fill="white", color="ink", width=1.2)
    words(c, x + 0.3, 5.0, "and five in 100 are hit twice", pos="right")
    for k in (3, 7, 12, 16):
        x, y = f(k, GAS[k - 1])
        words(c, x, y + 0.28, f"{GAS[k - 1]:.2f}", OXYGEN)
