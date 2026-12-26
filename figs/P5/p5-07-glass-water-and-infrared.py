"""P5, Chapter 7, fig:ram-glass-water. What stands in the way of infrared light and of visible light."""

from _p5 import RIGHT, STRUT, WRONG, cross, hook, page, tint

from chb.figlib import figure

ROWS = ((("a bottle", "of glass"), (False, "a wall for all waves longer", "than 4 \\textmu m, below 2500 cm$^{-1}$"), (True, "clear", "")),
        (("water around", "the sample"), (False, "takes nearly all in", "a layer of 0.05 mm"), (True, "clear,", "its own lines are weak")),
        (("a little dye", "in the sample"), (True, "no trouble", ""), (False, "can glow stronger", "than the lines")))


@figure("p5-07-glass-water-and-infrared", size=(5.3, 2.5), kind="drawing",
        alt="A table with three rows and two columns, infrared light and Raman light with a visible lamp. A bottle of glass: a wall for waves longer than 4 micrometres; clear. Water around the sample: takes nearly all in a layer of 0.05 millimetres; clear, its own lines are weak. A little dye in the sample: no trouble; can glow stronger than the lines.")
def walls(c):
    page(c, 5.3, 2.5)
    for x, words in ((3.4, "infrared light"), (9.0, "Raman light, visible lamp")):
        c.text((x, 5.85), STRUT + words, pos="right", size="small", color="mutedtext", gap=0)
    c.segment((0.3, 5.5), (13.2, 5.5), width=0.8)
    for k, (name, *cells) in enumerate(ROWS):
        y = 4.6 - 1.7 * k
        if k % 2 == 0:
            c.polygon([(0.3, y - 0.82), (13.2, y - 0.82), (13.2, y + 0.82), (0.3, y + 0.82)], fill=tint("accent", 0.94), color=None)
        for n, w in enumerate(name):
            c.text((0.5, y + 0.22 - 0.44 * n), STRUT + w, pos="right", gap=0)
        for x, (good, one, two) in zip((3.4, 9.0), cells, strict=True):
            (hook if good else cross)(c, x + 0.2, y, 0.17, RIGHT if good else WRONG)
            c.text((x + 0.6, y + (0.21 if two else 0)), STRUT + one, pos="right", size="small", gap=0)
            if two:
                c.text((x + 0.6, y - 0.21), STRUT + two, pos="right", size="small", gap=0)
