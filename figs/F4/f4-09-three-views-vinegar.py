"""F4, Chapter 9, fig:grp-three-views. Vinegar on the table, its molecules among water, and the drawing with two names."""

from _f4_groups import ending, has, marked, spheres

from chb.figlib import FULL, figure, molecules, style, tint
from chb.figlib import chem as ch

COLOURS = "real"
W, H = 4.1, 4.2
ACID = has(molecules.structure("structures/ethanoic-acid.yaml"), "acid")
MODEL = molecules.structure("structures/acetic-acid.yaml")
WATER = molecules.structure("structures/water.yaml")
assert ACID.formula == MODEL.formula == "C2H4O2"


@figure("f4-09-three-views-vinegar", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of vinegar. What you see: a glass bottle with a clear liquid and the word vinegar. What the particles do: one molecule of "
            "ethanoic acid among many molecules of water, drawn with full balls. What the symbols say: the skeleton with the acid group "
            "marked, the formula CH3COOH and the names acetic acid and ethanoic acid.")
def three_views_vinegar(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    x, y = W / 2, 0.85
    see.path([(x - 0.72, y), (x + 0.72, y), (x + 0.72, y + 1.75), (x + 0.24, y + 2.2), (x + 0.24, y + 2.65), (x - 0.24, y + 2.65), (x - 0.24, y + 2.2),
              (x - 0.72, y + 1.75)], fill=tint("#94A3B8", 0.8), width=1.1, closed=True)
    see.rounded_rect(x - 0.32, y + 2.65, x + 0.32, y + 2.95, 0.05, fill="#64748B", width=0.8)
    see.rounded_rect(x - 0.72, y + 0.45, x + 0.72, y + 1.35, 0.03, fill="white", width=0.7)
    see.text((x, y + 1.08), r"\strut Vinegar")
    see.text((x, y + 0.7), r"\strut 5\,\%", color="mutedtext")
    see.text((x, 0.42), "a sour, clear liquid", color="mutedtext")
    s = 0.24
    spheres(do, MODEL, (2.05, 2.35), scale=s, turn=0, tilt=0)
    for px, py, turn, tilt in ((0.62, 3.55, 0, 10), (1.72, 3.62, 80, 40), (2.85, 3.5, 200, 20), (3.5, 2.75, 40, 70), (3.45, 1.75, 120, 30),
                               (0.6, 2.45, 260, 20), (0.65, 1.45, 30, 50), (1.65, 1.2, 150, 10), (2.7, 1.2, 300, 60)):
        spheres(do, WATER, (px, py), scale=s, turn=turn, tilt=tilt)
    do.text((W / 2, 0.42), "one acid, much water", color="mutedtext")
    marked(symbols, ACID, (W / 2, 2.85), bond=0.85, r=0.24)
    symbols.text((W / 2, 1.6), r"$\mathrm{CH_3COOH}$")
    ending(symbols, (W / 2, 1.05), "ethanoic acid", "oic acid", "acid")
    symbols.text((W / 2, 0.42), "also: acetic acid", color="mutedtext")
