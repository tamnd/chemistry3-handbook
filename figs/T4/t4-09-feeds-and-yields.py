"""T4, Chapter 9, fig:crk-feeds-and-yields. What 100 kg of three feeds give, as bars cut into pieces."""

from _t4_09 import FULL, GOOD, GREY, SOOT, STEAM, YIELDS, figure, page, says, tint, words

H = 2.9
INK = {"ethene": GOOD, "propene": "#6D28D9", "C4": "#B45309", "methane": "#465B73", "hydrogen": STEAM, "the rest": SOOT}
NAME = {"C4": "four carbons"}


@figure("t4-09-feeds-and-yields", size=(FULL, H), kind="graph",
        alt="Three bars of 100 kilograms each. Ethane gives 76 of ethene and only small pieces of other things. Propane gives 42 of ethene, 16 of propene "
            "and 28 of methane. Naphtha gives 31 of ethene, 16 of propene, 9 of molecules with four carbon atoms, 17 of methane, 2 of hydrogen and 25 of "
            "the rest.")
def views(c):
    page(c, FULL, H)
    x0, k = 2.0, 0.11
    for i, feed in enumerate(("ethane", "propane", "naphtha")):
        y = 4.75 - 1.55 * i
        part = {n: YIELDS[feed][n] for n in ("ethene", "propene", "C4", "methane", "hydrogen")}
        part["the rest"] = 100 - sum(part.values())
        words(c, x0 - 0.2, y, feed, pos="left")
        x = x0
        for name, n in part.items():
            c.polygon([(x, y - 0.42), (x + k * n, y - 0.42), (x + k * n, y + 0.42), (x, y + 0.42)], fill=tint(INK[name], 0.55), color=INK[name], width=0.9)
            if n >= 4:
                words(c, x + k * n / 2, y, str(n))
            else:
                words(c, x + k * n / 2, y - 0.62, str(n), colour=GREY)
            x += k * n
        assert abs(x - x0 - 100 * k) < 1e-6
    for i, name in enumerate(INK):
        x, y = 2.0 + 3.8 * (i % 3), 6.75 - 0.5 * (i // 3)
        c.polygon([(x, y - 0.13), (x + 0.3, y - 0.13), (x + 0.3, y + 0.13), (x, y + 0.13)], fill=tint(INK[name], 0.55), color=INK[name], width=0.9)
        words(c, x + 0.42, y, NAME.get(name, name), pos="right")
    says(c, 13.0, 0.3, r"measured in plants, in \% by mass")
