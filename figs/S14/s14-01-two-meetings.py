"""S14, Chapter 1, fig:tie-two-meetings. Two atoms of hydrogen meet and stay, two atoms of helium meet and fly on."""

from _s14_01 import MARK, PASSER, PUSH, atom, molecule, page, panel, tint

from chb.figlib import FULL, figure

HE = "#B45309"


def passer(c, p, q=None):
    c.circle(p, 0.2, color=PASSER, fill=tint(PASSER, 0.6), width=0.8)
    if q:
        c.arrow((p[0] + 0.24 * (1 if q[0] > p[0] else -1), p[1]), q, color=PASSER, width=1.0)


@figure("s14-01-two-meetings", size=(FULL, 2.5), kind="story",
        alt="Two rows of four frames. Hydrogen: two atoms fly toward each other, touch while a grey atom passes, become one shape, and stay "
            "together. Helium: two atoms fly toward each other, touch while a grey atom passes, and fly apart again.")
def two_meetings(c):
    page(c, FULL, 2.5)
    for row, (name, colour, r, y) in enumerate((("hydrogen", MARK, 0.42, 4.55), ("helium", HE, 0.34, 1.75))):
        c.text((0.05, y), rf"\textbf{{{name}}}", pos="right", gap=0, color=colour)
        for k in range(4):
            x0 = 1.95 + 2.9 * k
            panel(c, x0, y - 1.1, x0 + 2.7, y + 1.1)
            m = x0 + 1.35
            if k == 0:
                for s in (-1, 1):
                    atom(c, (m + 0.85 * s, y), r, colour)
                    c.arrow((m + 0.85 * s - s * (r + 0.03), y), (m + 0.12 * s, y), color="ink", width=1.0)
            elif k == 1:
                if row == 0:
                    molecule(c, (m, y - 0.25), r, 0.3, colour)
                else:
                    for s in (-1, 1):
                        atom(c, (m + (r + 0.02) * s, y - 0.25), r, colour)
                passer(c, (m - 0.75, y + 0.62), (m - 0.05, y + 0.62))
            elif k == 2:
                if row == 0:
                    molecule(c, (m, y), r, 0.24, colour, turn=0.5)
                    passer(c, (m + 0.35, y + 0.78), (m + 1.25, y + 0.78))
                else:
                    for s in (-1, 1):
                        atom(c, (m + 0.6 * s, y - 0.1 * s), r, colour)
                        c.arrow((m + s * (0.6 + r + 0.02), y - 0.1 * s), (m + s * 1.3, y - 0.12 * s), color=PUSH, width=1.0)
                    passer(c, (m + 0.35, y + 0.78), (m + 0.95, y + 0.78))
            elif row == 0:
                molecule(c, (m, y), r, 0.25, colour, turn=-0.35)
            else:
                for s in (-1, 1):
                    atom(c, (m + 0.95 * s, y + 0.55 * s), r, colour)
        c.text((1.95 + 2.9 * 3 + 1.35, y - 1.1), ("one shape" if row == 0 else "two shapes"), pos="below", gap=3, color="mutedtext")
