"""F4, Chapter 8, fig:chn-three-views. 2,2,4-Trimethylpentane in a flask, as a crowd of molecules, and as a drawing with a name."""

from _f4_chain import CHAIN, along, best_chain, name_of, numbers, skeleton
from _f4_skel import spheres

from chb.figlib import FULL, figure, molecules, style, tint
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.1, 4.2
MOL = molecules.structure("structures/2-2-4-trimethylpentane.yaml")
assert name_of(MOL) == "2,2,4-trimethylpentane"


@figure("f4-08-three-views-octane", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of 2,2,4-trimethylpentane. What you see: a clear, colourless liquid in a closed flask. What the particles do: "
            "four molecules close together, each turned in another way, drawn with full balls. What the symbols say: the skeleton with "
            "the chain numbered 1 to 5, and the formula C8H18.")
def three_views_octane(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    wall = [(1.75, 3.6), (1.75, 2.75), (0.85, 1.1), (0.95, 0.9), (3.15, 0.9), (3.25, 1.1), (2.35, 2.75), (2.35, 3.6)]
    see.polygon([(1.2, 1.75), (0.85, 1.1), (0.95, 0.9), (3.15, 0.9), (3.25, 1.1), (2.9, 1.75)], fill=tint("#94A3B8", 0.75), color=None)
    see.segment((1.2, 1.75), (2.9, 1.75), color="muted", width=0.7)
    see.path(wall, width=1.2)
    see.polygon([(1.68, 3.45), (2.42, 3.45), (2.36, 3.85), (1.74, 3.85)], fill="#A8A29E", color="ink", width=0.8)
    see.text((W / 2, 0.45), "a clear liquid", color="mutedtext")
    for x, y, turn, tilt in ((1.12, 3.2, 0, 20), (2.95, 3.15, 100, 50), (1.15, 1.68, 60, 80), (2.95, 1.68, 150, 10)):
        spheres(do, MOL, (x, y), scale=0.185, turn=turn, tilt=tilt)
    do.text((W / 2, 0.42), "molecules, close together", color="mutedtext")
    d = skeleton(symbols, along(MOL), (W / 2, 2.6))
    numbers(symbols, d, best_chain(MOL), CHAIN)
    symbols.text((W / 2, 1.2), r"$\mathrm{C_8H_{18}}$")
    symbols.text((W / 2, 0.45), "a drawing and a formula", color="mutedtext")
