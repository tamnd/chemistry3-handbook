"""F4, Chapter 11, fig:han-three-views. The carvone of spearmint and of caraway: two oils, two models, two drawings."""

from _f4_11 import in_space, letter, lying
from _f4_skel import skeleton

from chb.figlib import FULL, figure, models, molecules, style
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.36, 5.3


def bottle(c, x, y, words):
    """A small brown bottle with a white label."""
    c.path([(x - 0.88, y), (x + 0.88, y), (x + 0.88, y + 1.5), (x + 0.3, y + 1.8), (x + 0.3, y + 2.1), (x - 0.3, y + 2.1), (x - 0.3, y + 1.8),
            (x - 0.88, y + 1.5)], closed=True, fill="#B87B3D", color="ink", width=1.0)
    c.path([(x - 0.42, y + 2.1), (x + 0.42, y + 2.1), (x + 0.42, y + 2.5), (x - 0.42, y + 2.5)], closed=True, fill="#3A3D42", color="ink", width=0.8)
    c.path([(x - 0.88, y + 0.3), (x + 0.88, y + 0.3), (x + 0.88, y + 1.2), (x - 0.88, y + 1.2)], closed=True, fill="white", color="ink", width=0.6)
    c.text((x, y + 0.92), "oil of", pos="center")
    c.text((x, y + 0.55), words, pos="center")


@figure("f4-11-three-views-carvone", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of the two carvones. What you see: two brown bottles, oil of spearmint and oil of caraway. What the particles "
            "do: two models that are mirror images. What the symbols say: two equal skeletal formulas, with a broken wedge for the first "
            "and a full wedge for the second.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    bottle(see, 1.13, 1.4, "spearmint")
    bottle(see, 3.23, 1.4, "caraway")
    see.text((W / 2, 0.45), "two oils, two smells", color="mutedtext")
    r, s = molecules.structure("structures/carvone-r.yaml"), molecules.structure("structures/carvone-s.yaml")
    xyz = lying(r, turn=15, tilt=-35)
    for mol, y, want, places in ((r, 3.95, "R", xyz), (s, 1.85, "S", xyz * (1, -1, 1))):
        assert letter(mol, 5) == in_space(mol, 5, places) == want
        models.molecule(do, mol, scale=0.4, at=(W / 2, y), xyz=places)
        skeleton(symbols, mol, (W / 2, y), 0.62)
    do.segment((0.25, 2.9), (W - 0.25, 2.9), color="muted", width=0.8, dash="dashed")
    do.fixed = 0
    symbols.fixed = 0
    do.text((W / 2, 0.45), "a pair of mirror images", color="mutedtext")
    symbols.text((W / 2, 0.45), "one wedge is different", color="mutedtext")
