"""E3, Chapter 4, fig:egg-summary. Egg, meat, milk and dough: what is hidden, what takes the cover off, and the net."""

from _e3_04 import FULL, GREY, KINDS, PALE, PLATE, PROTEIN, ball, card, figure, heads, lattice, lines, micelle, net, page, way, wave, words

ROWS = (("egg", ("folded balls",), ("heat",)), ("meat", ("folded heads", "on threads"), ("heat",)), ("milk", ("balls with", "hair"), ("acid or", "enzyme")), ("dough", ("dry chains", "in flour"), ("water and", "hands")))


@figure("e3-04-summary-proteins", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Four rows. Egg: folded balls, heat, a net with water. Meat: threads with folded heads, heat, a narrow net from which some "
            "water has gone. Milk: balls with hair, acid or enzyme, a net of balls with water. Dough: separate dry chains, water and "
            "hands, a net of long threads.")
def summary(c):
    page(c, FULL, 3.6)
    words(c, 3.4, 8.8, "something sticky, hidden")
    words(c, 7.6, 8.8, "cover off")
    words(c, 11.3, 8.8, "a net with water")
    for k, (name, before, by) in enumerate(ROWS):
        y = 7.4 - 2.1 * k
        card(c, 0.15, y - 0.98, 13.3, y + 0.98, color=GREY)
        words(c, 0.4, y, name, pos="right")
        lines(c, 4.35, y + 0.23 * (len(before) - 1), before)
        way(c, (6.95, y - 0.35), (8.3, y - 0.35))
        lines(c, 7.6, y + 0.1 + 0.44 * (len(by) - 1), by, step=0.42, pos="center")
        box = (8.7, y - 0.85, 13.0, y + 0.85)
        c.polygon([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], color=None, fill=PALE, layer=PLATE)
        if name == "egg":
            for i in range(2):
                ball(c, 2.25 + 1.15 * i, y, 0.46, KINDS[i], i)
            net(c, box, 0.42, 1.8, PROTEIN, seed=4)
        if name == "meat":
            for i in range(3):
                v = y - 0.5 + 0.5 * i
                c.segment((1.75, v), (4.0, v), color=PROTEIN, width=2.2)
                heads(c, [(2.0 + 0.45 * j, v + 0.14) for j in range(5)], 0.1)
            net(c, (box[0] + 0.75, box[1] + 0.05, box[2] - 0.75, box[3] - 0.45), 0.27, 1.8, PROTEIN, seed=4)
        if name == "milk":
            for i in range(2):
                micelle(c, 2.25 + 1.2 * i, y, 0.42, "up", 16, 0.17, charge=True)
            places = lattice(16, 7, lambda i, j: j % 3 == 0 or (i + 2 * (j // 3)) % 5 == 1, 0.125)
            heads(c, [(box[0] + 0.2 + u, box[1] + 0.13 + v) for u, v in places if box[0] + 0.2 + u < box[2] - 0.12], 0.125)
        if name == "dough":
            for i, v in enumerate((-0.5, 0.0, 0.5)):
                c.path(wave((1.75 + 0.25 * (i % 2), y + v), (3.5 + 0.25 * (i % 2), y + v), 0.1, 2.2, i, 50), color=PROTEIN, width=2.2)
            for i in range(4):
                c.path(wave((box[0], y - 0.62 + 0.42 * i), (box[2], y - 0.62 + 0.42 * ((i * 3 + 1) % 4)), 0.09, 3.2, i, 90), color=PROTEIN, width=2.2)
