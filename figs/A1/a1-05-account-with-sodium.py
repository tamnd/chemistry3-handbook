"""A1, Chapter 5, fig:abt-account. The plus and the minus charges in the flask of ethanoic acid at pH 5 and at pH 10."""

from _a1_05 import ANALYTE, ETHANOIC, FLASK, GREY, STRUT, TITRANT, mean_charge, page, tint, volume

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def book(pH):
    """Sodium, ethanoate, oxonium and hydroxide in mmol/L."""
    v = volume(pH, FLASK)
    return [100 * v / (25 + v), 100 * 25 / (25 + v) * mean_charge(ETHANOIC, pH), 1000 * 10 ** -pH, 1000 * 10 ** (pH - 14)]


FIVE, TEN = book(5), book(10)
for na, et, h, oh in (FIVE, TEN):
    assert abs(na + h - et - oh) < 1e-6
assert [f"{x:.1f}" for x in FIVE[:2]] == ["38.9", "38.9"] and [f"{x:.2f}" for x in TEN] == ["50.05", "49.95", "0.00", "0.10"], (FIVE, TEN)


@figure("a1-05-account-with-sodium", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two pairs of bars in mmol/L. At pH 5 the plus bar is sodium with 38.9, and the minus bar is ethanoate with 38.9. At pH 10 sodium has 50.05, and "
            "ethanoate has 49.95 with a thin piece of 0.10 for hydroxide.")
def account(c):
    page(c, FULL, 2.5)
    k = 0.082
    for x, title, b in ((0.4, "pH 5", FIVE), (7.0, "pH 10", TEN)):
        c.text((x + 2.9, 5.95), STRUT + title)
        for j, (word, parts) in enumerate((("plus", [(b[0], TITRANT, "Na+")]), ("minus", [(b[1], ANALYTE, "CH3COO-"), (b[3], GREY, "OH-")]))):
            x0, y = x + 0.55 + 2.75 * j, 1.0
            for value, colour, ion in parts:
                if value < 0.05:
                    continue
                h = max(k * value, 0.07)
                c.polygon([(x0, y), (x0 + 2.0, y), (x0 + 2.0, y + h), (x0, y + h)], fill=tint(colour, 0.7 if value > 1 else 0.0), color=colour, width=0.9)
                if value > 1:
                    c.label((x0 + 1.0, y + h / 2 + 0.28), ch.tex(ion), pos="center", gap=0, color=colour)
                    c.text((x0 + 1.0, y + h / 2 - 0.28), STRUT + (f"{value:.1f}" if value < 45 else f"{value:.2f}"), color=colour)
                else:
                    c.label((x0 + 1.0, y + h), ch.tex(ion) + rf"\;{value:.2f}", pos="above", gap=3, color="ink")
                y += h
            c.text((x0 + 1.0, 0.55), STRUT + word)
        c.segment((x + 0.3, 1.0), (x + 5.55, 1.0), width=1.0)
