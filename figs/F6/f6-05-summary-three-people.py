"""F6, Chapter 5, fig:tpo-summary. The gas, the news, the meaning and the picture, and what each of the four did not see or did not say."""

from _f6_05 import (
    CREAM, FULL, GLASS, GREY, INK, LAVOISIER, METAL, PAULZE, PRIESTLEY, RED, SCHEELE, WOOD, balance, box, card, figure, heap,
    math, page, say, sheet, smooth, tint,
)

FOOT = (["thought that fire", "air and phlogiston", "make heat"], ["kept phlogiston", "to the end"], ["did not say who", "had told him of", "the gas"], ["wrote her name in", "small letters, in", "a corner"])


@figure("f6-05-summary-three-people", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Four cards. Scheele: the gas, with a bladder. Priestley: the news, with a letter. Lavoisier: the meaning, with a "
            "balance. Paulze Lavoisier: the picture, with a drawing of a bulb and a bell. At the foot: Scheele thought that fire "
            "air and phlogiston make heat; Priestley kept phlogiston to the end; Lavoisier did not say who had told him; she wrote "
            "her name in small letters in a corner.")
def summary_three_people(c):
    page(c, FULL, 2.95)
    people = (("Scheele", "the gas", SCHEELE, FOOT[0]), ("Priestley", "the news", PRIESTLEY, FOOT[1]), ("Lavoisier", "the meaning", LAVOISIER, FOOT[2]), ("Paulze Lavoisier", "the picture", PAULZE, FOOT[3]))
    for k, (name, what, colour, foot) in enumerate(people):
        x = 1.72 + 3.34 * k
        card(c, x - 1.6, 2.2, x + 1.6, 7.35, colour, k=0.95)
        say(c, x, 6.95, rf"\textbf{{{name}}}", color=colour)
        say(c, x, 2.7, what, color=colour, size="normalsize")
        card(c, x - 1.6, 0.12, x + 1.6, 2.05, GREY, k=0.94, width=0.6)
        say(c, x, 1.52, foot, lead=0.44)
    x, y = 1.72, 3.6
    c.path(smooth([(x - 0.15, y + 2.55), (x - 0.02, y + 2.1), (x + 0.02, y + 1.75)]), color=GLASS, width=5.0)
    c.polygon(smooth([(x - 0.12, y + 1.8), (x - 0.3, y + 1.45), (x - 0.75, y + 0.95), (x - 0.6, y + 0.25), (x, y), (x + 0.6, y + 0.25), (x + 0.75, y + 0.95), (x + 0.3, y + 1.45), (x + 0.12, y + 1.8), (x - 0.12, y + 1.8)]),
              color=SCHEELE, fill=tint(SCHEELE, 0.75), width=1.2)
    c.segment((x - 0.2, y + 1.7), (x + 0.2, y + 1.7), color=SCHEELE, width=1.8)
    x += 3.34
    sheet(c, x - 0.8, y, 1.6, 2.3, lines=6)
    x += 3.34
    pans = balance(c, x, y, 0.95, h=2.2)
    heap(c, pans[0][0], pans[0][1] - 0.02, 0.42, 0.26, RED)
    c.circle((pans[1][0], pans[1][1] + 0.07), 0.11, n=24, color=METAL, fill=tint(METAL, 0.4), width=0.8)
    x += 3.34
    box(c, x - 1.15, y, x + 1.15, y + 2.4, CREAM, WOOD, 1.2)
    line = smooth([(x - 0.55, y + 1.3), (x - 0.45, y + 1.85), (x - 0.12, y + 2.0), (x + 0.12, y + 1.5), (x + 0.2, y + 0.85), (x + 0.42, y + 0.65), (x + 0.52, y + 1.1)])
    c.path(line, color=INK, width=3.4)
    c.path(line, color=CREAM, width=1.9)
    c.circle((x - 0.6, y + 1.05), 0.34, n=36, color=INK, fill=CREAM, width=0.9)
    c.path([(x + 0.25, y + 0.8), *[(x + 0.52 - 0.27 * math.cos(math.pi * k / 12), y + 1.4 + 0.27 * math.sin(math.pi * k / 12)) for k in range(13)], (x + 0.79, y + 0.8)], color=INK, width=0.9)
    c.path([(x + 0.05, y + 0.85), (x + 0.1, y + 0.4), (x + 0.95, y + 0.4), (x + 1.0, y + 0.85)], color=INK, width=0.9)
