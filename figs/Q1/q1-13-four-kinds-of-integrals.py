"""Q1, Chapter 13, fig:scf-four-kinds-of-integrals. Overlap, motion, pull and push of bells as four small pictures."""
from _q1_13 import BACK, BOTH, FILL, FULL, KINETIC, MAIN, ONE, POTENTIAL, SQUARE, TOTAL, TWO, card, lines, math, np, nucleus, page, tint

from chb.figlib import figure


def cloud(c, x, y, r, colour):
    for k in (1.0, 0.75, 0.5, 0.25):
        c.circle((x, y), r * k, color=None, fill=tint(colour, 0.35 + 0.55 * k), layer=FILL)


@figure("q1-13-four-kinds-of-integrals", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures. Overlap S: two discs, blue and orange, share a violet lens. Motion T: a bell curve with a strong bend at its top. "
            "Pull V: a violet cloud between the two centres and a dark nucleus, with an arrow from the cloud to the nucleus. Push: two clouds with an arrow in both directions between them.")
def kinds(c):
    page(c, FULL, 2.5)
    for i, (name, words, symbol, colour) in enumerate((("overlap", ("What do two", "functions share?"), "S", BOTH), ("motion", ("How strongly", "are they bent?"), "T", KINETIC),
                                                       ("pull", ("How near is a", "nucleus?"), "V", POTENTIAL), ("push", ("How near are", "two products?"), "(ab|cd)", TWO))):
        x = 0.1 + 3.35 * i
        m = x + 1.6
        card(c, x, 0.15, x + 3.2, 6.2, color="light")
        c.text((m, 5.75), rf"\textbf{{{name}}}", color=colour)
        lines(c, m, 1.75, *words, color="muted")
        c.label((m, 0.65), symbol, pos="center", color=colour)
        y = 3.8
        if i == 0:
            r, d = 0.85, 0.5
            c.circle((m - d, y), r, color=ONE, fill=tint(ONE, 0.75), layer=FILL)
            c.circle((m + d, y), r, color=TWO, fill=tint(TWO, 0.75), layer=FILL)
            a = math.acos(d / r)
            lens = [(m - d + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(-a, a, 30)] + [(m + d + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(math.pi - a, math.pi + a, 30)]
            c.path(lens, closed=True, color=BOTH, fill=tint(BOTH, 0.35), width=1.0, layer=MAIN)
        elif i == 1:
            u = np.linspace(-1.35, 1.35, 80)
            c.path(np.c_[m + u, y - 0.8 + 1.7 * np.exp(-3.2 * u * u)], color=ONE, width=1.6)
            c.segment((m - 1.4, y - 0.8), (m + 1.4, y - 0.8), color="muted", width=0.7)
            # the circle that fits into the top: radius 1/curvature
            r = 1 / (2 * 3.2 * 1.7) * 2.2
            c.circle((m, y + 0.9 - r), r, color=KINETIC, width=0.9, dash="dashed")
        elif i == 2:
            cloud(c, m - 0.55, y + 0.2, 0.62, SQUARE)
            nucleus(c, (m + 0.95, y - 0.5), "", r=0.13)
            c.path([(m - 0.35, y + 0.1), (m + 0.78, y - 0.42)], color=POTENTIAL, width=1.5, arrow="->")
        else:
            cloud(c, m - 0.9, y, 0.52, SQUARE)
            cloud(c, m + 0.9, y, 0.52, TWO)
            c.path([(m - 0.9, y + 0.8), (m - 1.4, y + 0.8)], color=TOTAL, width=1.2, arrow="->")
            c.path([(m + 0.9, y + 0.8), (m + 1.4, y + 0.8)], color=TOTAL, width=1.2, arrow="->")
            c.segment((m - 0.33, y), (m + 0.33, y), color="muted", width=0.9, dash="dotted", layer=BACK)
