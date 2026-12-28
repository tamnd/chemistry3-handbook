"""Q2, Chapter 6, fig:ens-four-gases. The four gases of the shift at one scale, with what goes into the sums."""

from _q2_06 import FULL, GREY, SMALL, TURN, figure, num, page, solid, words

H = 2.2
ROWS = (("carbon-monoxide", "CO", "CO", 1, 1), ("water", r"H$_2$O", "OHH", 2, 3), ("carbon-dioxide", r"CO$_2$", "COO", 2, 4), ("hydrogen", r"H$_2$", "HH", 2, 1))
MASS = [sum(num.MASS[a] for a in s) for _, _, s, _, _ in ROWS]
assert [f"{m:.2f}" for m in MASS] == ["28.01", "18.02", "44.01", "2.02"] and abs(MASS[0] + MASS[1] - MASS[2] - MASS[3]) < 1e-9


@figure("q2-06-gases-of-the-shift", size=(FULL, H), kind="molecule-3d",
        alt="Four molecules at one scale: carbon monoxide plus water gives carbon dioxide plus hydrogen. Under them stand the mass, the number of equal turns and the number of waves: 28.01 u, 1 and 1; 18.02 u, 2 and 3; "
            "44.01 u, 2 and 4; 2.02 u, 2 and 1.")
def f(c):
    page(c, H)
    for i, (name, s, _, same, waves) in enumerate(ROWS):
        x = 2.0 + 3.2 * i
        solid(c, name, x, 4.2, scale=0.75, turn=18, tilt=14)
        words(c, x, 5.2, s)
        words(c, x, 2.65, f"{MASS[i]:.2f} u")
        words(c, x, 2.0, rf"$s$ = {same}", color=TURN)
        words(c, x, 1.35, "1 wave" if waves == 1 else f"{waves} waves", size=SMALL)
    words(c, 3.6, 4.2, "+")
    c.arrow((6.35, 4.2), (6.95, 4.2), width=1.4)
    words(c, 10.15, 4.2, "+")
    words(c, 6.73, 0.45, "what the sums need, besides the constants of turning", size=SMALL, color=GREY)
