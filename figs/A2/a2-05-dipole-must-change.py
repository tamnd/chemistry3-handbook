"""A2, Chapter 5, fig:ifr-dipole-must-change. Four stretching motions with the pulls of the bonds: two are silent and two give a band."""

from _a2_05 import FULL, GREY, INFRARED, ball, page, spring, text

from chb.figlib import figure

H = 3.5
R = 0.33


def row(c, y, atoms, xs, dash=False):
    for a, b in zip(xs, xs[1:]):
        spring(c, a, b, y, 700, coils=max(3, round((b - a) * 3)), color=GREY if dash else "ink")
    for who, x in zip(atoms, xs, strict=True):
        ball(c, x, y, who, R)


@figure("a2-05-dipole-must-change", size=(FULL, H), kind="drawing",
        alt="Four motions, each at its short and its long end. Nitrogen and carbon dioxide with both bonds long have no arrow or two equal ones, and a flat line beside them. Hydrogen chloride and carbon dioxide with one bond long and one short have an arrow that changes, and a valley beside them.")
def dipole(c):
    page(c, FULL, H)
    text(c, 2.6, 8.45, "one end of the swing", size="small")
    text(c, 7.3, 8.45, "the other end", size="small")
    text(c, 11.7, 8.45, "in the spectrum", size="small")
    L = 1.05
    rows = ((7.2, "NN", ((-0.55, 0.55), (-0.85, 0.85)), 2330, False), (5.2, ("H", "Cl"), ((-0.55, 0.55), (-0.85, 0.85)), 2885, True),
            (3.2, "OCO", ((-L, 0, L), (-1.45, 0, 1.45)), 1333, False), (1.2, "OCO", ((-1.4, -0.1, 0.9), (-0.9, 0.1, 1.4)), 2349, True))
    for y, atoms, ends, note, loud in rows:
        for mid, xs in zip((2.6, 7.3), ends, strict=True):
            at = [mid + x for x in xs]
            row(c, y, atoms, at)
            if atoms != "NN":                                                  # the pull of each bond points to the oxygen or chlorine atom and grows with the length
                for a, b, x0, x1 in zip(atoms, atoms[1:], at, at[1:]):
                    length = 0.62 * (x1 - x0)
                    m = (x0 + x1) / 2
                    s = 1 if b in ("O", "Cl") else -1
                    c.arrow((m - s * length / 2, y + 0.55), (m + s * length / 2, y + 0.55), color=INFRARED, width=1.6)
        x0, x1 = 10.2, 13.2
        top, deep = y + 0.45, 0.95 if loud else 0
        pts = [(x0 + (x1 - x0) * t / 100, top - deep / (1 + ((t - 50) / 4) ** 2) ** 1.5) for t in range(101)]
        c.path(pts, color=INFRARED, width=1.4)
        text(c, 11.7, y - 0.72, str(note) + (": a band" if loud else ": silent"))
    for y in (6.35, 4.35, 2.35):
        c.segment((0.1, y - 0.15), (13.3, y - 0.15), color=GREY, width=0.4)
