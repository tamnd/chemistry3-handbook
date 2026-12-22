"""F4, Chapter 12, fig:smi-three-views. Caffeine three times: a jar of white powder, the model of one molecule, and its codes."""

from _f4_12 import COUNT, MARK, MINUS, code, molecules, skeleton
from _f4_label import bottle
from _f4_skel import sticks

from chb.figlib import FULL, figure, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.36, 5.3
CAFFEINE = molecules.structure("structures/caffeine.yaml")
assert CAFFEINE.smiles == "Cn1cnc2c1c(=O)" + "n(C)c(=O)n2C"


@figure("f4-12-three-views-line", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of caffeine. What you see: a jar with a label. What the particles do: a model of one molecule with 24 atoms. What the symbols say: the skeletal formula, "
            "and under it the SMILES, the InChIKey and the CAS number 58-08-2.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    box = bottle(see, W / 2, 1.0, 2.5, 3.1, colour="#8C5A2B", cap=0.45)
    see.text((W / 2, (box[1] + box[3]) / 2), r"\strut caffeine")
    see.text((W / 2, 0.45), "a jar of white powder", color="mutedtext")
    sticks(do, CAFFEINE, (W / 2, 2.9), scale=0.42)
    do.text((W / 2, 0.45), "one molecule, 24 atoms", color="mutedtext")
    skeleton(symbols, CAFFEINE, (W / 2, 4.05), 0.55)
    for y, words, col in ((2.55, "Cn1cnc2c1c(=O)", MARK), (2.15, "n(C)c(=O)n2C", MARK), (1.55, "RYYVLZVUVIJVGH-", MINUS), (1.15, "UHFFFAOYSA-N", MINUS), (0.5, "58-08-2", COUNT)):
        code(symbols, 0.7, y, words, size="small", color=col)
    for c in (see, do, symbols):
        c.fixed = 0
