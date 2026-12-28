"""Q2, Chapter 6, fig:ens-equal-turns. The number of turns that bring a molecule back to the same picture, and what it costs."""

from _q2_06 import FULL, GREY, SMALL, TURN, R, figure, log, page, solid, words

H = 2.65
ROWS = (("carbon-monoxide", "CO", 1), ("water", r"H$_2$O", 2), ("ammonia", r"NH$_3$", 3), ("methane", r"CH$_4$", 12))
assert [f"{R * log(s):.1f}" for _, _, s in ROWS] == ["0.0", "5.8", "9.1", "20.7"]


@figure("q2-06-count-equal-turns", size=(FULL, H), kind="drawing",
        alt="Four molecules. Carbon monoxide has one place that looks the same, water 2, ammonia 3 and methane 12. The number costs entropy: nothing, 5.8, 9.1 and 20.7 "
            "joules per kelvin and mole.")
def f(c):
    page(c, H)
    for i, (name, s, n) in enumerate(ROWS):
        x = 2.0 + 3.2 * i
        solid(c, name, x, 4.6, scale=0.85, turn=18, tilt=-62 if name == "ammonia" else 14)
        words(c, x, 6.35, s)
        words(c, x, 2.6, rf"$s$ = {n}", color=TURN)
        words(c, x, 1.75, "0" if n == 1 else rf"$-R\ln {n}$ = $-{R * log(n):.1f}$", size=SMALL)
    words(c, 6.73, 1.0, "J/(mol K)", size=SMALL, color=GREY)
    words(c, 6.73, 0.35, "count the turns after which nobody can tell that you turned it; the start counts as one", size=SMALL, color=GREY)
