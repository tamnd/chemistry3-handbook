"""M3, Chapter 5, fig:idx-price. Price against mass for poles that are stiff and strong enough. The masses are computed from map-of-solids, the prices are invented."""

from _propmap import (
    FULL,
    MARK,
    RIGHT,
    SOLID,
    WRONG,
    figure,
    note,
    page,
    paper,
    rod,
    say,
    strong_rod,
)

PRICE = {"St": 1, "Al": 3, "Mg": 6, "Ti": 25, "CF": 60, "Pi": 2}      # invented coins for one kilogram


@figure("m3-05-price-and-mass", size=(FULL, 3.4), kind="graph",
        alt="Price in invented coins against mass in grams, with powers of ten. Steel 198 grams and 0.20 coins, aluminium alloy 94 and 0.28, magnesium alloy 76 and 0.45, carbon fibre in resin 34 and 2.0: a line joins these four, the edge of the good choices. The titanium alloy, 121 and 3.0, lies above the line, dearer and heavier than others. Pine, 43 and 0.09, "
            "lies far below the line and is crossed out because it is too thick.")
def price(c):
    page(c, FULL, 3.4)
    at = paper(c, (1.7, 1.3, 12.4, 7.6), (20, 300), (0.05, 5), "mass in g", "price in invented coins")
    spot = {}
    for k, coins in PRICE.items():
        m = max(rod(k)[1], strong_rod(k)[1])
        spot[k] = at(m, m * coins / 1000)
    c.path([spot[k] for k in ("CF", "Mg", "Al", "St")], color=RIGHT, width=2.0)
    for k, side in (("St", "below"), ("Al", "below"), ("Mg", "right"), ("Ti", "right"), ("CF", "above"), ("Pi", "right")):
        c.circle(spot[k], 0.1, color=SOLID[k]["ink"], width=1.6, fill="white", layer=MARK)
        c.text(spot[k], r"\strut " + k, pos=side, gap=5, color=SOLID[k]["ink"])
    say(c, 3.1, 4.3, "the edge of the", "good choices", color=RIGHT)
    say(c, spot["Pi"][0] + 0.75, spot["Pi"][1], "too thick for the sleeve", pos="right", color=WRONG)
    say(c, 9.9, spot["Ti"][1] + 0.55, "dearer and heavier than Mg", color=WRONG)
    note(c, 13.3, 0.3, "prices invented, masses computed")
