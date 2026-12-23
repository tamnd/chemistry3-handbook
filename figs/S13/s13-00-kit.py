"""S13, The kit and the safety page, fig:s13-kit-matrix. Which home lab uses which thing."""

from _s13_00 import TITLES, materials
from chb.figlib import FULL, figure, tint

STUFF = materials()
ALL = sorted(TITLES)


def used(*names):
    chs = sorted({ch for n in names for ch in STUFF[n]})
    assert chs, names
    return chs


GROUPS = [("from the kitchen", [("dry beans", used("dry-beans"), "50 g"), ("coins of one kind", used("coin"), "20"), ("red cabbage", used("red-cabbage"), "50 g"),
                                ("sparkling water", used("sparkling-water"), "100 mL"), ("washing soda", used("washing-soda"), "1 g")]),
          ("from the pharmacy", [(r"iodine tincture, 2\,\%", used("iodine-tincture"), "15 drops"), ("vitamin C", used("vitamin-c"), "1 tablet"),
                                 ("gloves", used("gloves"), "a pair each"), ("safety glasses", used("safety-glasses"), "one each")]),
          ("from other shops", [("pocket scale, step 0.01 g", used("pocket-scale"), "1"), ("syringe, 5 mL, no needle", used("syringe"), "2"),
                                ("diffraction film", used("diffraction-film"), "1 piece"), ("modelling clay", used("clay"), "200 g"), ("balloons", used("balloon"), "3")])]
assert used("safety-glasses") == [1, 10, 11] and used("pocket-scale") == [4, 10] and used("syringe") == [10, 11]
DX, DY = 0.56, 0.41


@figure("s13-00-kit", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A table of dots with fourteen things of the kit in three groups against the twelve chapters. The pocket scale serves in Chapters 4 and 10, "
            "the syringes and the gloves in 10 and 11, the safety glasses in 1, 10 and 11. The beans serve in Chapter 4, the coins in 12, the cabbage, the "
            "sparkling water and the washing soda in 10, the iodine tincture and the vitamin C in 11, the film in 5, the clay in 2 and the balloons in 1.")
def matrix(c):
    for ch in ALL:
        c.text((ch * DX, 0.08), r"\strut " + str(ch), size="small")
    c.text((6.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((13 * DX, 0.08), r"\strut " + "how much", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-4.6, -(k + 0.7) * DY), r"\strut " + head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, chs, much) in enumerate(rows):
            y = -(k + 0.7) * DY
            if i % 2 == 0:
                c.polygon([(-4.7, y - DY / 2), (9.1, y - DY / 2), (9.1, y + DY / 2), (-4.7, y + DY / 2)], fill=tint("accent", 0.93), color=None)
            c.text((0.1, y), r"\strut " + name, pos="left", size="small", gap=0)
            c.text((13 * DX, y), r"\strut " + much, pos="right", size="small", gap=0)
            for ch in ALL:
                c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
            k += 1
    c.view(-4.8, 9.2, -(k + 0.3) * DY, 0.75)
