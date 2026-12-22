"""F4, Chapter 6, fig:dep-three-views. L-Alanine as a powder, as a model, and as a drawing with wedges."""

from _f4_06 import hand

from chb.figlib import FULL, figure, models, molecules
from chb.figlib import chem as ch
from chb.figlib import style

COLOURS = "real"
W, H = 4.36, 4.4


@figure("f4-06-three-views-depth", size=(FULL, 2.25), panels=3, kind="three-views",
        alt="Three views of L-alanine. What you see: white crystals in a dish. What the particles do: a model of one molecule "
            "with 3 carbon, 1 nitrogen, 2 oxygen and 7 hydrogen atoms. What the symbols say: a carbon with plain lines to CH3 "
            "and COOH, a full wedge to NH2 and a broken wedge to H.")
def three_views_depth(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    for x, y, a, b in ((1.0, 1.25, 0.5, 0.24), (1.5, 1.3, 0.62, 0.26), (2.1, 1.22, 0.56, 0.25), (2.7, 1.3, 0.6, 0.24), (3.2, 1.22, 0.45, 0.2),
                       (1.3, 1.62, 0.52, 0.24), (1.9, 1.7, 0.6, 0.27), (2.5, 1.68, 0.55, 0.24), (1.75, 2.08, 0.5, 0.24), (2.25, 2.1, 0.46, 0.22)):
        see.path([(x - a / 2, y - b / 2), (x + a / 2 - 0.1, y - b / 2), (x + a / 2, y), (x + a / 2 - 0.1, y + b / 2), (x - a / 2, y + b / 2),
                  (x - a / 2 - 0.1, y)], color="muted", width=0.6, closed=True, fill="#FBFCFD")
        see.segment((x - a / 2, y + 0.02), (x + a / 2, y + 0.02), color="light", width=0.5)
    see.path([(0.35, 1.45), (0.7, 1.0), (3.65, 1.0), (4.0, 1.45)], width=1.2)
    see.text((W / 2, 0.45), "white crystals", color="mutedtext")
    mol = molecules.structure("structures/alanine-l.yaml")
    models.molecule(do, mol, turn=20, tilt=20, scale=0.72, at=(W / 2 + 0.1, 2.35))
    do.fixed = 0
    hand(symbols, (W / 2 - 0.05, 2.65), {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, want="L", size=1.05)
    symbols.text((W / 2, 0.45), "lines and wedges", color="mutedtext")
