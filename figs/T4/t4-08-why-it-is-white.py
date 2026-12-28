"""T4, Chapter 8: light in two films with the same number of grains"""

from _t4_08 import ENERGY, GREY, INDEX, one_face, page, panel, SALT_INK, says, tint, TITAN_INK, words

from chb.figlib import FULL, figure

H = 2.8


@figure("t4-08-why-it-is-white", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two films side by side with the same number of round grains, light coming from above. Left: rutile, index 2.61, 7.3 percent of the light turns back at each face; thick arrows leave upwards and a thin one goes through. Right: zinc oxide, index 2.02, 2.2 percent at each face; thin arrows leave upwards and a thick one goes through.")
def f(c):
    page(c, FULL, H)
    SPOTS = ((0.7, 2.75), (1.8, 2.45), (2.9, 2.8), (4.0, 2.4), (5.1, 2.75), (1.2, 1.7), (2.35, 1.55), (3.45, 1.75), (4.55, 1.5), (5.4, 1.8), (0.65, 0.75), (1.75, 0.65), (2.9, 0.8), (3.95, 0.6), (5.0, 0.8))
    for x0, name, ink, faces in ((0.2, "rutile", TITAN_INK, 7.3), (7.1, "zinc oxide", SALT_INK, 2.2)):
        share = one_face(INDEX[name])
        assert round(100 * share, 1) == faces
        panel(c, x0, 1.5, x0 + 6.1, 4.8, GREY, k=0.94)
        for x, y in SPOTS:
            c.circle((x0 + x, 1.5 + y), 0.29, fill=tint(ink, 0.75), color=ink, width=0.9)
        back, on = (3.4, 0.9) if name == "rutile" else (1.3, 2.9)
        ways = ([(1.0, 6.2), (1.7, 4.2), (2.35, 6.0)], [(3.2, 6.2), (3.45, 3.54), (4.6, 6.0)], [(5.0, 6.2), (5.1, 4.54), (5.7, 6.0)])
        for w in ways:
            c.path([(x0 + a, b) for a, b in w[:2]], color=ENERGY, width=2.2)
            c.path([(x0 + a, b) for a, b in w[1:]], color=ENERGY, width=back / 1.5, arrow="->")
        c.path([(x0 + 3.45, 3.54), (x0 + 3.45, 2.96), (x0 + 3.1, 0.75)], color=ENERGY, width=on, arrow="->")
        words(c, x0 + 3.05, 6.65, f"{name}, $n = {INDEX[name]:.2f}$", colour=ink)
        words(c, x0 + 6.1, 1.05, f"{faces} \\% back", pos="left")
    says(c, 13.3, 0.35, "drawn, with computed shares")
