"""T2, Chapter 3, fig:cdc-metal-in-a-sauna. Skin on wood and skin on a nail, both of 80 °C."""

from _t2_03 import FULL, GREY, HEAT, SKIN, STEEL, WOOD, boundary, degrees, figure, flux, page, rect, says, words


@figure("t2-03-metal-in-a-sauna", size=(FULL, 2.6), kind="drawing",
        alt="Two panels with a piece of skin of 33 degrees above a thing of 80 degrees. On wood the boundary has 49 degrees. On steel it has "
            "75 degrees, near the temperature of the steel. A nail lies deep in the wood of the bench.")
def views(c):
    page(c, FULL, 2.6)
    for x, name, ink, k in ((0.4, "wood", WOOD, 0.6), (5.1, "steel", STEEL, 0.6)):
        t = boundary(name, 33, 80)
        rect(c, x, 3.5, x + 3.0, 5.0, colour=SKIN, fill=SKIN, k=0.65, width=1.0)
        rect(c, x, 1.4, x + 3.0, 3.5, colour=ink, fill=ink, k=k, width=1.0)
        words(c, x + 1.5, 4.35, "skin, 33 °C")
        words(c, x + 1.5, 2.1, f"{name}, 80 °C")
        c.segment((x, 3.5), (x + 3.0, 3.5), color=HEAT, width=2.4)
        words(c, x + 3.1, 3.5, f"{t:.0f} °C", pos="right", colour=HEAT)
        flux(c, (x + 0.6, 2.5), (x + 0.6, 3.4), "heat", width=1.2 if name == "wood" else 2.0)
        if name == "steel":
            flux(c, (x + 1.1, 2.5), (x + 1.1, 3.4), "heat", width=2.0)
    words(c, 4.2, 5.9, "the boundary right after the touch")
    # the bench with a deep nail
    x = 10.1
    rect(c, x, 1.4, x + 3.0, 3.5, colour=WOOD, fill=WOOD, k=0.6, width=1.0)
    rect(c, x + 1.32, 2.95, x + 1.68, 3.5, colour=WOOD, fill="#FFFFFF", k=0.0, width=0.7)
    rect(c, x + 1.3, 2.8, x + 1.7, 2.95, colour=STEEL, fill=STEEL, k=0.2, width=0.8)
    rect(c, x + 1.44, 1.6, x + 1.56, 2.8, colour=STEEL, fill=STEEL, k=0.2, width=0.8)
    words(c, x + 1.5, 4.7, ["so the nail", "lies deep", "in the bench"])
    c.segment((x + 1.5, 3.95), (x + 1.5, 3.05), color=GREY, width=0.6)
    words(c, 0.4, 0.75, "Do not try this. It is a computation, and such steel burns the skin.", pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "computed")
