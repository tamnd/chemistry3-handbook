"""P10, Chapter 7, section 6. An argon atom in a melt and in a cold crystal."""

import random

from _p10_07 import ARGON, INK, card, daughter, page, says, soft, words

from chb.figlib import FULL, MARK, figure, tint

H = 3.0
COLOURS = "real"


@figure("p10-07-gas-escapes-gas-stays", size=(FULL, H), kind="drawing",
        alt="Left, a melt with atoms in disorder and wide gaps. An open disc, argon, finds a winding way up between them and leaves. Right, a cold crystal with atoms in close rows. The argon atom sits between four of them and cannot get past.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.1, 0.7, 6.55, 7.4, None, "#C2570C")
    card(c, 6.9, 0.7, 13.35, 7.4, None, "#475569")
    words(c, 3.3, 7.05, "hot melt")
    words(c, 10.1, 7.05, "cold crystal")
    way = [(3.0, 1.9), (3.6, 2.6), (2.75, 3.4), (3.5, 4.2), (2.9, 5.0), (3.3, 5.75), (3.3, 6.45)]
    r = random.Random(12)
    spots, tries = [], 0
    path = soft(way)
    while len(spots) < 44 and tries < 60000:
        tries += 1
        x, y = r.uniform(0.45, 6.2), r.uniform(1.0, 5.4)
        if all((x - a) ** 2 + (y - b) ** 2 > 0.6**2 for a, b in spots) and all((x - a) ** 2 + (y - b) ** 2 > 0.42**2 for a, b in path):
            spots.append((x, y))
    for k, (x, y) in enumerate(spots):
        c.circle((x, y), 0.24, fill=tint("#C2570C", 0.45 if k % 3 else 0.65), color="#8A3B08", width=0.8)
    c.path(path, color=ARGON, width=2.0, arrow="->")
    daughter(c, 3.0, 1.9, 0.2, ARGON)
    words(c, 4.1, 6.2, "argon", colour=ARGON)
    for i in range(10):
        for j in range(8):
            c.circle((7.45 + 0.59 * i, 1.25 + 0.59 * j), 0.27, fill=tint("#475569", 0.45 if (i + j) % 2 else 0.65), color="#334155", width=0.8)
    x, y = 7.45 + 0.59 * 5.5, 1.25 + 0.59 * 3.5
    c.circle((x, y), 0.21, fill="#ffffff", color=ARGON, width=1.8, layer=MARK)
    c.segment((x + 0.15, y + 0.2), (11.3, 6.15), color=INK, width=0.8, layer=MARK)
    words(c, 11.3, 6.4, "argon, shut in", colour=ARGON)
    says(c, 13.35, 0.25, "drawn, not to scale")
