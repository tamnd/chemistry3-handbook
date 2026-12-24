"""F6, Chapter 5, fig:tpo-earths-fall. Two alkalis, five earths and three radicals, and the year in which somebody had the element behind each of them and knew it."""

from _f6_05 import FULL, GREY, INK, SOURCE, W, box, dot, figure, page, say, tint, when

ROWS = (("potash", "potassium", 1807), ("soda", "sodium", 1807), ("lime", "calcium", 1808), ("magnesia", "magnesium", 1808), ("barytes", "barium", 1808),
        ("boracic radical", "boron", 1808), ("muriatic radical", "chlorine", 1810), ("silex", "silicon", 1823), ("argill", "aluminium", 1824), ("fluoric radical", "fluorine", 1886))
assert len(ROWS) == 2 + 5 + 3


@figure("f6-05-earths-fall-one-by-one", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Ten rows with the years 1780 to 1890 and a dashed line at 1789. Potash and soda, never on the list: potassium and "
            "sodium, 1807. Lime, magnesia, barytes: calcium, magnesium, barium, 1808. Boracic radical: boron, 1808. Muriatic "
            "radical: chlorine, 1810. Silex: silicon, 1823. Argill: aluminium, 1824. Fluoric radical: fluorine, 1886.")
def earths_fall_one_by_one(c):
    page(c, FULL, 3.4)
    at = when(c, 3.3, 12.6, 0.75, 1780, 1890, ticks=range(1780, 1891, 20))
    box(c, 0.1, 7.02, W - 0.1, 8.35, tint(GREY, 0.93))
    say(c, W - 0.3, 7.7, "never on the list", pos="left", color=GREY)
    for k, (old, new, year) in enumerate(ROWS):
        y = 8.0 - 0.62 * k - (0.3 if k > 1 else 0)
        say(c, 0.3, y, old, pos="right")
        if k > 1:
            c.segment((at(1789), y), (at(year), y), color=GREY, width=1.6)
        dot(c, at(year), y, r=0.11)
        late = year > 1850
        say(c, at(year) + (-0.25 if late else 0.25), y + (0.3 if late else 0), f"{new}, {year}", pos="left" if late else "right", color=SOURCE)
    c.segment((at(1789), 0.75), (at(1789), 8.35), color=INK, width=1.2, dash="dashed")
    say(c, at(1789) + 0.12, 1.12, "the list, 1789", pos="right")
