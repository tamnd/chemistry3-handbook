"""T4, Chapter 11, fig:btx-lab-gaps. Widest gap in boiling and in melting for ten families of isomers, NIST Chemistry WebBook."""

from _t4_11 import FULL, META, NITRO, f, figure, page, rect, tint, words

H = 3.6
FAMILIES = (("xylenes", (417, 412, 411), (248, 220, 286)), ("pentanes", (309, 301, 283), (143, 113, 257)), ("butanes", (273, 262), (135, 114)), ("two octanes", (399, 380), (216, 374)), ("but-2-enes", (277, 274), (134, 168)),
            ("butanols", (391, 372, 355), (184, 185, 299)), ("trimethylbenzenes", (449, 442, 438), (248, 229, 228)), ("phenanthrene, anthracene", (609, 613), (372, 489)), ("hexanes", (342, 323, 331), (178, 174, 145)), ("decalins", (466, 460), (230, 243)))
GAPS = [(max(b) - min(b), max(m) - min(m)) for _, b, m in FAMILIES]
assert all(m > b for b, m in GAPS)
assert [b for b, _ in GAPS] == [6, 26, 11, 19, 3, 36, 11, 4, 19, 6]


@figure("t4-11-lab-gaps", size=(FULL, H), kind="graph", aspect="auto",
        alt="Ten families of isomers with two bars each. The upper bar, the gap in boiling, is from 3 to 36 kelvin. The lower bar, the gap in melting, is longer in all ten families, from 13 to 158 kelvin.")
def draw(c):
    page(c, FULL, H)
    x0, k = 5.0, 0.046
    for v in range(0, 161, 40):
        c.segment((x0 + k * v, 0.9), (x0 + k * v, 1.0), width=0.8)
        words(c, x0 + k * v, 0.7, str(v))
    c.segment((x0, 1.0), (x0 + k * 165, 1.0), width=0.8)
    words(c, x0 + k * 80, 0.25, "widest gap in the family, in kelvin", colour="mutedtext")
    for i, ((name, _, _), (b, m)) in enumerate(zip(FAMILIES, GAPS, strict=True)):
        y = 8.05 - 0.74 * i
        words(c, x0 - 0.15, y, f"{i + 1}  {name}", pos="left", gap=0)
        rect(c, x0, y + 0.02, x0 + k * b, y + 0.28, META, 0.8, tint(META, 0.4))
        rect(c, x0, y - 0.28, x0 + k * m, y - 0.02, NITRO, 0.8, tint(NITRO, 0.4))
        words(c, x0 + k * b + 0.12, y + 0.17, str(b), pos="right", colour=META, gap=0)
        words(c, x0 + k * m + 0.12, y - 0.17, str(m), pos="right", colour=NITRO, gap=0)
    for y, ink, t in ((8.7, META, "boiling"), (8.7, NITRO, "melting")):
        x = 7.0 if ink == META else 9.6
        rect(c, x, y - 0.12, x + 0.45, y + 0.14, ink, 0.8, tint(ink, 0.4))
        words(c, x + 0.6, y, t, pos="right", colour=ink, gap=0)
