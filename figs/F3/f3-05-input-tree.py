"""F3, Chapter 5, fig:bud-input-tree. The inputs of a density as a tree. Moving: input-tree."""

from _f3_05 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

TREE = (("mass", ("zero of the scale", "factor of the scale", "steps of the display", "push of the air")),
        ("volume", ("place of the marks", "hand at the line", "bubble at the plunger")),
        ("temperature", ("water of the room, not 20 °C",)))


@figure("f3-05-input-tree", size=(FULL, 2.7), kind="drawing",
        alt="A tree that lies on its side. At the left is the density. Three branches lead to the mass, the volume and the temperature. "
            "The mass has the twigs zero of the scale, factor of the scale, steps of the display and push of the air. The volume has "
            "place of the marks, hand at the line and bubble at the plunger. The temperature has one: the water of the room is not at "
            "20 degrees Celsius.")
def input_tree(c):
    def box(x, y, w, words, colour):
        c.rounded_rect(x, y - 0.42, x + w, y + 0.42, 0.18, color=colour, width=1.0, fill=tint(colour, 0.85))
        c.text((x + w / 2, y), words, color=colour)

    y, root = 7.7, 4.2
    places = []
    for name, twigs in TREE:
        ys = [y - 1.0 * i for i in range(len(twigs))]
        places.append((name, sum(ys) / len(ys), list(zip(ys, twigs, strict=True))))
        y = ys[-1] - 1.35
    for name, at, twigs in places:
        c.path([(3.4, root), (4.3, root), (4.3, at), (5.2, at)], color="muted", width=1.1)
        for v, _ in twigs:
            c.path([(8.8, at), (9.6, at), (9.6, v), (10.4, v)], color="muted", width=0.9)
        for v, words in twigs:
            c.text((10.55, v), words, pos="right", gap=0)
        box(5.2, at, 3.6, name, MEAN if name == "temperature" else READ)
    box(0.4, root, 3.0, "density", SPREAD)
    c.text((18.2, 6.2), " ", pos="center")
