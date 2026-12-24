"""F6, Chapter 10, fig:dye-summary. Four stations: substance, cloth, market, field."""

from _f6_10 import BLUE, FULL, GREY, INK, MADDER, RICE, SLIP, SOURCE, bold, box, cloth, figure, math, page, person, plant, say, tint

STATIONS = (("substance", ["Is it one molecule,", "and which?"], SOURCE), ("cloth", ["Does it hold in", "washing and light?"], MADDER), ("market", ["Will a dyer", "pay for it?"], SLIP), ("field", ["What happens to those", "who grew the old one?"], RICE))


@figure("f6-10-summary-colour", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Four frames in a row with arrows between them. Substance, a molecule: is it one molecule, and which? Cloth, a woven piece: does it hold in washing and light? Market, two coins and a sack mark: will a dyer pay for it? Field, a dashed person among plants: "
            "what happens to those who grew the old one? The arrow to the last frame is dashed.")
def summary(c):
    page(c, FULL, 2.4)
    for k, (name, ask, colour) in enumerate(STATIONS):
        x = 0.05 + 3.45 * k
        box(c, x, 2.0, x + 2.95, 5.2, colour, tint(colour, 0.94), 1.5, "solid" if k < 3 else "dashed")
        say(c, x + 1.47, 5.6, bold(name), color=colour, size="small")
        say(c, x + 1.47, 1.5, ask)
        if k < 3:
            c.arrow((x + 3.0, 3.6), (x + 3.42, 3.6), color=INK if k < 2 else GREY, width=1.8)
    s = 0.62
    for sx, turn in ((0.97, 0), (1.97, 0)):
        c.polygon([(sx + 0.05 + s * math.cos(math.radians(60 * j + turn)), 3.6 + s * math.sin(math.radians(60 * j + turn))) for j in range(6)], color=INK, fill=tint(BLUE, 0.7), width=1.4)
    cloth(c, 3.95, 2.75, 6.0, 4.45, MADDER, 0.35)
    for u, v in ((7.85, 3.25), (8.6, 3.45), (8.15, 4.05)):
        c.circle((u, v), 0.46, n=40, color=SLIP, fill=tint(SLIP, 0.65), width=1.3)
        say(c, u, v, "£", color=SLIP, size="small")
    person(c, 11.9, 3.0, GREY, 1.2, "dashed")
    for u in (10.75, 11.35, 12.4, 13.0):
        plant(c, u, 2.2, 0.95)
    say(c, 6.7, 0.4, "asked by: a chemist, a dyer, a buyer, and once, in 1860, a commission", color=GREY)
