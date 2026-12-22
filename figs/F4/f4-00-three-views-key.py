"""F4, How to use this book, fig:f4-three-views-key. Ethanol, the alcohol of a hand gel, in the three views."""

from _f4_label import bottle
from _f4_skel import skeleton, spheres

from chb.figlib import FULL, figure, molecules, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.1, 4.5
AT = [(0.85, 3.85, 20), (2.1, 3.3, 130), (3.3, 3.8, 250), (0.8, 2.3, 300), (2.05, 1.6, 60), (3.3, 2.2, 180)]


@figure("f4-00-three-views-key", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Ethanol in three views. What you see: a bottle with the word ethanol and a clear liquid. What the particles do: six "
            "molecules of the same kind, each turned another way. What the symbols say: the name ethanol, the formula C2H6O, a "
            "skeleton with OH, and the line OCC.")
def key(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    ethanol = molecules.structure("structures/ethanol.yaml")
    box = bottle(see, W / 2, 1.0, 1.6, 2.2)
    see.text((W / 2, (box[1] + box[3]) / 2), "ethanol")
    for x, y, turn in AT:
        spheres(do, ethanol, (x, y), 0.17, turn=turn, tilt=25)
    symbols.text((W / 2, 4.0), "ethanol")
    symbols.label((W / 2, 3.35), r"\mathrm{C_{2}H_{6}O}", pos="center")
    skeleton(symbols, ethanol, (W / 2, 2.4), 0.62)
    symbols.text((W / 2, 1.45), r"\texttt{OCC}")
    for c, words in ((see, "a camera can show it"), (do, "drawn, far too large"), (symbols, "four signs, one thing")):
        c.text((W / 2, 0.4), words, size="small", color="muted")
