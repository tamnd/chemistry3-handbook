"""O3, Chapter 14: mean or one line."""

from _o3_14 import line, melting
from _o3_14_draw import FULL, page, GREY, np, words, figure


@figure("o3-14-mean-or-one-line", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="Four computed spectra under each other, with 10, 1000, 5600 and a million exchanges per second. At the top two "
            "sharp lines 2,500 Hz apart, then two broad ones, then one flat hump, and at the bottom one sharp line in the "
            "middle.")
def mean_or_one_line(c):
    page(c, FULL, 3.3)
    f = np.linspace(-2200, 2200, 881)
    at = lambda v: 6.2 + v / 2200 * 3.9
    for k, (rate, say) in enumerate(((10.0, "10"), (1000.0, "1,000"), (melting(2500.0), "5,550"), (1e6, "1,000,000"))):
        y = 6.55 - 1.72 * k
        e = line(f, 2500.0, rate)
        c.path([(at(v), y + 1.3 * h / float(e.max())) for v, h in zip(f, e, strict=True)], color="ink", width=1.3)
        words(c, 13.2, y + 0.3, say, pos="left")
    words(c, 13.2, 8.1, "exchanges per second", "mutedtext", "left")
    c.arrow((at(-1250), 1.05), (at(1250), 1.05), color=GREY, width=0.8, both=True)
    words(c, 6.2, 0.75, "2,500 Hz", GREY)
    words(c, 0.2, 0.25, "model; each curve is drawn to its own height", "mutedtext", "right")
