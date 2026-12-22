"""F4, Chapter 2, fig:sym-hidden. Four questions that a formula leaves open, each with a small picture of two answers or three."""

from _f4_signs import COUNT, STRUT, page, tint
from _f4_skel import ray

from chb.figlib import FULL, elements, figure
from chb.figlib import chem as ch

COLOURS = "real"


def letter(c, p, s):
    c.label(p, rf"\mathrm{{{s}}}", pos="center", color=elements.word_colour(s) if s == "O" else "ink")


def join(c, p, q, a=0.2, b=0.2):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment((p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), width=1.2)


def chain(c, x, y, signs, step=0.68):
    for k, s in enumerate(signs):
        letter(c, (x + step * k, y), s)
        if k:
            join(c, (x + step * (k - 1), y), (x + step * k, y))


def hand(c, x, y, side):
    """Alanine around its middle carbon: a wedge comes to the front, a broken bond goes to the back. side = -1 is the mirror image."""
    mid = (x, y)
    up, plain = (x, y + 0.72), (x - side * 0.68, y - 0.28)
    front, back = (x + side * 0.72, y - 0.12), (x + side * 0.28, y - 0.72)
    letter(c, mid, "C")
    c.label(up, r"\mathrm{COOH}", pos="center")
    c.label(plain, r"\mathrm{H_3C}" if side > 0 else r"\mathrm{CH_3}", pos="center")
    c.label((front[0] + side * 0.1, front[1]), r"\mathrm{NH_2}" if side > 0 else r"\mathrm{H_2N}", pos="center")
    letter(c, back, "H")
    join(c, mid, up)
    join(c, mid, plain, 0.2, 0.32)
    d = ((front[0] - x) ** 2 + (front[1] - y) ** 2) ** 0.5
    u = ((front[0] - x) / d, (front[1] - y) / d)
    v = (-u[1], u[0])
    c.polygon([(x + 0.18 * u[0], y + 0.18 * u[1]), (x + 0.5 * u[0] + 0.07 * v[0], y + 0.5 * u[1] + 0.07 * v[1]),
               (x + 0.5 * u[0] - 0.07 * v[0], y + 0.5 * u[1] - 0.07 * v[1])], fill="ink", color=None)
    for k in range(5):
        f = 0.28 + 0.075 * k
        p = (x + f * (back[0] - x), y + f * (back[1] - y))
        n = (-(back[1] - y), back[0] - x)
        h = 0.02 + 0.013 * k
        c.segment((p[0] - h * n[0], p[1] - h * n[1]), (p[0] + h * n[0], p[1] + h * n[1]), width=1.0)


@figure("f4-02-hidden-list", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Four cards. Which atom holds which: C, C, O in a row or C, O, C. Which shape: water bent or straight, and the bent one is true. "
            "Which hand: alanine and its mirror image. Which state: solid, liquid or gas.")
def hidden_list(c):
    page(c, FULL, 3.1)
    cards = ((0.1, 4.05, "C2H6O", "which atom holds which?"), (6.85, 4.05, "H2O", "which shape?"),
             (0.1, 0.1, "C3H7NO2", "which hand?"), (6.85, 0.1, "H2O", "which state?"))
    for x, y, f, words in cards:
        c.rounded_rect(x, y, x + 6.5, y + 3.75, 0.15, fill=tint(COUNT, 0.95), color="light", width=1.0)
        c.label((x + 0.25, y + 3.3), ch.tex(f), pos="right", gap=0)
        c.text((x + 6.25, y + 3.3), STRUT + words, pos="left", gap=0, color=COUNT)
    chain(c, 0.95, 5.6, "CCO")
    chain(c, 4.35, 5.6, "COC")
    c.text((3.35, 5.6), STRUT + "or", color="mutedtext")
    o = (8.5, 5.9)
    letter(c, o, "O")
    for a in (-90 - 52.25, -90 + 52.25):
        letter(c, ray(o, a, 0.72), "H")
        join(c, o, ray(o, a, 0.72))
    c.text((8.5, 4.6), STRUT + "so it is", color="mutedtext")
    chain(c, 11.0, 5.6, "HOH", 0.72)
    c.text((10.1, 5.6), STRUT + "or", color="mutedtext")
    c.text((11.72, 4.6), STRUT + "not so", color="mutedtext")
    hand(c, 1.75, 1.5, 1)
    hand(c, 5.0, 1.5, -1)
    c.segment((3.37, 0.35), (3.37, 2.75), color="muted", width=1.2, dash="dashed")
    for k, (w, at) in enumerate((("solid", [(0.36 + 0.36 * i, 0.3 + 0.36 * j) for i in range(4) for j in range(3)]),
                                 ("liquid", [(0.3, 0.27), (0.68, 0.34), (1.08, 0.25), (1.42, 0.38), (0.42, 0.66), (0.83, 0.72), (1.2, 0.63),
                                             (0.25, 1.02), (0.64, 1.07), (1.42, 0.95)]),
                                 ("gas", [(0.4, 1.35), (1.3, 0.55)]))):
        x0, y0 = 7.15 + 2.05 * k, 0.95
        c.rounded_rect(x0, y0, x0 + 1.8, y0 + 1.75, 0.05, fill="white", color="muted", width=1.0)
        for i, (x, y) in enumerate(at):
            ch.molecule(c, (x0 + x, y0 + y), "H2O", r=0.13, turn=0 if w == "solid" else 67.0 * i)
        c.text((x0 + 0.9, 0.5), STRUT + w, color="mutedtext")
