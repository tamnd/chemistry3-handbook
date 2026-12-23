"""Q1, Chapter 5, fig:hat-room-in-each-shell. Five shells of half a bohr: the room, the mean density of 1s and the share of the electron."""

from _q1_05 import A0, FULL, GREY, INK, SQUARE, density, math, np, page, share, text, tint

from chb.figlib import FILL, figure

H = 2.35
TURN = np.linspace(0, 2 * math.pi, 73)
ROOM = [(k + 1) ** 3 - k ** 3 for k in range(5)]
SHARE = [share(1, 0, k * A0 / 2, (k + 1) * A0 / 2) for k in range(5)]
BALL = 4 / 3 * math.pi * (A0 / 2) ** 3
THICK = [s / (v * BALL) / float(density(0)) for s, v in zip(SHARE, ROOM)]          # the mean density over the density at the nucleus
assert ROOM == [1, 7, 19, 37, 61] and SHARE.index(max(SHARE)) == 2
for _k in range(5):                                                                # a second way: the formula of ex:hat-inside-one-bohr
    _f = lambda x: 1 - math.exp(-2 * x) * (1 + 2 * x + 2 * x * x)
    assert abs(_f((_k + 1) / 2) - _f(_k / 2) - SHARE[_k]) < 1e-6


@figure("q1-05-room-in-each-shell", size=(FULL, H), kind="drawing",
        alt="Five circles, each with one coloured ring farther out than in the one before. Under them three rows of numbers. The room: 1, 7, 19, 37, 61. The mean density, with the one at the nucleus as 100: "
            + ", ".join(f"{100 * t:.0f}" for t in THICK) + ". The share of the electron: " + ", ".join(f"{100 * s:.0f}" for s in SHARE) + " per cent.")
def shells(c):
    page(c, FULL, H)
    y = 4.55
    for j, words in enumerate(("room", "mean density", "share")):
        text(c, 0.1, 2.35 - 0.75 * j, words, INK, "right", gap=0, size="small")
    for k in range(5):
        x = 3.5 + 2.15 * k
        for j in range(5):
            c.circle((x, y), 0.2 * (j + 1), n=72, color=GREY, width=0.4)
        a, b = 0.2 * k, 0.2 * (k + 1)
        outer = [(x + b * math.cos(t), y + b * math.sin(t)) for t in TURN]
        inner = [(x + a * math.cos(t), y + a * math.sin(t)) for t in TURN[::-1]] if k else []
        c.path(outer + inner, closed=True, color=None, fill=tint(SQUARE, 0.88 * (1 - THICK[k] / THICK[0])), layer=FILL)
        text(c, x, 3.2, f"{A0 / 2 * k:.0f} to {A0 / 2 * (k + 1):.0f} pm", GREY)
        for j, words in enumerate((str(ROOM[k]), f"{100 * THICK[k]:.0f}", rf"{100 * SHARE[k]:.0f} \%")):
            text(c, x, 2.35 - 0.75 * j, words, SQUARE if j == 2 else INK, size="small")
