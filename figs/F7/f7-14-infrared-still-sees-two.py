"""F7, Chapter 14, fig:flx-infrared. The measured vibrations of phosphorus pentafluoride and the counts for two shapes."""

from _f7_09 import INFRARED, RAMAN, lights, places, two_lights
from _f7_14 import berry, counted, cross, group, hook, page, square, tint, upright

from chb.figlib import FULL, figure


@figure("f7-14-infrared-still-sees-two", size=(FULL, 3.6), kind="graph",
        alt="A ruler of wavenumbers from 100 to 1100. Upward stand the five bands that infrared light may see: 174, 533, 575, 947 and 1024. Downward stand the six that Raman light may see: 174, 520, 533, 648, 816 and 1024. Below stand two rows of small boxes. The shape with two kinds of places needs five infrared bands and six Raman bands. The pyramid on a square needs six and nine.")
def bands(c):
    page(c, FULL, 3.6)
    have = places("PF5")
    red, blue = lights("D3h")
    up, down = [v for v, r in have if r in red], [v for v, r in have if r in blue]
    assert (len(have), len(up), len(down)) == (8, 5, 6)
    y, x = 6.55, lambda v: 1.75 + 11.2 * (v - 100) / 1000
    two_lights(c, x, y, up, down, ends=(1.75, 13.1), gap=0.8, lo=1.9, hi=12.9, names=False)
    c.text((0.1, y + 0.5), "infrared", pos="right", gap=0, size="small", color=INFRARED)
    c.text((0.1, y - 0.5), "Raman", pos="right", gap=0, size="small", color=RAMAN)
    c.text((13.1, y - 1.75), "cm⁻¹", pos="left", gap=0, size="small", color="mutedtext")
    shapes = {"D3h": berry(0), "C4v": upright(berry(0.5))}
    c.text((6.35, 3.95), "infrared", size="small", color=INFRARED)
    c.text((10.35, 3.95), "Raman", size="small", color=RAMAN)
    for j, (g, words) in enumerate((("D3h", "two on the axis"), ("C4v", "a square pyramid"))):
        z = 2.95 - 1.6 * j
        rows = counted(g, [(0, 0, 0), *shapes[g]])["rows"][3]
        many = [sum(rows.get(r, 0) for r in light) for light in lights(g)]
        assert many == ([5, 6] if g == "D3h" else [6, 9])
        c.label((0.55, z), group(g), pos="center")
        c.text((1.15, z), words, size="small", pos="right", gap=0)
        for x0, n, color in ((4.75, many[0], INFRARED), (8.45, many[1], RAMAN)):
            for k in range(n):
                square(c, (x0 + 0.42 * k, z - 0.17), (x0 + 0.42 * k + 0.32, z + 0.17), color=color, fill=tint(color, 0.6), width=0.9)
            c.text((x0 - 0.3, z), str(n), size="small", color=color)
        (hook if g == "D3h" else cross)(c, (12.9, z))
