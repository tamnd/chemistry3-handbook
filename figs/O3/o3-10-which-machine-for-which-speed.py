"""O3, Chapter 10, fig:may-machines. Three ways to follow a colour, on a line of half-lives."""

from _o3_10 import GREY, IN, OUT, PURPLE, math, page, ruler, tint, words

from chb.figlib import FULL, figure

H = 2.2
BARS = (("a clock and a spectrometer", 10, 3e5, IN), ("a stopped flow", 2e-3, 30, OUT), ("instruments without a mixer", 2e-9, 5e-3, PURPLE))


@figure("o3-10-which-machine-for-which-speed", size=(FULL, H), kind="graph",
        alt="A line of half-lives from a billionth of a second to some days. Three bars that overlap: instruments without a mixer up to some milliseconds, a stopped flow from "
            "milliseconds to half a minute, a clock and a spectrometer from ten seconds to days.")
def machines(c):
    page(c, FULL, H)
    at = ruler(c, 0.6, 12.9, 1.3, -9, 6, (-9, -6, -3, 0, math.log10(60), math.log10(3600), math.log10(86400)), "half-life of the colour",
               labels=("1 ns", r"1 \textmu s", "1 ms", "1 s", "1 min", "1 h", "1 day"))
    for k, (t, a, b, ink) in enumerate(BARS):
        x0, x1, y = at(math.log10(a)), at(math.log10(b)), 2.1 + 1.25 * (2 - k)
        c.rounded_rect(x0, y - 0.32, x1, y + 0.32, 0.1, color=ink, width=1.0, fill=tint(ink, 0.82))
        if x1 - x0 > 4.8:
            words(c, (x0 + x1) / 2, y, t, ink)
        else:
            words(c, x0 - 0.15, y, t, ink, "left")
    for v in (0.04, 0.13):
        c.segment((at(math.log10(v)), 1.3), (at(math.log10(v)), 3.85), color=GREY, width=0.7, dash="dashed")
    words(c, at(math.log10(0.07)), 4.08, "the five runs", GREY)
