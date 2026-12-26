"""F6, Chapter 6, fig:atw-half. The argument of 1808 with 4 particles in the place of 100."""

from _f6_06 import FULL, GREY, INK, SLIP, SOURCE, W, ball, figure, group, half, page, say


R = 0.2
SPOTS = ((0.55, 1.35), (1.5, 1.4), (0.6, 0.5), (1.5, 0.55))


def jar(c, x, y, colour=INK):
    c.rounded_rect(x, y, x + 2.05, y + 1.9, 0.08, color=colour, width=1.1, fill="#FBFCFD")


@figure("f6-06-half-a-particle", size=(FULL, 3.25), aspect="auto", kind="particles",
        alt="On the left a box with four particles of azote and a box with four of oxygen, one volume each. An arrow goes to two "
            "volumes of nitrous gas, drawn twice. In the upper row there is stuff for four pairs, two in each box: half as many "
            "particles as before. In the lower row each box has four pairs, eight in all, and each pair is made of two halves.")
def half_a_particle(c):
    page(c, FULL, 3.25)
    for y, name, words in ((4.45, "N", "1 volume of azote"), (1.35, "O", "1 volume of oxygen")):
        jar(c, 0.3, y)
        for u, v in SPOTS:
            ball(c, 0.3 + u, y + v, name, R + 0.03)
        say(c, 0.3, y - 0.32, words, pos="right")
    say(c, 1.32, 3.77, "+", size="large")
    c.arrow((2.9, 4.6), (4.0, 5.2), color=INK, width=1.7)
    c.arrow((2.9, 3.0), (4.0, 2.4), color=INK, width=1.7)
    x0 = 4.4
    say(c, x0, 7.75, r"\textbf{whole particles: the volumes are half empty}", pos="right", color=SOURCE)
    say(c, x0, 3.62, r"\textbf{full volumes: the particles are cut in two}", pos="right", color=SLIP)
    for k in range(2):
        jar(c, x0 + 2.25 * k, 5.4)
        for u, v in ((0.65, 1.3), (1.4, 0.55)):
            group(c, x0 + 2.25 * k + u, 5.4 + v, ["N", "O"], R + 0.03)
        jar(c, x0 + 2.25 * k, 1.35)
        for u, v in SPOTS:
            half(c, x0 + 2.25 * k + u - 0.02, 1.35 + v, "N", R + 0.05, -1)
            half(c, x0 + 2.25 * k + u + 0.02, 1.35 + v, "O", R + 0.05, 1)
        say(c, x0 + 2.25 * k + 1.02, 5.08, "2 pairs", color=GREY)
        say(c, x0 + 2.25 * k + 1.02, 1.03, "4 pairs", color=GREY)
    say(c, W - 4.35, 6.85, ["There is stuff for 4 pairs.", "Two volumes have 4 particles,", "and one volume had 4 before."], pos="right", lead=0.46)
    say(c, W - 4.35, 2.8, ["Equal numbers ask for 8 pairs.", "Then each particle must give", "a half to two of them."], pos="right", lead=0.46)
    say(c, x0, 0.4, "2 volumes of nitrous gas, as the tube shows", pos="right", color=GREY)
