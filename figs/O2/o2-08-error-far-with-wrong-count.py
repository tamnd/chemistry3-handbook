"""O2, Chapter 8, fig:mic-wrong-count. An attack at the alpha carbon leaves the minus where no C=O can take it over."""

from _o2_08 import FULL, S, cross, door, figure, general, go, hook, page, panel, say, tint

H = 2.1
XY = {3: (-2 * S, 0), 2: (-S, -0.5), 1: (0, 0), 4: (0, 1), 5: (S, -0.5)}
RED = "#BE123C"


@figure("o2-08-error-far-with-wrong-count", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two fields. Left, struck out with a red cross: RS is bound to the alpha carbon, and a pair with a minus stands on the beta carbon, two bonds away from the C=O. Right, with a green hook: RS is bound to the beta carbon, a C=C stands between the alpha carbon and the C-O carbon, and the minus is on oxygen.")
def wrong(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.05, 6.65, 5.28)
    panel(c, 6.8, 0.05, 13.41, 5.28)
    _, at = general(c, "[CH2-:3][CH:2]([S:10][CH3:11])[C:1](=[O:4])[CH3:5]", 3.4, 3.0, xy=XY | {10: (-S, -1.5), 11: (-2 * S, -2)}, names={11: "R"}, pairs=[3, 4, 10], bond=0.86, letters=[3], h={3: "left"},
                    middle=True)
    say(c, at(2)[0] + 0.12, at(2)[1] + 0.4, r"$\alpha$", "mutedtext")
    say(c, at(3)[0] + 0.12, at(3)[1] - 0.45, r"$\beta$", "mutedtext")
    say(c, 3.35, 0.42, "the minus is left alone on beta", RED)
    cross(c, 6.1, 4.75, 0.24, RED, 2.4)
    _, at = general(c, "[S:10]([CH3:11])[CH2:3][CH:2]=[C:1]([O-:4])[CH3:5]", 10.1, 3.0, xy=XY | {10: (-3 * S, -0.5), 11: (-4 * S, 0)}, names={11: "R"}, pairs=[4, 10], bond=0.86, middle=True)
    say(c, at(2)[0], at(2)[1] - 0.4, r"$\alpha$", "mutedtext")
    say(c, at(3)[0], at(3)[1] + 0.4, r"$\beta$", "mutedtext")
    say(c, 10.1, 0.42, "the minus reaches oxygen", "#0F6868")
    hook(c, 12.85, 4.75, 0.24)
