"""P2, Chapter 1, fig:eqp-who-stops-first. For three glasses: how far each powder lets the reaction go."""

from _p2_01 import ACID, GRAMS, SODA, molar

from chb.figlib import FULL, figure, tint

GLASSES = [(10.0, GRAMS["C6H8O7"]), (20.0, GRAMS["C6H8O7"]), (5.0, 5.0)]      # g of soda, g of acid


def limits(soda, acid):
    return 1000 * soda / molar("NaHCO3") / 3, 1000 * acid / molar("C6H8O7")   # mmol


assert [[round(x, 1) for x in limits(*g)] for g in GLASSES] == [[39.7, 39.7], [79.4, 39.7], [19.8, 26.0]]
ALT = ("Three pairs of bars on one axis of the extent in mmol. First glass, 10 g of soda and 7.62 g of acid: both bars "
       "end at 39.7. Second glass, 20 g of soda and 7.62 g of acid: soda 79.4, acid 39.7. Third glass, 5 g of each: "
       "soda 19.8, acid 26.0. A dashed line stands at the shorter bar of each pair.")


@figure("p2-01-who-stops-first", size=(FULL, 2.55), alt=ALT, kind="graph")
def who_stops_first(c):
    k, h, x0 = 0.108, 0.42, 4.4
    for i, (soda, acid) in enumerate(GLASSES):
        y = -1.55 * i
        ends = limits(soda, acid)
        for j, (end, colour, name, m) in enumerate(zip(ends, (SODA, ACID), ("soda", "acid"), (soda, acid))):
            b = y - j * (h + 0.1)
            c.path([(x0, b), (x0 + k * end, b), (x0 + k * end, b - h), (x0, b - h)], closed=True, color=colour, width=0.8,
                   fill=tint(colour, 0.5))
            grams = f"{m:.2f}" if m == acid and i < 2 else f"{m:.1f}"
            c.text((x0 - 0.2, b - h / 2), f"{grams} g of {name}", pos="left", gap=0, color=colour)
            c.text((x0 + k * end + 0.15, b - h / 2), f"{end:.1f}", pos="right", gap=0, color=colour)
        x = x0 + k * min(ends)
        c.segment((x, y + 0.2), (x, y - 2 * h - 0.3), width=1.0, dash="dashed")
    y = -1.55 * 2 - 2 * h - 0.55
    c.arrow((x0, y), (x0 + k * 92, y), width=0.8)
    for t in range(0, 81, 20):
        c.segment((x0 + k * t, y), (x0 + k * t, y - 0.1), width=0.7)
        c.text((x0 + k * t, y - 0.33), str(t))
    c.label((x0 + k * 92, y), "\\xi\\ (\\mathrm{mmol})", pos="right")
