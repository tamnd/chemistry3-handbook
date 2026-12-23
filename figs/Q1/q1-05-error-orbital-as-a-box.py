"""Q1, Chapter 5, fig:hat-error-orbital-as-a-box. Left, crossed out: rooms in an atom. Right: two functions, one of them is the state."""

from _q1_05 import A0, GREY, INK, MOST, RADIAL, TOTAL, cross, electron, frame, np, page, proton, text, wave

from chb.figlib import figure

H = 2.4


@figure("q1-05-error-orbital-as-a-box", size=(MOST, H), kind="drawing",
        alt="Left, crossed out: two boxes beside a nucleus, the box 1s with an electron in it and the box 2s empty. Right: the function 1s, a hill that falls, with the words: the state of the atom, and the function 2s, pale, with the words: another "
            "solution.")
def rooms(c):
    page(c, MOST, H)
    proton(c, 0.75, 3.3)
    for x, name, full in ((1.35, "1s", True), (3.35, "2s", False)):
        c.path([(x, 2.5), (x + 1.6, 2.5), (x + 1.6, 4.1), (x, 4.1)], closed=True, color=INK, width=1.5)
        text(c, x + 0.8, 4.4, name, INK, size="small")
        if full:
            electron(c, x + 0.8, 3.3, r=0.22)
        else:
            text(c, x + 0.8, 3.3, "empty", GREY)
    cross(c, 0.5, 2.1, 5.1, 4.9)
    text(c, 2.8, 1.1, "rooms that wait", INK, size="small")
    for y, n, words, k in ((3.35, 1, "the state of the atom", True), (1.05, 2, "another solution", False)):
        g = lambda r, n=n: float(RADIAL[n, 0](r / A0)) / float(RADIAL[n, 0](0))
        f = frame(c, (0, 700), (0, 1), (6.4, y, 11.4, y + 1.7))
        rs = np.linspace(0, 700, 260)
        if k:
            wave(c, [f(r, g(r)) for r in rs], f(0, 0)[1])
        else:
            c.path([f(r, g(r)) for r in rs], color=GREY, width=1.3)
        c.segment(f(0, 0), f(700, 0), color=INK, width=0.6)
        c.segment(f(0, -0.2), f(0, 1.1), color=INK, width=0.6)
        text(c, 7.9, y + 1.05, f"{n}s: {words}", TOTAL if k else GREY, "right", gap=0)
