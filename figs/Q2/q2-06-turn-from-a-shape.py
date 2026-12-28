"""Q2, Chapter 6, fig:ens-turn. Three molecules at one scale with the constants of their turning and the entropy that comes out."""

from _q2_06 import FULL, GREY, SMALL, TURN, figure, num, page, solid, words

H = 2.75
ROWS = (("carbon-monoxide", "CO", (1.922529,), 1), ("water", r"H$_2$O", (27.877, 14.512, 9.285), 2), ("carbon-dioxide", r"CO$_2$", (0.39021,), 2))
WANT = (47.23, 43.77, 54.72)


@figure("q2-06-turn-from-a-shape", size=(FULL, H), kind="molecule-3d",
        alt="Three molecules at one scale. Carbon monoxide has the constant 1.92 per centimetre and an entropy of turning of 47.2 joules per kelvin and mole. Water has three large "
            "constants, 27.9, 14.5 and 9.3, and 43.8. Carbon dioxide is long, its constant is 0.39, and it has 54.7.")
def f(c):
    page(c, H)
    for i, ((name, s, b, n), want) in enumerate(zip(ROWS, WANT)):
        x = 2.35 + 4.4 * i
        v = num.turn(b, n)
        assert abs(v - want) < 0.006, (name, v)
        solid(c, name, x, 4.7, scale=1.0, turn=14, tilt=16)
        words(c, x, 6.5, s)
        words(c, x, 2.75, "constant" if len(b) == 1 else "three constants", size=SMALL, color=GREY)
        words(c, x, 2.25, ", ".join(f"{q:.2f}" if q < 5 else f"{q:.1f}" for q in b) + r" cm$^{-1}$")
        words(c, x, 1.5, rf"$S_\mathrm{{turn}}$ = {v:.1f}", color=TURN)
    words(c, 6.73, 0.75, "J/(mol K) at 298.15 K", size=SMALL, color=GREY)
    words(c, 6.73, 0.25, "far from the middle and heavy: a small constant and a large entropy", size=SMALL, color=GREY)
