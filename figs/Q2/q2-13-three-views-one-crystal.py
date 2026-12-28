"""Q2, Chapter 13, fig:aga-three-views. A bar of silver, its atoms in order, and the curves of fifteen programs."""
from _q2_13 import BACK, CURVE, FILL, FULL, HYBRID, INK, PROGRAMS, energy, figure, frame, lines, page, tint


@figure("q2-13-three-views-one-crystal", size=(FULL, 2.8), kind="three-views",
        alt="Three panels. Left, a small bar of silver. Middle, its atoms in order, balls in rows with a second layer in the hollows. Right, the energy of silver against the room for one atom, fifteen curves that lie nearly on top of each other.")
def chart(c):
    page(c, FULL, 2.8)
    for x, words in ((2.0, "you see"), (6.6, "atoms in order"), (11.3, "fifteen curves")):
        lines(c, x, 6.75, words, color="muted")
    a, b, d, e = (0.5, 2.6), (3.1, 2.6), (2.75, 3.5), (0.85, 3.5)
    c.polygon([a, b, d, e], color=INK, fill="#CBD5E1", width=1.0)
    c.polygon([e, d, (3.35, 4.5), (1.45, 4.5)], color=INK, fill="#F1F5F9", width=1.0)
    c.polygon([b, (3.7, 3.6), (3.35, 4.5), d], color=INK, fill="#94A3B8", width=1.0)
    lines(c, 1.8, 3.05, "Ag")
    lines(c, 2.0, 1.55, "a bar of silver", size="footnotesize")
    r = 0.36
    for j in range(6):
        for i in range(5):
            c.circle((5.05 + 2 * r * i + r * (j % 2), 2.2 + r * 1.732 * j), r, color=INK, fill="#CBD5E1", width=0.7, layer=BACK)
    for j in range(5):
        for i in range(4 if j % 2 == 0 else 3):
            c.circle((5.05 + r + 2 * r * i + r * (j % 2), 2.2 + r * 0.577 + r * 1.732 * j), r, color=INK, fill="#F1F5F9", width=0.7, layer=FILL)
    lines(c, 6.6, 1.55, "two layers", size="footnotesize")
    f = frame(c, (16.6, 19.4), (0, 40), (9.9, 1.7, 13.1, 6.1))
    f.axes("", "", xticks=(17, 18, 19), yticks=(0, 20, 40), over=0)
    for p in PROGRAMS:
        q = CURVE[p, "Ag"]
        c.path([f(16.6 + 0.02 * k, energy(q, 16.6 + 0.02 * k)) for k in range(141) if energy(q, 16.6 + 0.02 * k) <= 40], color=HYBRID, width=0.6)
    lines(c, 11.5, 0.9, "room for one atom, Å$^3$", size="footnotesize")
    lines(c, 11.5, 5.6, "energy", "meV", size="footnotesize")
