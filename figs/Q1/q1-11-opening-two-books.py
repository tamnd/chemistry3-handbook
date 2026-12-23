"""Q1, Chapter 11, fig:pic-opening. Two pages drawn for this chapter, and the one curve under both."""

from _q1_11 import FULL, GREY, INK, SQUARE, TOTAL, ball, cloud, electron, ev, figure, frame, known, level_axis, line, page, proton, text, zero

H = 3.6


@figure("q1-11-opening-two-books", size=(FULL, H), kind="drawing",
        alt="Two pages of books side by side. Left page: two round atoms with one electron each, and under them the letters H and H with a line between them. Right page: one long cloud round two protons with both electrons in it. Below both pages one curve of energy against distance with a single valley at 74 picometres.")
def books(c):
    page(c, FULL, H)
    y0, y1 = 3.75, 8.65
    for x0, x1, name in ((0.35, 6.45, "one book"), (7.0, 13.1, "another book")):
        for d in (0.14, 0.07, 0):
            c.path([(x0 + d, y0 - d), (x1 + d, y0 - d), (x1 + d, y1 - d), (x0 + d, y1 - d)], closed=True, color=GREY, width=0.6, fill="white")
        text(c, (x0 + x1) / 2, y1 - 0.4, name, size="small", gap=0)
        for i, w in enumerate((1.0, 0.72)):
            c.segment((x0 + 0.5, y0 + 0.62 - 0.28 * i), (x0 + 0.5 + w * (x1 - x0 - 1.0), y0 + 0.62 - 0.28 * i), color="light", width=2.6)
    y = 6.65
    for x, t in ((2.5, -1), (4.3, 1)):
        ball(c, x, y, 0.88)
        proton(c, x, y, 0.13)
        electron(c, x + 0.45 * t, y + 0.12)
        text(c, x + 0.1 * t, 5.05, "H", size="Large", gap=0)
    c.segment((2.85, 5.05), (3.95, 5.05), color=INK, width=1.6)
    cloud(c, (10.05, y - 0.15), 0.52)
    for s in (-1, 1):
        proton(c, 10.05 + 0.52 * 0.7 * s, y - 0.15, 0.13)
    electron(c, 9.35, y + 0.35)
    electron(c, 10.6, y - 0.65)
    text(c, 10.05, 5.05 - 0.05, "one cloud for both", gap=0, halo=True, color=SQUARE)
    f = frame(c, (30, 300), (-5.4, 2), (2.6, 0.95, 11.2, 3.1))
    level_axis(c, f, (100, 200), unit="pm")
    c.path([f(30, -5.4), f(30, 2)], color=INK, width=0.5, arrow="->")
    text(c, 2.45, 2.75, "energy", pos="left", gap=0)
    zero(c, f, "two free atoms")
    line(c, f, lambda x: ev(known(x / 52.9177)), 30, 300, TOTAL, 2.0, n=220)
    text(c, *f(132, -4.6), "one curve", TOTAL, "right", gap=0, size="small")
