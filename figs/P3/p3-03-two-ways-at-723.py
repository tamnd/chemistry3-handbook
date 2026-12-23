"""P3, Chapter 3, fig:tab-two-ways. From cold gases to hot ammonia on two ways, to scale."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, H, ammonia_heat, level, page, step, words

from chb.figlib import FULL, figure

T = 723.15
WARM, COOL, COLD_ = H("N2", T) + 3 * H("H2", T), 2 * H("NH3", T), 2 * -45.898
HOT = ammonia_heat(T)


@figure("p3-03-two-ways-at-723", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Four levels to scale. Cold nitrogen and hydrogen at 0. The left way goes up by 49.9 to hot gases and then down by 105.7. The right way goes down by 91.8 "
            "to cold ammonia and up by 36.0. Both end at hot ammonia, minus 55.8 kJ.")
def ways(c):
    page(c, FULL, 3.2)
    assert [round(v, 1) for v in (WARM, COOL, COLD_, HOT)] == [49.9, 36.0, -91.8, -105.7] and abs(WARM + HOT - COLD_ - COOL) < 1e-9
    y = lambda h: 4.55 + 0.039 * h
    level(c, 4.9, 8.6, y(0))
    words(c, 6.75, y(0) + 0.35, r"$\mathrm{N_2 + 3\,H_2}$, 298 K")
    level(c, 0.3, 4.0, y(WARM))
    words(c, 2.15, y(WARM) + 0.38, r"$\mathrm{N_2 + 3\,H_2}$, 723 K")
    level(c, 9.5, 13.2, y(COLD_))
    words(c, 11.35, y(COLD_) - 0.4, r"$\mathrm{2\,NH_3}$, 298 K")
    end = WARM + HOT
    level(c, 0.3, 13.2, y(end), dash="dotted", colour=STOCK)
    level(c, 4.9, 8.6, y(end))
    words(c, 6.75, y(end) - 0.4, r"$\mathrm{2\,NH_3}$, 723 K")
    c.arrow((4.95, y(0) + 0.06), (4.05, y(WARM) - 0.04), color=WORK, width=1.8)
    c.text((4.75, y(WARM / 2) + 0.2), STRUT + r"warm, $+49.9$", color=WORK, pos="right", gap=0)
    step(c, 2.15, y(WARM), y(end), "react, $-105.7$", colour=HEAT, width=2.2)
    c.arrow((8.55, y(0) - 0.05), (9.6, y(COLD_) + 0.06), color=HEAT, width=2.0)
    c.text((9.35, y(COLD_ / 2) + 0.2), STRUT + "react, $-91.8$", color=HEAT, pos="right", gap=0)
    step(c, 11.35, y(COLD_), y(end), "warm, $+36.0$", colour=WORK, width=1.8)
    words(c, 2.15, 7.6, "way 1: warm first", STOCK)
    words(c, 11.35, 7.6, "way 2: react first", STOCK)
