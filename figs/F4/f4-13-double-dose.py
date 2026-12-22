"""F4, Chapter 13, fig:wor-double-dose. What two labels allow, added. The first label and the line are dailymedacetaminophen2024."""

from _f4_world import COUNT, MINUS, PLUS, STRUT, page, tint

from chb.figlib import WIDE, figure

TABLETS, COLD, LINE = 6 * 500, 8 * 325, 4000
assert (TABLETS, COLD, TABLETS + COLD) == (3000, 2600, 5600)


@figure("f4-13-double-dose", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Three bars in milligrams. The tablets by themselves 3000, the cold remedy by itself 2600, both together 5600. A line stands at 4000, and "
            "only the third bar goes over it.")
def double_dose(c):
    page(c, WIDE, 2.1)
    left, k = 2.95, 1.17 / 1000

    def bar(x, y, v, colour):
        c.polygon([(x, y), (x + k * v, y), (x + k * v, y + 0.75), (x, y + 0.75)], fill=tint(colour, 0.65), color=colour, width=0.9)

    for i, (name, parts, words) in enumerate((("the tablets", ((TABLETS, PLUS),), "3,000 mg"), ("the cold remedy", ((COLD, COUNT),), "2,600 mg"),
                                              ("both", ((TABLETS, PLUS), (COLD, COUNT)), "5,600 mg"))):
        x, y = left, 3.2 - 1.15 * i
        for v, colour in parts:
            bar(x, y, v, colour)
            x += k * v
        c.text((2.8, y + 0.375), STRUT + name, pos="left", gap=0)
        c.text((left + 0.15, y + 0.375), STRUT + words, pos="right", gap=0)
    c.segment((left, 0.6), (left, 4.2), color="muted", width=0.8)
    x = left + k * LINE
    c.segment((x, 0.6), (x, 4.4), color=MINUS, width=1.6)
    c.text((x, 4.75), STRUT + "4,000 mg", color=MINUS)
