"""Q2, Chapter 2, fig:lev-mean-cloud. The mean cloud does not answer to the electron, and a real electron does."""
from _q2_02 import BACK, FULL, HF, INK, STRUT, WAVE, card, figure, lines, page, tint


@figure("q2-02-mean-cloud-and-real-push", size=(FULL, 2.6), kind="drawing",
        alt="Four small atoms with a nucleus in the middle. In the two on the left one electron is a point, first on the left and then on the right of the nucleus, and the cloud of the other electron is the same "
            "round cloud both times. In the two on the right the cloud lies on the side away from the electron.")
def clouds(c):
    page(c, FULL, 2.6)
    for x0, colour, head, foot in ((0.1, HF, "one determinant", "the cloud stays as it is"), (6.9, WAVE, "what electrons do", "the cloud makes room")):
        card(c, x0, 0.15, x0 + 6.45, 6.45, color=colour, width=1.0)
        c.text((x0 + 3.22, 5.95), STRUT + head, color=colour)
        c.text((x0 + 3.22, 0.6), STRUT + foot)
    for x, side, shift in ((1.75, -1, 0), (4.9, 1, 0), (8.55, -1, 0.42), (11.7, 1, -0.42)):
        colour = HF if shift == 0 else WAVE
        for r, k in ((1.45, 0.92), (1.15, 0.84), (0.85, 0.74), (0.55, 0.62)):
            c.circle((x + shift * (1.45 - r) / 0.9 + shift * 0.2, 3.3), r, fill=tint(colour, k), color=None, layer=BACK)
        c.circle((x, 3.3), 0.2, fill="white", color=INK, width=1.0)
        c.text((x, 3.3), "+", size="small")
        c.point((x + side * 0.95, 3.3), color=INK, r=3.4)
    lines(c, 3.33, 1.45, "the other electron as a cloud", color="muted", size="small")
    lines(c, 10.12, 1.45, "the other electron, given the first one", color="muted", size="small")
