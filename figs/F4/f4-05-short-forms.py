"""F4, Chapter 5, fig:ske-short-forms. Five short forms for groups, each with what it stands for."""

from _f4_skel import MARK, bonds, page, ray, tint

from chb.figlib import FULL, elements, figure

RED = elements.word_colour("O")
L = 0.62


def star(c, p):
    """The place where the rest of the molecule goes on."""
    c.segment(ray(p, 180, 0.05), ray(p, 180, 0.4), color="muted", dash="dotted", width=1.2)


def methyl(c, p):
    bonds(c, (p, ray(p, 0, L)), [(0, 1)])


def ethyl(c, p):
    a = ray(p, 30, L)
    bonds(c, (p, a, ray(a, -30, L)), [(0, 1), (1, 2)])


def phenyl(c, p):
    m = ray(p, 0, 2 * L)
    at = [ray(m, 180 + 60 * k, L) for k in range(6)]
    bonds(c, [p, *at], [(0, 1)] + [(k + 1, (k + 1) % 6 + 1, *((2, 1) if k % 2 == 0 else ())) for k in range(6)])


def acetyl(c, p):
    a = ray(p, 30, L)
    b = ray(a, 90, L)
    bonds(c, (p, a, ray(a, -30, L), ray(b, 270, 0.16)), [(0, 1), (1, 2), (1, 3, 2, 0)])
    c.label(b, r"\mathrm{O}", pos="center", color=RED)


def methoxy(c, p):
    a = ray(p, 30, L)
    c.segment(p, ray(a, 210, 0.17), width=1.0)
    c.segment(ray(a, -30, 0.17), ray(a, -30, L), width=1.0)
    c.label(a, r"\mathrm{O}", pos="center", color=RED)


FIVE = (("Me", methyl, "methyl", r"\mathrm{CH_3}"), ("Et", ethyl, "ethyl", r"\mathrm{CH_2CH_3}"),
        ("Ph", phenyl, "phenyl", r"\mathrm{C_6H_5}"), ("Ac", acetyl, "acetyl", r"\mathrm{COCH_3}"),
        ("OMe", methoxy, "methoxy", r"\mathrm{OCH_3}"))


@figure("f4-05-short-forms", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Five short forms. Me is methyl, CH3, one line. Et is ethyl, CH2CH3, two lines. Ph is phenyl, C6H5, a benzene ring. Ac is "
            "acetyl, COCH3, a corner with a double line to O and one line more. OMe is methoxy, OCH3, an O with one line. A dotted "
            "line shows where the rest of the molecule goes on.")
def short_forms(c):
    page(c, FULL, 1.85)
    for k, (sign, draw, name, tex) in enumerate(FIVE):
        x = 1.35 + 2.68 * k
        c.rounded_rect(x - 0.5, 3.75, x + 0.5, 4.4, 0.1, fill=tint(MARK, 0.86), color=MARK, width=1.0)
        c.text((x, 4.08), r"\strut " + sign, color=MARK)
        p = (x - (0.75 if draw is phenyl else 0.35), 2.45)
        star(c, p)
        draw(c, p)
        c.text((x, 1.0), r"\strut " + name)
        c.label((x, 0.5), tex, pos="center", color="mutedtext")
