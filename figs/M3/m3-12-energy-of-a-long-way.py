"""M3, Chapter 12, section 5. The toughness of six solids on an axis with powers of ten."""

# names
import math

from _m3 import CERAMIC, dot, page, rect, says, words
from _m3_12 import PROTEIN

from chb.figlib import BACK, FULL, MAIN, figure, tint
# end

H = 3.3
ROWS = (("mineral of a shell", 0.25, None, CERAMIC, ""), ("window glass", 0.75, None, CERAMIC, ""), ("bone, crack along the threads", None, 2.5, PROTEIN, "at most"), ("common alumina", 3.5, None, CERAMIC, ""),
        ("shell", 3.7, 7.0, PROTEIN, ""), ("alumina built like a shell", 6.0, 22.0, CERAMIC, "grows with the crack"), ("bone, crack across the threads", None, 25.0, PROTEIN, "at most"))


@figure("m3-12-energy-of-a-long-way", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven rows on an axis of the fracture toughness with powers of ten, in megapascal times root metre. Mineral of a shell 0.25. Window glass 0.75. Bone with the crack along the threads up to 2.5. Common alumina 3.5. Shell 3.7 to 7. Alumina built like a shell from 6 to 22. Bone with the crack across the threads up to 25.")
def long_way(c):
    page(c, FULL, H)
    x0, x1, base, top = 5.6, 12.9, 1.55, 7.75
    at = lambda k: x0 + (x1 - x0) * (math.log10(k) + 1) / (math.log10(40) + 1)
    c.segment((x0, base), (x1, base), width=1.0)
    for k, t in ((0.1, "0.1"), (0.3, "0.3"), (1, "1"), (3, "3"), (10, "10"), (30, "30")):
        c.segment((at(k), base), (at(k), top), color="light", width=0.9, layer=BACK)
        c.segment((at(k), base), (at(k), base - 0.1), width=1.0)
        words(c, at(k), base - 0.35, t)
    words(c, (x0 + x1) / 2, base - 0.8, r"fracture toughness in MPa\,m$^{1/2}$", colour="mutedtext")
    for i, (name, a, b, colour, note) in enumerate(ROWS):
        y = top - 0.45 - 0.85 * i
        words(c, x0 - 0.2, y, name, pos="left")
        if a and b:
            rect(c, at(a), y - 0.13, at(b), y + 0.13, colour=colour, width=1.0, fill=tint(colour, 0.35), layer=MAIN)
            words(c, at(a) - 0.15, y, f"{a:g}", pos="left", colour="mutedtext")
            words(c, at(b) + 0.15, y, f"{b:g}", pos="right", colour="mutedtext")
        elif a:
            dot(c, at(a), y, colour=colour, r=0.12)
            words(c, at(a) + 0.25, y, f"{a:g}", pos="right", colour="mutedtext")
        else:
            c.segment((at(b), y - 0.2), (at(b), y + 0.2), color=colour, width=2.2)
            c.path([(at(b), y), (at(b) - 1.1, y)], color=colour, width=1.8, arrow="->")
            words(c, at(b) + 0.15, y, f"{b:g}", pos="right", colour="mutedtext")
    says(c, 13.35, 0.2, "measured, by several groups; an arrow means: up to this value")
