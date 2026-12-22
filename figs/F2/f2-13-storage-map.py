"""F2, Chapter 13, fig:was-map. The ten bottles by group, in five cabinets. The moving figure is interactive/shelf-sorter."""

from _f2_13_store import ACID, GOOD, OXIDIZER, SOLID, SOLVENT, STEEL, bottle, pot, tint, tray, words

from chb.figlib import FULL, figure

COLOURS = "real"
CABINETS = [(["1", "liquids that burn"], SOLVENT), (["2", "acids"], ACID), (["3", "bases"], GOOD), (["4", "oxidizers"], OXIDIZER), (["5", "salts, solids"], SOLID)]


@figure("f2-13-storage-map", size=(FULL, 2.95), kind="drawing",
        alt="Five open cabinets side by side. 1, liquids that burn: acetone and hexane below, acetic acid in a tray of its own above. 2, acids, with a pipe for the air: phosphoric "
            "acid, and behind a wall nitric acid in a tray of its own. 3, bases: a jar of sodium hydroxide above, ammonia solution in a tray below. 4, oxidizers: hydrogen peroxide "
            "in a tray. 5, salts and solids: copper sulfate and sodium chloride.")
def store(c):
    c.view(0, 13.4, 0, 6.44)
    for i, (head, colour) in enumerate(CABINETS):
        x0 = 0.1 + 2.66 * i
        x1 = x0 + 2.52
        c.polygon([(x0, 0.3), (x1, 0.3), (x1, 5.6), (x0, 5.6)], fill=tint(colour, 0.93), color=STEEL, width=1.6)
        c.polygon([(x0, 4.95), (x1, 4.95), (x1, 5.6), (x0, 5.6)], fill=tint(colour, 0.7), color=STEEL, width=0.8)
        words(c, (x0 + x1) / 2, 5.27, head[1])
        c.segment((x0, 2.65), (x1, 2.65), color=STEEL, width=1.4)
    m = [1.36 + 2.66 * i for i in range(5)]
    tray(c, m[0] - 0.75, m[0] + 0.75, 2.75)
    bottle(c, m[0], 2.8, ["acetic", "acid"], ACID)
    tray(c, m[0] - 1.18, m[0] + 1.18, 0.4)
    bottle(c, m[0] - 0.59, 0.45, ["acetone"], SOLVENT, w=1.0)
    bottle(c, m[0] + 0.59, 0.45, ["hexane"], SOLVENT, w=1.0)
    c.segment((m[1] + 0.02, 0.3), (m[1] + 0.02, 2.65), color=STEEL, width=1.8)
    tray(c, m[1] - 1.18, m[1] - 0.06, 0.4)
    bottle(c, m[1] - 0.62, 0.45, ["phosphoric", "acid"], ACID, w=0.98, size="tiny")
    tray(c, m[1] + 0.1, m[1] + 1.18, 0.4)
    bottle(c, m[1] + 0.64, 0.45, ["nitric", "acid"], ACID, w=0.92)
    c.path([(m[1], 5.6), (m[1], 6.05), (m[1] + 0.6, 6.05)], color=STEEL, width=4.0)
    c.arrow((m[1] + 0.75, 6.05), (m[1] + 1.35, 6.05), color=STEEL, width=1.1)
    words(c, m[1] + 1.45, 6.05, "its own ventilation", pos="right", color="muted")
    pot(c, m[2], 2.7, ["sodium", "hydroxide"], GOOD)
    tray(c, m[2] - 0.75, m[2] + 0.75, 0.4)
    bottle(c, m[2], 0.45, ["ammonia", "solution"], GOOD)
    tray(c, m[3] - 0.75, m[3] + 0.75, 0.4)
    bottle(c, m[3], 0.45, ["hydrogen", "peroxide"], OXIDIZER)
    pot(c, m[4] - 0.62, 2.7, ["copper", "sulfate"], SOLID, w=1.0)
    pot(c, m[4] + 0.62, 2.7, ["sodium", "chloride"], SOLID, w=1.0)
