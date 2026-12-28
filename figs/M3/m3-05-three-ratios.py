"""M3, Chapter 5, fig:idx-three-ratios. Three indices for seven solids, each divided by the value of steel. Computed from map-of-solids."""

from _propmap import FULL, MARK, SOLID, figure, index, note, page, pl_axis, say


@figure("m3-05-three-ratios", size=(FULL, 2.9), kind="graph",
        alt="Three number lines from 0 to 7, steel at 1. On the first line, modulus over density, steel, titanium, aluminium and magnesium lie on one spot, pine a little below, alumina and carbon fibre in resin above 4. On the second line, with "
            "the square root, the metals spread from 1 to 2.1 and pine is at 3.7. On the third line, with the cube root, pine is in front at 6.1.")
def ratios(c):
    page(c, FULL, 2.9)
    x = pl_axis(c, 3.1, 12.9, 0.95, 0, 7, "times the value of steel 1025")
    rows = ((1, "$E/\\rho$", "rod, pulled", 5.95), (2, "$E^{1/2}/\\rho$", "pole, bent", 4.1), (3, "$E^{1/3}/\\rho$", "plate, bent", 2.25))
    above = {1: "St CF", 2: "St Al Ao CF", 3: "St Al Ao Pi"}
    skip = {1: ("Ti", "Al", "Mg")}
    for root, sign, job, y in rows:
        c.text((1.5, y + 0.25), sign)
        say(c, 1.5, y - 0.32, job, color="mutedtext")
        c.segment((x(0), y), (x(7), y), color="muted", width=0.8)
        for k in ("St", "Ti", "Al", "Mg", "Ao", "Pi", "CF"):
            v = index(k, root) / index("St", root)
            c.circle((x(v), y), 0.1, color="white", width=0.5, fill=SOLID[k]["ink"], layer=MARK)
            if k not in skip.get(root, ()):
                up = k in above[root].split()
                word = "St Ti Al Mg" if root == 1 and k == "St" else k
                say(c, x(v) + (0.55 if word != k else 0), y + (0.36 if up else -0.36), word, color=SOLID[k]["ink"])
    note(c, 13.3, 0.25, "computed")
