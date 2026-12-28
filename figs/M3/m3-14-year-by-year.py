"""M3, Chapter 14, fig:las-year-by-year. Carbon dioxide of one year of a phone against the years of use (ex:las-years; study of a maker, embodied-energy)."""

from _m3_14 import (
    FULL,
    METAL,
    PULL,
    SCRAP,
    curve,
    figure,
    mark,
    page,
    plot,
    says,
    under,
    words,
)

ONCE, USE = 48 + 3, 7 / 3


@figure("m3-14-year-by-year", size=(FULL, 3.1), kind="graph",
        alt="Kilograms of carbon dioxide for one year, against the years of use from 1 to 10. The curve falls from 53 at one year to 19.3 at three, 12.5 at five and 7.4 at ten. Below it a flat strip of 2.3 stands for the use.")
def years(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.6, 1.3, 12.6, 6.7), (0, 10), (0, 60), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), (0, 20, 40, 60), "years of use", r"kg of $\mathrm{CO_2}$ for one year", grid=True)

    def all_(t):
        return ONCE / t + USE

    under(c, at, all_, 1, 10, METAL, share=0.86)
    under(c, at, lambda t: USE, 1, 10, SCRAP, share=0.4)
    curve(c, at, all_, 1, 10, colour=METAL, width=2.2)
    for t, word in ((1, "53"), (3, "19.3"), (5, "12.5"), (10, "7.4")):
        x, y = at(t, all_(t))
        mark(c, x, y, colour=PULL)
        words(c, x + (0.12 if t < 10 else 0), y + 0.32, word, pos="right" if t < 10 else "center", gap=0, colour=PULL)
    words(c, 5.3, at(0, 5.6)[1], "making and transport", colour=METAL)
    c.path([(9.8, 3.4), (9.8, at(0, 1.2)[1])], arrow="->", color=SCRAP, width=1.2)
    words(c, 9.8, 3.65, "use, 2.3 kg each year", colour=SCRAP)
    says(c, 13.0, 0.15, "computed from a study of one phone")
