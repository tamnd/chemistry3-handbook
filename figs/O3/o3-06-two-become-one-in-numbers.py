"""O3, Chapter 6: two become one in numbers."""

from _o3_06 import ACID, CHLORIDE, GREY, IN, NITRO, OUT, PASS, PLAIN, STRUT, Eyring, page, tint, warmed, words

from chb.figlib import FULL, figure


@figure("o3-06-two-become-one-in-numbers", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Six rows with entropies of activation in joule per mole and kelvin. tert-Butyl chloride in ethanol with water, minus 27. Then hydroxide with the "
            "nitro ester, minus 89, hydroxide with the plain ester, minus 96, and water with acid and the plain ester, minus 107. Two "
            "Diels-Alder reactions, minus 142 and minus 153, stand farthest on the left.")
def two_become_one_in_numbers(c):
    page(c, FULL, 2.35)
    rows = [("the chloride, one molecule", CHLORIDE, OUT), ("nitro ester with hydroxide", NITRO, IN),
            ("plain ester with hydroxide", PLAIN, IN), ("plain ester with water and acid", ACID, IN),
            ("Diels-Alder reaction III", warmed("III"), PASS), ("Diels-Alder reaction II", warmed("II"), PASS)]
    x = lambda s: 13.0 + s * 7.0 / 170
    for s in (-150, -100, -50, 0):
        c.segment((x(s), 0.95), (x(s), 5.6), color=tint(GREY, 0.65), width=0.5)
        c.text((x(s), 0.65), STRUT + (f"$-{-s}$" if s else "0"), color="mutedtext")
    words(c, x(-85), 0.2, "$\\Delta S^\\ddagger$, J/(mol K)")
    values = []
    for k, (name, data, colour) in enumerate(rows):
        y, v = 5.2 - 0.76 * k, Eyring(data).ds
        values.append(round(v))
        words(c, 5.6, y, name, pos="left")
        c.segment((x(v), y), (x(0), y), color=tint(colour, 0.45), width=2.4)
        c.circle((x(v), y), 0.1, fill=colour, color=colour, width=0.6)
        c.text((x(v) + 0.1, y + 0.27), f"$-{-round(v)}$", color=colour, pos="right", gap=0)
    assert values == [-27, -89, -96, -107, -142, -153], values
