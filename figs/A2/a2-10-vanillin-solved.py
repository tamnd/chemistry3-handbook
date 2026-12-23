"""A2, Chapter 10, fig:crs-vanillin-solved. The ring of vanillin with the letters of its lines and the threads."""

from _a2_10 import COSY, FULL, HMBC, PROTON, STRUT, drawn, figure, jump, page, tag


@figure("a2-10-vanillin-solved", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="The skeleton of vanillin with the letters: A at the CHO, D, E, F, B, C, G around the ring, H at the OCH3. A blue thread joins E and F. Dashed "
            "arrows go from A to E and to G, from E to B and to G, from G to B and to E, from F to C, and from H to C.")
def solved(c):
    page(c, FULL, 3.4)
    d = drawn(c, "vanillin", 6.0, 4.3, 2.0)
    for atom, n, angle in ((6, "A", 60), (10, "B", 205), (3, "C", 150), (5, "D", 300), (8, "E", 30), (9, "F", 90), (4, "G", 270), (1, "H", 180)):
        tag(c, d, atom, n, angle, 0.4)
    jump(c, d, 8, 9, "COSY", -0.3, (0.15, 0.15), both=True)
    for a, b, up in ((6, 8, -0.45), (6, 4, 0.55), (8, 10, 0.3), (4, 10, -0.3), (9, 3, 0.3), (1, 3, -0.6)):
        jump(c, d, a, b, "HMBC", up, (0.17, 0.22))
    c.segment((10.2, 6.9), (11.0, 6.9), color=COSY, width=1.8)
    c.text((11.15, 6.9), STRUT + "COSY", pos="right", gap=0, color="mutedtext")
    c.arrow((10.2, 6.35), (11.0, 6.35), color=HMBC, width=1.6, dash="dashed")
    c.text((11.15, 6.35), STRUT + "HMBC", pos="right", gap=0, color="mutedtext")
    c.text((11.6, 1.2), STRUT + "a on A, b on E,", color=PROTON)
    c.text((11.6, 0.7), STRUT + "c on G, d on F, e on H", color=PROTON)
