"""A2, Chapter 10, fig:crs-two-and-three. How far the CH3 G of linalool reaches."""

from _a2_10 import CARBON, FULL, GREY, HMBC, HSQC, PLACE, STRUT, drawn, figure, jump, page, tag, tint

FAR = {"G": 1, "E": 2, "A": 3, "F": 3, "D": 4, "I": 4, "C": 5, "B": 6, "H": 7, "J": 7}
INK = {1: HSQC, 2: HMBC, 3: HMBC}


@figure("a2-10-two-and-three-bonds", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="The skeleton of linalool with the letters of its carbon lines. The CH3 G has a green mark and the number 1. The carbon atom "
            "E has the number 2 in orange. A, F have the number 3 in orange, with dashed arrows from G. The oxygen atom has a 3 too, "
            "but no spot. D and I have a grey 4, C a grey 5, and B, H and J more.")
def reach(c):
    page(c, FULL, 3.1)
    d = drawn(c, "linalool", 6.6, 4.65, 1.95)
    for n, k in FAR.items():
        p = d.atom(PLACE[n])
        if k <= 3:
            c.circle(p, 0.3, n=48, color=INK[k], fill=tint(INK[k], 0.75), width=1.4)
            c.text(p, STRUT + str(k), color=INK[k])
        else:
            c.circle(p, 0.24, n=48, color=GREY, fill="white", width=0.8)
            c.text(p, STRUT + str(k), color="mutedtext")
    for n, angle in (("G", 90), ("E", 210), ("A", 80), ("F", 90), ("D", 20), ("I", 260), ("C", 90), ("B", 215), ("H", 180), ("J", 180)):
        tag(c, d, PLACE[n], n, angle, 0.58, CARBON)
    jump(c, d, 8, 10, "HMBC", 0.55, (0.36, 0.36))
    jump(c, d, 8, 6, "HMBC", -0.55, (0.36, 0.36))
    c.text((0.3, 0.6), STRUT + "bonds from the H of G", pos="right", gap=0, color="mutedtext")
    for k, (n, ink, words) in enumerate(((1, HSQC, "HSQC"), (2, HMBC, "HMBC"), (3, HMBC, "HMBC"), (4, GREY, "mostly none"))):
        x = 4.6 + 1.95 * k
        c.circle((x, 0.6), 0.26, n=48, color=ink, fill=tint(ink, 0.75) if k < 3 else "white", width=1.2)
        c.text((x, 0.6), STRUT + str(n), color=ink if k < 3 else "mutedtext")
        c.text((x + 0.38, 0.6), STRUT + words, pos="right", gap=0, color="mutedtext")
