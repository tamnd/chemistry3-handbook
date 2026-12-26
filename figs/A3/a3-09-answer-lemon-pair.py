"""A3, Chapter 9, fig:clm-answer-lemon. The same pair with its tangents."""

from _a3_09 import FIRST, SECOND, hills, math, model, page, plot, span, spot, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-answer-lemon-pair", size=(FULL, H), kind="graph",
        alt="The two peaks at 12.40 and 12.65 minutes with straight tangents at their flanks. On the base line the tangents of the first peak are "
            "0.200 minutes apart, those of the second one 0.207 minutes. The tops are 0.25 minutes apart, and the resolution is 1.23.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (0.8, 2.0, 10.2, 6.4), (12.1, 12.95), (0, 1.15), (12.2, 12.4, 12.6, 12.8), x="")
    pair = [(12.40, 0.118 / 2.3548, 1.0, 0, FIRST), (12.65, 0.122 / 2.3548, 0.8, 0, SECOND)]
    hills(c, f, (12.1, 12.95), pair, width=1.4)
    for k, ((m, s, h, _, ink), w) in enumerate(zip(pair, ("0.200", "0.207"), strict=True)):
        for z in (-1, 1):
            c.path([spot(f, m + z * 2 * s, 0), spot(f, m + z * 0.45 * s, h * (2 - 0.45) * math.exp(-0.5))], color=ink, width=1.1, dash="dashed")
        a, b = spot(f, m - 2 * s, 0)[0], spot(f, m + 2 * s, 0)[0]
        span(c, (a, 1.05), (b, 1.05), ink, 1.2)
        words(c, (a + b) / 2, 0.6, f"{w} min", ink)
    a, b = spot(f, 12.40, 0)[0], spot(f, 12.65, 0)[0]
    span(c, (a, 6.55), (b, 6.55), "ink", 1.1)
    words(c, (a + b) / 2, 6.95, "0.25 min")
    words(c, 11.75, 4.7, r"$R_\mathrm{s} = \dfrac{2 \times 0.25}{0.200 + 0.207}$")
    words(c, 11.45, 3.6, "= 1.23")
    model(c, 13.0, 7.2)
