"""S14, Chapter 1, fig:tie-who-takes. Two atoms with nobody near fly apart again; with a third particle they stay."""

from _s14_01 import MARK, PASSER, molecule, page, panel, tint, two_atoms

from chb.figlib import FULL, figure


@figure("s14-01-who-takes-the-energy", size=(FULL, 2.3), kind="particles",
        alt="Two rows of three pictures. In the upper row two hydrogen atoms fly together, meet, and fly apart as fast as they came. In the lower row a "
            "grey particle touches them when they meet. It leaves with a long arrow, and the two atoms stay together.")
def takes(c):
    page(c, FULL, 2.3)
    s, w, h = 0.0085, 3.55, 2.3
    r = s * 53
    for row, (y, name) in enumerate(((4.45, "two"), (1.6, "three"))):
        c.text((0.05, y + 0.25), name, pos="right", gap=0, color=MARK if row else "mutedtext")
        c.text((0.05, y - 0.2), "particles", pos="right", gap=0, color=MARK if row else "mutedtext")
        for k in range(3):
            x = 3.75 + k * (w + 0.2)
            panel(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2)
            if row:
                q = ((x - 1.2, y + 0.75), (x - 0.31, y + 0.42), (x + 0.45, y + 0.75))[k]
                c.circle(q, 0.2, color=PASSER, fill=tint(PASSER, 0.6), width=0.8)
                if k != 1:
                    c.arrow((q[0] + 0.25, q[1]), (q[0] + (0.7 if k < 2 else 1.2), q[1]), color=PASSER, width=1.0 if k < 2 else 2.0)
            v = y - 0.25 if row else y
            if k == 1 or (row and k == 2):
                molecule(c, (x, v), r, s * 37)
            else:
                two_atoms(c, x, v, 210, symbols=None, scale=s)
                for t in (-1, 1):
                    a = x + t * s * 105
                    c.arrow((a - t * 0.1, v), (a - t * 0.55, v), width=1.1) if k == 0 else c.arrow((a + t * 0.1, v), (a + t * 0.55, v), width=1.1)
    for k, words in enumerate(("they come", "they meet", "a moment later")):
        c.text((3.75 + k * (w + 0.2), 0.2), words, pos="center", size="footnotesize", color="mutedtext")
