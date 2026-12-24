"""F6, Chapter 2, fig:alc-yellow. Gold, pyrite and brass: colour, hardness and density.

Hardness and the densities of gold and pyrite: handbook of mineralogy. Density of brass: the list of 1121."""

from _f6_02 import BRASS, FULL, GOLD, GREY, PYRITE, W, card, figure, lump, page, say, tint

COLOURS = "real"
ROWS = (("gold", GOLD, "2.5 to 3", 19.3), ("pyrite", PYRITE, "6 to 6.5", 5.0), ("brass", BRASS, "not given here", 8.6))


@figure("f6-02-yellow-is-not-gold", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three yellow things in three rows with their hardness and a bar for the density. Gold: hardness 2.5 to 3, density 19.3. Pyrite, drawn as a cube: hardness 6 to 6.5, density 5.0. "
            "Brass: hardness not given here, density 8.6 grams per cubic centimetre.")
def yellow(c):
    page(c, FULL, 2.35)
    say(c, 4.95, 5.6, "hardness", color=GREY)
    say(c, 6.8, 5.6, "density in g/cm³", pos="right", color=GREY)
    for k, (name, colour, hard, rho) in enumerate(ROWS):
        y = 4.45 - 1.72 * k
        card(c, 0.1, y - 0.75, W - 0.1, y + 0.75, GREY, 0.97)
        if name == "gold":
            lump(c, 1.0, y, 0.5, colour, 3, k=0.2)
        elif name == "pyrite":
            c.polygon([(0.6, y - 0.45), (1.2, y - 0.5), (1.2, y + 0.15), (0.6, y + 0.2)], color="#7A6A24", fill=tint(colour, 0.2), width=0.8)
            c.polygon([(1.2, y - 0.5), (1.5, y - 0.25), (1.5, y + 0.38), (1.2, y + 0.15)], color="#7A6A24", fill=tint(colour, 0.0), width=0.8)
            c.polygon([(0.6, y + 0.2), (1.2, y + 0.15), (1.5, y + 0.38), (0.92, y + 0.42)], color="#7A6A24", fill=tint(colour, 0.45), width=0.8)
        else:
            c.polygon([(0.5, y - 0.3), (1.35, y - 0.3), (1.35, y + 0.1), (0.5, y + 0.1)], color="#8A6D1F", fill=tint(colour, 0.2), width=0.8)
            c.polygon([(0.5, y + 0.1), (1.35, y + 0.1), (1.6, y + 0.35), (0.75, y + 0.35)], color="#8A6D1F", fill=tint(colour, 0.5), width=0.8)
            c.polygon([(1.35, y - 0.3), (1.6, y - 0.05), (1.6, y + 0.35), (1.35, y + 0.1)], color="#8A6D1F", fill=tint(colour, 0.0), width=0.8)
        say(c, 2.0, y, r"\textbf{" + name + "}", pos="right")
        say(c, 4.95, y, hard, color=GREY if hard.startswith("not") else "ink")
        c.polygon([(6.8, y - 0.2), (6.8 + 0.27 * rho, y - 0.2), (6.8 + 0.27 * rho, y + 0.2), (6.8, y + 0.2)], color="#5B4520", fill=tint(colour, 0.35),
                  width=0.8)
        say(c, 6.95 + 0.27 * rho, y, f"{rho:.1f}", pos="right")
