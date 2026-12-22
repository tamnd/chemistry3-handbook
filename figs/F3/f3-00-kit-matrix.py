"""F3, The kit and the safety page, fig:f3-kit-matrix. Which home lab uses which thing, and how much the volume uses in all."""

from _f3_00 import SCALES, materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
ALL = list(range(1, 14))


def used(*names):
    return sorted({ch for n in names for ch in STUFF.get(n, {})})


def most(name):
    return int(max(STUFF[name].values()))


GROUPS = [("to weigh and to fill", [("kitchen scale, step 1 g", SCALES["kitchen"], "1"), ("pocket scale, step 0.01 g", SCALES["pocket"], "1"),
                                    ("syringe, 10 mL, no needle", used("syringe"), str(most("syringe"))),
                                    ("measuring jug, 500 mL", used("measuring-jug"), "1")]),
          ("from the kitchen", [("water", used("water"), ""), ("coins", used("coin"), str(most("coin"))),
                                ("table salt", used("salt"), f"{sum(STUFF['salt'].values()):.0f} g"), ("tea bags", used("tea-bag"), str(most("tea-bag"))),
                                ("foil, in pieces", used("aluminium-foil"), str(most("aluminium-foil"))), ("paper bags", used("paper-bag"), str(most("paper-bag"))),
                                ("weak magnet", used("magnet"), str(most("magnet")))]),
          ("from other shops", [("modelling clay", used("clay"), f"{most('clay')} g"), ("gloves", used("gloves"), "a pair each"),
                                ("safety glasses", [ch for ch in ALL if ch not in (2, 10, 12)], "one each")])]
DX, DY = 0.5, 0.41


@figure("f3-00-kit-matrix", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A table of dots with fourteen things of the kit in three groups against the thirteen chapters. The kitchen scale serves in "
            f"Chapters {', '.join(map(str, SCALES['kitchen']))}, the pocket scale in Chapters {', '.join(map(str, SCALES['pocket']))}, the syringe in "
            f"Chapters {', '.join(map(str, used('syringe')))}. Tea bags, foil, paper bags, a magnet, clay and gloves serve in one chapter each. "
            "Safety glasses serve in all chapters except 2, 10 and 12.")
def matrix(c):
    for ch in ALL:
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
            for ch in ALL:
                c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
            k += 1
    c.view(-4.8, 8.9, -(k + 0.3) * DY, 0.75)
