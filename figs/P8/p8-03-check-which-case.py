from _p8_03 import GLASS, STRUT, WAX, ground, page, posts, waves

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-check-which-case", size=(FULL, 1.45), kind="drawing",
        alt="Four floors from the side. A has high steep hills, and 60 degrees on a smooth piece. B has the same hills, and 105 degrees. C has "
            "low flat waves, and 110 degrees. D has many fine steep hills, and 80 degrees.")
def which(c):
    page(c, FULL, 1.45)
    y, w = 1.25, 2.8
    for i, (name, deg) in enumerate((("A", 60), ("B", 105), ("C", 110), ("D", 80))):
        x0 = 0.35 + i * 3.4
        colour, edge = (WAX, "#7A5410") if deg > 90 else (GLASS, "#57606B")
        if name in "AB":
            line = [(x0, y), *posts(x0 + 0.35, 0.525, y + 1.15, 1.15, 5, 0.24), (x0 + w, y)]
        elif name == "C":
            line = waves(x0, x0 + w, y, 0.3, 2)
        else:
            line = [(x0, y), *posts(x0 + 0.14, 0.2095, y + 0.9, 0.9, 13, 0.1), (x0 + w, y)]
        ground(c, line, y - 0.35, colour, edge, 0.6, width=1.0)
        c.text((x0 + 0.1, 3.2), rf"\strut\textbf{{{name}}}")
        c.text((x0 + w / 2, 0.35), STRUT + f"smooth: {deg}°")
