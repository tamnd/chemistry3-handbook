"""O2, Chapter 7, fig:ald-three-views. The aldol of ethanal: what you see, what the molecules do, what we write."""

from _o2_07 import FULL, GIVE, figure, page, panel, say

from chb.figlib import elements as el

COLOURS = "real"
H = 2.5
R = {"C": 0.27, "O": 0.26, "H": 0.15}


@figure("o2-07-three-views-aldol", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a glass with a clear liquid, an arrow down, and the same glass with a yellow liquid. What the molecules do: two models of ethanal, an arrow down, and one model of 3-hydroxybutanal with the new bond marked. What we write: two CH3CHO, a sign of a balance, and CH3CH(OH)CH2CHO, with the count of four C, eight H and two O above and below.")
def views(c):
    page(c, FULL, H)
    for x0, x1, words in ((0.05, 3.45, "What you see"), (3.6, 8.9, "What the molecules do"), (9.05, 13.41, "What we write")):
        panel(c, x0, 0.65, x1, 6.3)
        say(c, (x0 + x1) / 2, 0.3, words)
    glass(c, 0.9, 4.0, 1.7, 1.9, "#EEF4F9")
    glass(c, 0.9, 1.0, 1.7, 1.9, "#F5DE6B")
    c.path([(1.75, 3.75), (1.75, 3.2)], color="ink", width=1.0, arrow="->")
    small(c, 5.05, 4.95)
    small(c, 7.6, 4.95)
    c.path([(6.25, 4.1), (6.25, 3.4)], color="ink", width=1.0, arrow="->")
    x, y = 6.2, 2.05
    c.segment((x - 0.42, y + 0.08), (x + 0.42, y - 0.14), color=GIVE, width=9)
    model(c, x, y, [("H", -1.27, 0.02), ("H", -1.05, -0.5), ("H", -0.92, 0.32), ("H", -0.42, 0.86), ("H", -0.36, -0.36), ("O", -0.5, 0.56), ("H", 0.28, -0.62), ("H", 0.62, -0.56),
                    ("O", 1.16, 0.5), ("H", 1.27, -0.28), ("C", -0.88, -0.12), ("C", -0.42, 0.08), ("C", 0.42, -0.14), ("C", 0.88, 0.08)])
    m = 11.23
    say(c, m, 5.05, r"$2\ \mathrm{CH_3CHO}$")
    say(c, m, 4.45, "4 C, 8 H, 2 O", "mutedtext")
    for s in (-1, 1):
        a, b = (3.95, 3.15) if s < 0 else (3.15, 3.95)
        c.segment((m + 0.06 * s, a), (m + 0.06 * s, b), color="ink", width=0.9)
        c.segment((m + 0.06 * s, b), (m + 0.2 * s, b - 0.17 * s), color="ink", width=0.9)
    say(c, m, 2.55, r"$\mathrm{CH_3CH(OH)CH_2CHO}$")
    say(c, m, 1.95, "4 C, 8 H, 2 O", "mutedtext")


def model(c, x, y, atoms):
    """The balls of a molecule, the first ones at the back."""
    for s, u, v in atoms:
        el.atom(c, (x + u, y + v), s, r=R[s], show="none")


def small(c, x, y):
    model(c, x, y, [("H", -0.72, 0.02), ("H", -0.5, -0.5), ("H", -0.32, 0.36), ("H", 0.42, -0.38), ("O", 0.3, 0.42), ("C", -0.36, -0.12), ("C", 0.08, 0.0)])


def glass(c, x, y, w, h, liquid):
    """A glass with a liquid of a colour."""
    c.polygon([(x, y), (x + w, y), (x + w, y + 0.8 * h), (x, y + 0.8 * h)], fill=liquid, color=None)
    c.path([(x - 0.07, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.07, y + h)], color="ink", width=1.1)
    c.segment((x, y + 0.8 * h), (x + w, y + 0.8 * h), color="muted", width=0.7)
