"""S14, The kit and the safety page, fig:s14-kit-matrix. Which home lab uses which thing."""

from _s14_00 import TITLES, materials
from chb.figlib import FULL, figure, tint

STUFF = materials()
ALL = sorted(TITLES)


def used(*names):
    chs = sorted({ch for n in names for ch in STUFF[n]})
    assert chs, names
    return chs


GROUPS = [("from the kitchen", [("table salt, 5 g each time", used("salt"), "10 g"), ("sugar, starch", used("sugar", "starch"), "5 g each"),
                                ("cooking oil", used("vegetable-oil"), "200 mL"), ("ice cubes", used("ice"), "100 g"), ("coins of one kind", used("coin"), "20"),
                                ("toothpicks", used("toothpicks"), "20"), ("paper clips of steel", used("paper-clips"), "10")]),
          ("from the pharmacy", [("Epsom salt, 5 g each time", used("epsom-salt"), "10 g"), (r"rubbing alcohol, 70\,\%", used("rubbing-alcohol"), "5 mL"),
                                 ("safety glasses", used("safety-glasses"), "one each")]),
          ("from other shops", [("one weak magnet, 3 cm wide", used("magnet"), "1"), ("modelling clay", used("clay"), "200 g"), ("balloons", used("balloon"), "12"),
                                ("diffraction film, old disc", used("diffraction-film", "old-disc"), "1 each"), ("LED and resistor", used("led", "resistor"), "1 each"),
                                ("two 1.5 V cells", used("battery-1-5-v"), "2"), ("thermometer, metal tip", used("thermometer"), "1"),
                                ("clean sand", used("sand"), "10 g")])]
assert used("safety-glasses") == [2, 5, 6, 9, 10, 11, 12] and used("vegetable-oil") == [5, 10, 12] and used("led") == used("battery-1-5-v") == [3, 12]
assert (STUFF["balloon"], STUFF["paper-clips"]) == ({5: "2 pieces", 6: "10 pieces"}, {1: "10 pieces", 12: "4 pieces"})
DX, DY = 0.56, 0.365


@figure("s14-00-kit", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A table of dots with eighteen things of the kit in three groups against the twelve chapters. The safety glasses serve in Chapters 2, 5, 6, 9, 10, 11 "
            "and 12, the cooking oil in 5, 10 and 12, the table salt and the Epsom salt in 2 and 12, the balloons in 5 and 6, the paper clips in 1 and 12, the LED, the "
            "resistor and the cells in 3 and 12. The other things serve once: magnet 1, film and disc 3, clay and toothpicks 4, coins 8, alcohol and thermometer 9, "
            "ice 10, sugar, starch and sand 12. Chapter 7 needs nothing but paper.")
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
