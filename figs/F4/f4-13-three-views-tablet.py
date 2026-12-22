"""F4, Chapter 13, fig:wor-three-views. Two tablets from two packages, in three views."""

from _f4_skel import skeleton, spheres
from _f4_world import COUNT, PLUS, STRUT, tint

from chb.figlib import FULL, figure, molecules, style
from chb.figlib import chem as ch

W, H = 4.1, 4.2
PLACES = ((1.02, 3.45, 0), (1.02, 2.25, 160), (1.02, 1.05, 25))


@figure("f4-13-three-views-tablet", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of two tablets. What you see: a round tablet from a packet Zanzibrin and a long one from a packet Okapidol. "
            "What the particles do: on both sides the same molecules. What the symbols say: one skeletal formula, C8H9NO2.")
def three_views_tablet(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    mol = molecules.structure("structures/paracetamol.yaml")
    see.circle((1.05, 2.45), 0.62, fill="#F8F7F4", width=1.1)
    see.segment((0.5, 2.45), (1.6, 2.45), color="muted", width=0.8)
    see.rounded_rect(2.1, 2.08, 3.9, 2.82, 0.36, fill="#F8F7F4", width=1.1)
    see.segment((3.0, 2.16), (3.0, 2.74), color="muted", width=0.8)
    see.text((1.05, 1.3), STRUT + "Zanzibrin", color=PLUS)
    see.text((3.0, 1.3), STRUT + "Okapidol", color=COUNT)
    for x, colour in ((0, PLUS), (W / 2, COUNT)):
        do.polygon([(x, 0), (x + W / 2, 0), (x + W / 2, H), (x, H)], fill=tint(colour, 0.92), color=None)
    do.segment((W / 2, 0), (W / 2, H), color="muted", width=0.8)
    for side in (0, W / 2):
        for x, y, turn in PLACES:
            spheres(do, mol, (x + side, y), 0.16, turn=turn)
    skeleton(symbols, mol, (W / 2, 2.6), 0.62)
    symbols.label((W / 2, 0.8), ch.terms({"C8H9NO2": 1}), pos="center")
