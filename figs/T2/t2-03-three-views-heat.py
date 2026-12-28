"""T2, Chapter 3, fig:cdc-three-views-heat. The oven door: the hand on it, the atoms, and the fall of the temperature."""

from _t2_03 import BACK, FULL, GREY, HEAT, atom, falls, figure, flux, graph, hand, hatch, page, rect, tint, words


@figure("t2-03-three-views-heat", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a door with a hand on it. What the atoms do: five columns of atoms that shake hard on the left "
            "and little on the right, with a wavy arrow over them. How the temperature falls: a straight line from the inside to the outside.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.0, "what you see"), (6.75, "what the atoms do"), (11.2, "how the temperature falls")):
        words(c, x, 7.0, name)
    # the door
    c.polygon([(0.4, 1.3), (1.3, 1.3), (1.3, 5.8), (0.4, 5.8)], fill=tint(HEAT, 0.7), color=None, width=0, layer=BACK)
    hatch(c, 1.3, 1.3, 2.1, 5.8)
    hand(c, 2.12, 3.5, 0.85)
    words(c, 0.85, 5.3, "hot", colour=HEAT)
    words(c, 2.0, 0.75, "a warm door")
    # the atoms
    rect(c, 4.7, 1.3, 8.8, 5.8, colour=GREY, fill=GREY, k=0.95, width=0.8, layer=BACK)
    for i in range(5):
        for j in range(4):
            atom(c, 5.3 + 0.78 * i, 1.85 + 0.85 * j, 0.15, (2, 2, 1, 1, 0)[i] / 3, colour=GREY)
    flux(c, (5.0, 5.35), (8.5, 5.35), "heat", width=1.6)
    words(c, 6.75, 0.75, "each shakes its neighbour")
    g = graph(c, (10.0, 1.3, 12.9, 5.8), (0, 1), (0, 1.1), [], [], "", "temperature", low=0.55)
    c.path([g(0, 1), g(1, 0.2)], color=HEAT, width=2.0)
    words(c, 10.0, 0.75, "inside", pos="right")
    words(c, 12.9, 0.75, "outside", pos="left")
