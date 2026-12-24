"""O2, Chapter 5, fig:acy-half-life-at-ph. Two half-lives at one pH, the still picture of interactive/half-life-at-ph."""

import math

from _o2_05 import MARK, YEAR, page, tint, words

from chb.figlib import FULL, figure

H = 2.8
PH = 7.0
ITEMS = (("ethyl acetate", (1.1e-4, 1.5e-10, 0.11), "#1D4ED8", "2.0 years"), ("acetamide", (8.36e-6, 0.0, 4.71e-5), "#B45309", "3,960 years"))
MARKS = (("1 minute", 60), ("1 hour", 3600), ("1 day", 86400), ("1 year", YEAR), ("100 years", 100 * YEAR), ("10,000 years", 1e4 * YEAR), ("1 million years", 1e6 * YEAR))


def half(k, ph):
    a, n, b = k
    return math.log(2) / (a * 10 ** -ph + n + b * 10 ** (ph - 14))


@figure("o2-05-half-life-at-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line for the pH from 0 to 14 with a mark at 7. Below it two bars on a line with powers of ten from one minute to one million years: ethyl acetate ends at 2.0 years and "
            "acetamide at 3,960 years.")
def bars(c):
    page(c, FULL, H)
    x0, x1 = 3.3, 12.9
    # the choice of the pH
    y = 6.1
    c.segment((x0, y), (x1, y), color="muted", width=2.4)
    for n in range(0, 15, 2):
        x = x0 + (x1 - x0) * n / 14
        c.segment((x, y - 0.12), (x, y + 0.12), color="muted", width=0.8)
        words(c, x, y - 0.42, str(n), "muted")
    c.circle((x0 + (x1 - x0) * PH / 14, y), 0.19, n=48, fill="accent", color="white", width=1.0, layer=MARK)
    words(c, x0 - 0.3, y, "pH = 7.0", "accent", "left")
    # the bars
    lo, hi = math.log10(60), math.log10(1e6 * YEAR)

    def at(s):
        return x0 + (x1 - x0) * (math.log10(s) - lo) / (hi - lo)
    base, top = 1.35, 4.85
    for k, (t, s) in enumerate(MARKS):
        c.segment((at(s), base), (at(s), top), color="light", width=0.7)
        words(c, at(s) - (0.75 if k == 6 else 0), base - (0.35 if k % 2 == 0 else 0.8), t, "muted")
    for (name, k, ink, said), y in zip(ITEMS, (4.05, 2.35), strict=True):
        t = half(k, PH)
        assert abs(t / YEAR / float(said.split()[0].replace(",", "")) - 1) < 0.02, (name, t / YEAR)
        c.rounded_rect(x0, y - 0.32, at(t), y + 0.32, 0.05, fill=tint(ink, 0.55), color=ink, width=1.0)
        words(c, x0 - 0.3, y, name, ink, "left")
        words(c, at(t) + 0.2, y, said, ink, "right")
