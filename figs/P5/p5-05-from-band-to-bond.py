"""P5, Chapter 5, fig:hcl-band-to-bond. The way from nineteen lines to one length."""

from _p5_05 import FULL, LIGHT, MR, SHAKE, STATE0, TURN, figure, length, page, say, says

from _p5_ideas import box, link

H = 2.7


@figure("p5-05-from-band-to-bond", size=(FULL, H), kind="drawing",
        alt="A chain of boxes. Nineteen lines, 2651.98 to 3045.07; then seventeen differences, 60.81 to 393.09; then two constants, 10.4405 and 10.1371; then the bottom of the valley, 10.592; then the length, 127.46 pm. The masses of the atoms come in at the last step.")
def draw(c):
    page(c, FULL, H)
    be = 1.5 * LIGHT[1] - 0.5 * LIGHT[2]
    a = box(c, 2.1, 5.6, 3.6, 1.3, ["19 lines", "2652 to 3045 cm⁻¹"], STATE0)
    b = box(c, 7.2, 5.6, 3.6, 1.3, ["17 differences", "61 to 393 cm⁻¹"], STATE0)
    d = box(c, 11.6, 5.6, 2.9, 1.3, [r"$\tilde B_0 = " + f"{LIGHT[1]:.3f}$", r"$\tilde B_1 = " + f"{LIGHT[2]:.3f}$"], TURN)
    e = box(c, 11.6, 2.4, 2.9, 1.3, [r"$\tilde B_\mathrm{e} = " + f"{be:.3f}$"], SHAKE)
    g = box(c, 6.2, 2.4, 4.0, 1.3, [r"$R_\mathrm{e} = 127.46\,\mathrm{pm}$"], TURN, strong=True)
    assert f"{length(MR[0], be):.2f}" == "127.46"
    m = box(c, 1.6, 2.4, 2.4, 1.3, ["the masses", "of H and Cl"])
    link(c, a, b)
    link(c, b, d)
    link(c, d, e)
    link(c, e, g)
    link(c, m, g)
    say(c, 4.65, 6.65, "pairs", pos="center", color="mutedtext")
    say(c, 9.55, 6.65, "two slopes", pos="center", color="mutedtext")
    say(c, 11.4, 4.1, "half a step back", pos="left", color="mutedtext")
    say(c, 9.2, 2.75, "a root", pos="center", color="mutedtext")
    says(c, 13.2, 0.45, "calculated from the measured lines, in cm⁻¹")
