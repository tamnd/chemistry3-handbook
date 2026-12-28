"""S15, The kit and the safety rules, fig:s15-kit-matrix. Which home lab uses which thing."""

from _s15 import MARK, STRUT
from _s15_00 import TITLES, materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
ALL = sorted(TITLES)


def used(*names):
    chs = sorted({ch for n in names for ch in STUFF[n]})
    assert chs, names
    return chs


GROUPS = [("from the kitchen", [("baking soda", used("baking-soda"), "16 g"), (r"vinegar, 5\,\%", used("vinegar"), "250 mL"), ("table salt", used("salt"), "10 g"),
                                ("sugar", used("sugar"), "35 g"), ("dry beans", used("dry-beans"), "100 g"), ("egg", used("egg"), "1"),
                                ("red cabbage", used("red-cabbage"), "50 g"), ("food colour", used("food-colour"), "5 mL"),
                                ("coins of one kind", used("coin"), "20"), ("aluminium foil", used("aluminium-foil"), "4 pieces"),
                                ("paper bag", used("paper-bag"), "1"), ("coffee filter", used("coffee-filter"), "1"), ("measuring jug", used("measuring-jug"), "1"), ("wide plastic plate", used("plastic-dish"), "1")]),
          ("to buy", [("pocket scale, 0.01 g steps", used("pocket-scale"), "1"), ("safety glasses", used("safety-glasses"), "one each"),
                      ("gloves of nitrile", used("gloves"), "a pair each"), ("syringe, never with a needle", used("syringe"), "2"), ("washing soda", used("washing-soda"), "10 g")])]
SHOWN = {"baking-soda", "vinegar", "salt", "sugar", "dry-beans", "egg", "red-cabbage", "food-colour", "coin", "aluminium-foil", "paper-bag", "coffee-filter",
         "measuring-jug", "plastic-dish", "pocket-scale", "safety-glasses", "gloves", "syringe", "washing-soda"}
assert set(STUFF) - SHOWN == {"water", "paper"}                  # the caption says that they are not in the list


def most(name):
    """The largest number in the amounts of one thing."""
    return max(float(a.split()[0]) for a in STUFF[name].values())


assert [most(n) for n in ("baking-soda", "vinegar", "salt", "sugar", "syringe", "washing-soda", "food-colour")] == [16, 250, 10, 35, 2, 10, 5]
assert used("pocket-scale") == [1, 2, 3, 5, 6, 7, 8, 10, 11, 12] and used("safety-glasses") == [5, 6, 7, 8, 9, 10, 11]
DX, DY = 0.56, 0.365


@figure("s15-00-kit", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A table of dots with nineteen things in two groups against the twelve chapters. The pocket scale serves in Chapters 1, 2, 3, 5, 6, 7, 8, 10, 11 and 12, the safety "
            "glasses in 5 to 11, the baking soda in 3, 6, 7 and 11, the vinegar in 6, 7, 10 and 11, the salt in 3 and 8, the paper bag in 1 and 10, the syringe in 9 and 12. The other "
            "things serve once: coins and beans 1, foil 2, sugar 3, washing soda and gloves 5, coffee filter, jug and plastic plate 8, food colour 9, egg 10, red cabbage 11. Chapter 4 needs nothing of the list.")
def matrix(c):
    for ch in ALL:
        c.text((ch * DX, 0.08), STRUT + str(ch), size="small")
    c.text((6.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((13 * DX, 0.08), STRUT + "largest amount", pos="right", size="small", color="muted", gap=0)
    k = 0
    for head, rows in GROUPS:
        c.text((-4.6, -(k + 0.7) * DY), STRUT + head, pos="right", size="small", color=MARK, gap=0)
        k += 1
        for i, (name, chs, much) in enumerate(rows):
            y = -(k + 0.7) * DY
            if i % 2 == 0:
                c.polygon([(-4.7, y - DY / 2), (9.9, y - DY / 2), (9.9, y + DY / 2), (-4.7, y + DY / 2)], fill=tint(MARK, 0.93), color=None)
            c.text((0.1, y), STRUT + name, pos="left", size="small", gap=0)
            c.text((13 * DX, y), STRUT + much, pos="right", size="small", gap=0)
            for ch in ALL:
                c.point((ch * DX, y), color=MARK if ch in chs else "light", r=2.0 if ch in chs else 0.8)
            k += 1
    c.view(-4.8, 10.0, -(k + 0.3) * DY, 0.75)
