"""S1, Chapter 2, fig:mat-nine-materials. Nine materials: a piece of each, a thing of it, and its name."""

from _s1 import MATERIALS, Art, box, page, thing
from _s1_02 import NINE, cup

from chb.figlib import FULL, figure

COLOURS = "real"
THING = {"wood": ("chair", 0.72), "metal": ("pan", 0.6), "plastic": ("bucket", 0.75), "glass": ("jar", 0.85), "pottery": ("cup", 0.75), "paper": ("book", 0.85), "cloth": ("shirt", 0.72),
         "rubber": ("boot", 0.78), "stone": ("stone", 0.8)}


@figure("s1-02-nine-materials", size=(FULL, 3.6), kind="drawing",
        alt="Nine cards in three rows. Each has a flat piece of a material, a thing of it, and its name. Wood has brown lines: a chair. Metal shines: a pan. Plastic, red with dots: a bucket. "
            "Glass is clear: a jar. Pottery has a blue line: a cup. Paper is white with lines: a book. Cloth has a weave: a shirt. Rubber is green: a boot. Stone has "
            "speckles: a stone.")
def nine_materials(c):
    page(c, FULL, 3.6)
    a = Art(c)
    for k, m in enumerate(NINE):
        x, y = 0.05 + 4.5 * (k % 3), 6.15 - 3.05 * (k // 3)
        a.shape(box(x, y, x + 4.36, y + 2.94, 0.25), "#FFFDF7", "#C9B99C", 1.2)
        a.made(box(x + 0.25, y + 0.85, x + 2.0, y + 2.65, 0.12), m, 0, seed=k)
        if m == "pottery":                                  # the line and the dots of its glaze
            blue = MATERIALS[m][2]
            a.stroke([(x + 0.29, y + 2.0), (x + 0.85, y + 1.9), (x + 1.4, y + 2.0), (x + 1.96, y + 1.9)], blue, 2.6)
            for q in (0.55, 0.95, 1.35, 1.75):
                a.dot((x + q, y + 1.35), 0.09, blue)
        name, s = THING[m]
        k = Art(c, (x + (3.15 if name != "pan" else 2.9), y + 0.9), s)
        cup(k, m) if name == "cup" else thing(k, name, m)
        a.word((x + 2.18, y + 0.44), m)
