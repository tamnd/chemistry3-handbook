"""M2, Chapter 8, fig:mse-opening. Four solids with one net of atoms and four looks."""

from _m2_08 import ATOM, FULL, LOOK, figure, lump, net, page, say, stone, tint

ROW = (("diamond", "C", "colourless"), ("zinc blende", "ZnS", "white as a powder"), ("gallium phosphide", "GaP", "orange"), ("silicon", "Si", "grey, like a metal"))


@figure("m2-08-opening-row-of-stones", size=(FULL, 3.2), kind="drawing",
        alt="Four stones in a row with their names and looks: diamond, colourless; zinc blende, white as a powder; gallium phosphide, orange; silicon, grey like a metal. Under "
            "each one the same cube with the same net of atoms, each atom with four neighbours.")
def opening(c):
    page(c, FULL, 3.2)
    for i, (name, key, look) in enumerate(ROW):
        x = 1.75 + 3.33 * i
        say(c, x, 7.7, name)
        if key == "ZnS":
            for a, b, r in ((-0.55, 5.9, 0.3), (0, 5.95, 0.42), (0.5, 5.9, 0.32), (-0.25, 6.2, 0.3), (0.25, 6.25, 0.32), (0.05, 6.5, 0.22)):
                c.circle((x + a, b), r, color="muted", width=0.6, fill="white")
        elif key == "Si":
            lump(c, x, 6.2, 1.9, LOOK[key])
        else:
            stone(c, x, 6.2, 1.7, LOOK[key])
        say(c, x, 4.95, look, color="mutedtext")
        two = key in ("ZnS", "GaP")
        net(c, x, 2.55, 2.0, tint(ATOM, 0.35), "white" if two else tint(ATOM, 0.35))
    say(c, 6.73, 0.45, "the same net in all four: each atom has four neighbours")
