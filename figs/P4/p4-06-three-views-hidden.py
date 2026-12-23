"""P4, Chapter 6, fig:nev-three-views. A reaction through a hidden B: a flask, the particles, the curves."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, WATER, card, course, frame, page, sign, tint

from chb.figlib import figure

K1, K2 = 1.0, 25.0
PLACES = ((4.75, 4.35), (5.75, 4.5), (6.85, 4.2), (7.95, 4.45), (4.6, 3.3), (5.55, 3.45), (6.6, 3.1), (7.7, 3.4), (4.9, 2.3), (5.95, 2.45),
          (7.05, 2.15), (8.1, 2.4), (4.65, 1.35), (5.6, 1.45), (6.7, 1.2), (7.75, 1.4))
KINDS = "ACAACACABCACACAA"
assert KINDS.count("B") == 1 and len(KINDS) == len(PLACES)


@figure("p4-06-three-views-hidden", size=(FULL, 2.35), kind="three-views",
        alt="Three pictures. What you see: a flask with a clear liquid. What the particles do: a box with nine blue discs for A, six brown "
            "squares for C and a single purple diamond for B. What the symbols say: the curve of A falls, the curve of C rises, and the curve "
            "of B lies close to zero all the time.")
def views(c):
    page(c, FULL, 2.35)
    for x, words in ((1.85, "what you see"), (6.4, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 5.62), words, pos="center")
    c.path([(0.86, 1.72), (2.84, 1.72), (3.1, 0.95), (2.9, 0.75), (0.8, 0.75), (0.6, 0.95)], closed=True, color=None, fill=tint(WATER, 0.85))
    c.path([(1.4, 4.9), (1.4, 3.3), (0.6, 0.95), (0.8, 0.75), (2.9, 0.75), (3.1, 0.95), (2.3, 3.3), (2.3, 4.9)], width=1.1)
    c.segment((0.86, 1.72), (2.84, 1.72), color=WATER, width=0.7)
    c.segment((1.3, 4.9), (2.4, 4.9), width=1.1)
    card(c, 4.0, 0.75, 8.75, 5.0)
    for p, k in zip(PLACES, KINDS, strict=True):
        sign(c, p, k)
    for x, k in ((4.9, "A"), (6.4, "B"), (7.9, "C")):
        sign(c, (x - 0.3, 0.32), k, 0.14)
        c.label((x + 0.05, 0.32), "\\mathrm{" + k + "}", pos="center")
    f = frame(c, (0, 3), (0, 1.05), (9.8, 0.95, 12.6, 4.6))
    f.axes("t", "c", xticks=(), yticks=(0,), over=0.3)
    for i, col in ((0, USED), (2, FORMED), (1, HIDDEN)):
        f.curve(lambda t, i=i: course(K1, 0, K2, t)[i], 0, 3, color=col, width=1.6 if i == 1 else 1.1)
    c.label(f(0.55, course(K1, 0, K2, 0.55)[0]), "\\mathrm{A}", pos="above right", gap=2, color=USED)
    c.label(f(2.2, course(K1, 0, K2, 2.2)[2]), "\\mathrm{C}", pos="above", gap=3, color=FORMED)
    c.label(f(1.0, 0.03), "\\mathrm{B}", pos="above", gap=2, color=HIDDEN)
