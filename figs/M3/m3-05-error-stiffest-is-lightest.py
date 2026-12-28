"""M3, Chapter 5, fig:idx-error. The mass of six poles that do one job, against the modulus of their material. Computed from map-of-solids."""

from _propmap import FULL, MARK, SOLID, WRONG, figure, note, page, paper, rod, say


@figure("m3-05-error-stiffest-is-lightest", size=(FULL, 3.1), kind="graph",
        alt="Mass of a pole against the modulus of its material. A dashed red line that falls to the right shows the wrong idea, the stiffer the lighter. The six dots do not follow it: pine with 9.2 gigapascals has 43 grams, magnesium alloy 76, aluminium alloy 94, titanium alloy 121, steel 159, and only carbon fibre in resin with 181 gigapascals is lighter, 34 grams.")
def error(c):
    page(c, FULL, 3.1)
    at = paper(c, (1.7, 1.3, 12.6, 6.8), (5, 400), (20, 300), "modulus in GPa", "mass of the pole in g")
    c.path([at(7, 230), at(330, 26)], color=WRONG, width=1.8, dash="dashed")
    say(c, at(8.5, 255)[0], at(8.5, 255)[1], "the wrong idea", pos="right", color=WRONG)
    for k in ("St", "Al", "Ti", "Mg", "Pi", "CF"):
        p = at(SOLID[k]["E"], rod(k)[1])
        c.circle(p, 0.1, color="white", width=0.5, fill=SOLID[k]["ink"], layer=MARK)
        side = {"CF": (-0.5, 0), "Mg": (0, -0.4)}.get(k, (0.5, 0))
        say(c, p[0] + side[0], p[1] + side[1], k, color=SOLID[k]["ink"])
    note(c, 13.3, 0.3, "computed")
