"""M3, Chapter 14, fig:las-three-views. A can in a hand, atoms with guests, and the energy of one kilogram from ore and from scrap (embodied-energy, EPA)."""

from _m3_14 import (
    ALU,
    BACK,
    COPPER,
    FULL,
    IRON,
    MAIN,
    MARK,
    METAL,
    NEW,
    SCRAP,
    ball,
    card,
    figure,
    page,
    rect,
    says,
    tint,
    words,
)

SKIN = "#E8C4A0"


@figure("m3-14-three-views-recycled-metal", size=(FULL, 2.7), kind="drawing",
        alt="Three views of a metal that comes back. Left a hand holds a can. In the middle rows of grey atoms of aluminium with two atoms of iron and one of copper between them. Right two bars: 134.6 megajoules for one kilogram from the ore and 5.5 from scrap.")
def views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("in the hand", "inside", "in numbers")):
        card(c, 0.15 + 4.45 * k, 0.75, 4.4 + 4.45 * k, 6.7)
        words(c, 2.27 + 4.45 * k, 6.3, rf"\textbf{{{name}}}")
    c.polygon([(3.15, 0.95), (4.25, 0.95), (4.25, 3.6), (3.6, 4.3), (3.05, 4.3)], color="#8A5A2B", width=1.0, fill=SKIN, layer=BACK)
    c.polygon([(1.3, 1.6), (3.1, 1.6), (3.25, 1.95), (3.25, 4.75), (3.0, 5.25), (1.4, 5.25), (1.15, 4.75), (1.15, 1.95)], color=METAL, width=1.1, fill=tint(ALU, 0.45), layer=MAIN)
    c.segment((1.15, 4.75), (3.25, 4.75), color=METAL, width=0.7)
    c.segment((1.15, 1.95), (3.25, 1.95), color=METAL, width=0.7)
    c.path([(1.9, 5.33), (2.2, 5.42), (2.5, 5.33)], color=METAL, width=1.4)
    for k in range(4):
        y = 2.25 + 0.55 * k
        c.rounded_rect(1.75 + 0.12 * abs(k - 1.4), y, 3.85, y + 0.48, 0.2, color="#8A5A2B", width=0.9, fill=SKIN, layer=MARK)
    guests = {(1, 3): (IRON, "Fe"), (4, 1): (IRON, "Fe"), (3, 5): (COPPER, "Cu")}
    for j in range(7):
        for i in range(6 if j % 2 == 0 else 5):
            x, y = 5.2 + 0.64 * i + (0.32 if j % 2 else 0), 1.5 + 0.555 * j
            ink, word = guests.get((i, j), (None, ""))
            if ink:
                ball(c, x, y, 0.3, ink, word, 0.35 if ink == IRON else 0.5)
            else:
                ball(c, x, y, 0.31, ALU, share=0.72)
    words(c, 6.72, 5.45, "aluminium and three guests")
    for x, v, ink, word in ((10.35, 134.6, NEW, "from ore"), (12.2, 5.5, SCRAP, "from scrap")):
        rect(c, x - 0.45, 1.7, x + 0.45, 1.7 + v * 0.021, colour=ink, fill=tint(ink, 0.55))
        words(c, x, 1.95 + v * 0.021, f"{v}")
        words(c, x, 1.4, word)
    words(c, 11.25, 5.45, "MJ for one kilogram")
    c.segment((9.5, 1.7), (13.0, 1.7), width=0.9)
    says(c, 13.3, 0.4, "drawn; the two numbers are counted")
