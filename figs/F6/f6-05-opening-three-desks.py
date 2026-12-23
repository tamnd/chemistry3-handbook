"""F6, Chapter 5, fig:tpo-opening. Three desks and a drawing board: made, told, understood, drawn."""

from _f6_05 import (
    CREAM, FULL, GLASS, INK, LAVOISIER, METAL, PAULZE, PRIESTLEY, RED, SCHEELE, WOOD, balance, bell, card, desk, figure, heap,
    math, mouse, page, say, sheet, smooth, tint,
)


@figure("f6-05-opening-three-desks", size=(FULL, 2.42), aspect="auto", kind="drawing",
        alt="Four places in a row, each with a year. Uppsala before 1773: a desk with a round bulb and a bladder full of gas, made. "
            "England 1774 and 1775: a desk with a glass with a mouse and a letter, told. Paris 1778: a desk with a balance, "
            "understood. Paris 1789: a slanted board with a drawing of a bulb and a bell, drawn.")
def opening_three_desks(c):
    page(c, FULL, 2.42)
    places = (("Uppsala", "before 1773", "made", SCHEELE), ("England", "1774 and 1775", "told", PRIESTLEY),
              ("Paris", "1778", "understood", LAVOISIER), ("Paris", "1789", "drawn", PAULZE))
    for k, (where, year, verb, colour) in enumerate(places):
        x = 1.72 + 3.34 * k
        card(c, x - 1.6, 0.12, x + 1.6, 6.02, colour, k=0.95)
        say(c, x, 5.62, rf"\textbf{{{where}}}", color=colour)
        say(c, x, 5.17, year)
        say(c, x, 0.55, verb, color=colour, size="normalsize")
        if k < 3:
            desk(c, x, 1.0, 2.8)
    # Uppsala: a bulb with its neck in a bladder
    x, y = 1.72, 2.5
    neck = smooth([(x - 0.72, y + 0.85), (x - 0.62, y + 1.35), (x - 0.2, y + 1.62), (x + 0.3, y + 1.5), (x + 0.6, y + 1.18)])
    c.path(neck, color=GLASS, width=5.0)
    c.path(neck, color="white", width=2.9)
    c.circle((x - 0.75, y + 0.52), 0.5, n=40, color=GLASS, fill="#F4F9FC", width=1.3)
    skin = [(x + 0.52, y + 1.22), (x + 0.42, y + 0.98), (x + 0.12, y + 0.6), (x + 0.25, y + 0.16), (x + 0.7, y + 0.02), (x + 1.15, y + 0.18), (x + 1.27, y + 0.62), (x + 0.93, y + 0.98), (x + 0.72, y + 1.2)]
    c.polygon(smooth(skin), color=SCHEELE, fill=tint(SCHEELE, 0.75), width=1.1)
    c.segment((x + 0.47, y + 1.08), (x + 0.8, y + 1.08), color=SCHEELE, width=1.6)
    # England: a mouse in a glass, and a letter
    x += 3.34
    bell(c, x - 1.25, x + 0.15, y, 1.5)
    mouse(c, x - 0.42, y + 0.02, 0.62)
    sheet(c, x + 0.4, y + 0.05, 0.85, 1.15, lines=5)
    # Paris: a balance
    x += 3.34
    pans = balance(c, x, y, 0.95, h=1.75)
    heap(c, pans[0][0], pans[0][1] - 0.02, 0.42, 0.26, RED)
    c.circle((pans[1][0], pans[1][1] + 0.07), 0.11, n=24, color=METAL, fill=tint(METAL, 0.4), width=0.8)
    # Paris: the board
    x += 3.34
    c.segment((x - 0.95, 1.0), (x - 0.35, 4.2), color=WOOD, width=2.4)
    c.segment((x + 0.95, 1.0), (x + 0.35, 4.2), color=WOOD, width=2.4)
    c.polygon([(x - 1.3, 1.9), (x + 1.3, 1.9), (x + 1.12, 4.6), (x - 1.12, 4.6)], color=WOOD, fill=CREAM, width=1.4)
    line = smooth([(x - 0.55, 3.2), (x - 0.45, 3.75), (x - 0.12, 3.9), (x + 0.12, 3.4), (x + 0.2, 2.75), (x + 0.42, 2.55), (x + 0.52, 3.0)])
    c.path(line, color=INK, width=3.4)
    c.path(line, color=CREAM, width=1.9)
    c.circle((x - 0.6, 2.95), 0.34, n=36, color=INK, fill=CREAM, width=0.9)
    c.path([(x + 0.25, 2.7), *[(x + 0.52 - 0.27 * math.cos(math.pi * k / 12), 3.3 + 0.27 * math.sin(math.pi * k / 12)) for k in range(13)], (x + 0.79, 2.7)], color=INK, width=0.9)
    c.path([(x + 0.05, 2.75), (x + 0.1, 2.3), (x + 0.95, 2.3), (x + 1.0, 2.75)], color=INK, width=0.9)
    c.segment((x + 0.85, 3.3), (x + 1.42, 4.3), color=PAULZE, width=2.2)
    c.segment((x + 0.85, 3.3), (x + 0.79, 3.17), color=INK, width=1.0)
