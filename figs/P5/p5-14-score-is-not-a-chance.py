"""P5, Chapter 14, fig:unk-score. The match numbers of carbon monoxide and of water while the air of the room comes in."""

from _p5_14 import BANDS, BLUE, BROWN, FULL, Frame, base, coarse, figure, match, noisy, page, say, says, side

H = 2.7
X = [0.05 * k for k in range(31)]
CURVES = {g: [match(noisy(coarse("CO"), 0.03, 7, w), coarse(g)) for w in X] for g in ("CO", "H2O", "N2O")}
CROSS = next(w for w, a, b in zip(X, CURVES["CO"], CURVES["H2O"]) if b > a)
assert 0.4 < CROSS < 0.51, CROSS


@figure("p5-14-score-is-not-a-chance", size=(FULL, H), kind="graph",
        alt="Match numbers against the amount of water of the room. The solid curve of carbon monoxide begins at 0.98 and falls to 0.30. The dashed curve of water begins near zero and rises to 0.95. They cross where the water is about half as strong as the gas. Nitrous oxide stays near 0.2.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 1.5), (0, 1.05), (1.2, 1.15, 9.6, 5.8))
    for g, colour, dash, words in (("CO", BLUE, "solid", "carbon monoxide"), ("H2O", BROWN, "dashed", "water"), ("N2O", "ink", "dotted", "nitrous oxide")):
        c.path([f(w, max(0, s)) for w, s in zip(X, CURVES[g])], color=colour, width=1.5, dash=dash)
        say(c, *(f(1.5, CURVES[g][-1]) + (0.15, 0)), words, color=colour)
    base(c, f, "water band against the band of the gas", (0, 0.5, 1, 1.5))
    side(c, f, "", (0, 0.5, 1))
    say(c, 0.1, 6.5, "match number")
    say(c, 13.3, 6.5, "In the tube is carbon monoxide, all the time.", pos="left", color="mutedtext")
    says(c, 13.3, 0.3, "calculated")
