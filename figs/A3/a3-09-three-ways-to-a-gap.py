"""A3, Chapter 9, fig:clm-gap-machine. One pair of peaks after a longer tube, another chemistry and more patience."""

from _a3_09 import FIRST, GREY, SECOND, hills, lines, math, model, page, pl, plot, words
from chb.figlib import FULL, figure

H = 3.6


@figure("a3-09-three-ways-to-a-gap", size=(FULL, H), kind="graph",
        alt="Four rows, each with the whole run at the left and the pair enlarged at the right. The pair at 2.5 and 2.6 minutes has a resolution of "
            "0.98. A tube four times as long gives 10.0 and 10.4 minutes and 1.96. Another chemistry gives 2.5 and 2.7 minutes and 1.92. More "
            "patience gives 4.5 and 4.8 minutes and 1.61.")
def draw(c):
    page(c, FULL, H)
    rows = ((["the pair"], 1.5, 2.5, 2.6, 1e4), (["a tube four", "times as long"], 6.0, 10.0, 10.4, 4e4), (["another", "chemistry"], 1.5, 2.5, 2.7, 1e4),
            (["more patience"], 1.5, 4.5, 4.8, 1e4))
    for k, (name, t0, a, b, n) in enumerate(rows):
        y = 6.75 - 1.83 * k
        sa, sb = a / math.sqrt(n), b / math.sqrt(n)
        h = 0.025 / sa
        peaks = [(a, sa, h, 0, FIRST), (b, sb, h * sa / sb, 0, SECOND)]
        f = plot(c, (2.9, y, 8.6, y + 1.35), (0, 11.6), (0, 1.15), range(0, 11, 2) if k == 3 else (), x="minutes, the whole run" if k == 3 else "")
        hills(c, f, (0, 11.6), [(t0, 0.05, 0.3, 0, GREY), *peaks], width=1.0)
        m = (a + b) / 2
        g = pl.Frame(c, (m - 0.5, m + 0.5), (0, 1.15), box=(9.1, y, 11.7, y + 1.35))
        hills(c, g, (m - 0.5, m + 0.5), peaks, width=1.2)
        lines(c, 0.15, y + 0.9 - (0 if len(name) > 1 else 0.22), name, pos="right")
        words(c, 12.0, y + 0.65, f"{2 * (b - a) / (4 * sa + 4 * sb):.2f}", "ink", "right")
    words(c, 12.4, 8.6, r"$R_\mathrm{s}$")
    words(c, 10.4, 8.6, "one minute", "mutedtext")
    model(c, 8.6, 8.6)
