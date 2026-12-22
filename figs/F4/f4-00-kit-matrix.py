"""F4, The kit and the safety page, fig:f4-kit-matrix. Which home lab uses which thing, and how much of it the volume uses in all.

The amounts of clay and toothpicks are the sums over the labs (_f4_00.py), rounded up, for one run of each lab."""

from _f4_00 import MODELS, check_models

from chb.figlib import FULL, figure, tint

check_models()
CLAY, PICKS = (sum(v[k] for v in MODELS.values()) for k in (0, 1))
assert (CLAY, PICKS) == (490, 79)
GROUPS = [("from the desk", [("paper and a pencil", list(range(2, 14)), ""), ("scissors", [3, 6, 10], ""), ("coins", [7], "16"),
                             ("closed packages with labels", [1, 13], "")]),
          ("for the models", [("clay in five colours", sorted(MODELS), "500 g"), ("wooden toothpicks", sorted(MODELS), "80"),
                              ("a small mirror", [11], "1"), ("safety glasses", [1, *sorted(MODELS)], "one each")]),
          ("for one lab only", [("vinegar, 5\\%", [1], "200 mL"), ("baking soda", [1], "2 g"), ("washing soda", [1], "2 g"),
                                ("gloves and a pocket scale", [1], ""), ("spearmint and caraway", [11], "4 g each")])]
ALT = ("A table of dots with thirteen things of the kit in three groups against the thirteen chapters. Paper and a pencil serve in "
       "Chapters 2 to 13. Clay and toothpicks serve in Chapters 4, 6, 8 and 11. Vinegar, the two sodas, the gloves and the scale serve "
       "in Chapter 1 only.")
DX, DY = 0.5, 0.41


@figure("f4-00-kit-matrix", size=(FULL, 2.95), aspect="auto", kind="map", alt=ALT)
def matrix(c):
    for ch in range(1, 14):
        c.text((ch * DX, 0.08), str(ch), size="small")
    c.text((7 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((14 * DX, 0.08), "all labs", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        y = -(k + 0.7) * DY
        c.text((-4.6, y), head, pos="right", size="small", color="accent", gap=0)
        k += 1
        for i, (name, chs, much) in enumerate(rows):
            y = -(k + 0.7) * DY
            if i % 2 == 0:
                c.polygon([(-4.7, y - DY / 2), (8.8, y - DY / 2), (8.8, y + DY / 2), (-4.7, y + DY / 2)], fill=tint("accent", 0.93),
                          color=None)
            c.text((0.1, y), name, pos="left", size="small", gap=0)
            if much:
                c.text((14 * DX, y), much, pos="right", size="small", gap=0)
            for ch in range(1, 14):
                c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
            k += 1
    c.view(-4.8, 8.9, -(k + 0.3) * DY, 0.75)
