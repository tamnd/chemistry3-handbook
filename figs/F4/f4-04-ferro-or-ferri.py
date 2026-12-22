"""F4, Chapter 4, fig:cpx-ferro. The yellow and the red iron cyanide salt with their older and newer names."""

from _f4_tags import COUNT, MARK, STRUT, page, tag, tint

from chb.figlib import FULL, figure

COLOURS = "real"
SALTS = (("ferr", "o", MARK, "#EAD94C", "pale yellow crystals", r"\mathrm{K_4[Fe(CN)_6]}", 4, 2, "II"),
         ("ferr", "i", COUNT, "#B3202C", "red crystals", r"\mathrm{K_3[Fe(CN)_6]}", 3, 3, "III"))


@figure("f4-04-ferro-or-ferri", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Left, pale yellow crystals: potassium ferrocyanide, K4[Fe(CN)6], potassium hexacyanidoferrate(II), four K+ and "
            "iron at +2. Right, red crystals: potassium ferricyanide, K3[Fe(CN)6], potassium hexacyanidoferrate(III), three "
            "K+ and iron at +3.")
def ferro_or_ferri(c):
    page(c, FULL, 2.95)
    for k, (stem, vowel, hue, colour, words, sym, n, x, roman) in enumerate(SALTS):
        assert n + x - 6 == 0
        a = 0.1 + 6.8 * k
        c.rounded_rect(a, 0.1, a + 6.5, 7.35, 0.12, color="light", width=1.0)
        for u, v, s in ((0.85, 5.9, 0.62), (1.75, 5.75, 0.55), (1.35, 6.5, 0.5)):
            p = [(a + u - s, v - 0.1), (a + u - 0.25 * s, v + 0.6 * s), (a + u + s, v + 0.2 * s), (a + u + 0.3 * s, v - 0.4 * s)]
            low = [p[0], p[3], p[2], (a + u + 0.8 * s, v - 0.6 * s), (a + u + 0.15 * s, v - 0.95 * s), (a + u - 0.85 * s, v - 0.55 * s)]
            c.polygon(low, fill=colour, color="ink", width=0.6)
            c.polygon(p, fill=tint(colour, 0.4), color="ink", width=0.6)
        c.text((a + 2.65, 6.6), STRUT + words, pos="right", gap=0)
        c.label((a + 2.65, 5.95), sym, pos="right", gap=0)
        c.text((a + 0.2, 4.75), STRUT + "older", pos="right", gap=0, color="muted")
        c.text((a + 1.5, 4.75), STRUT + "potassium", pos="right", gap=0)
        t = tag(c, a + 1.5, 3.75, stem, 0.75)
        t = tag(c, t, 3.75, vowel, 0.35, hue)
        tag(c, t, 3.75, "cyanide", 1.35)
        c.text((a + 0.2, 3.1), STRUT + "newer", pos="right", gap=0, color="muted")
        c.text((a + 1.5, 3.1), STRUT + "potassium", pos="right", gap=0)
        t = tag(c, a + 1.5, 2.1, "hexacyanidoferrate", 3.2)
        tag(c, t, 2.1, f"({roman})", 0.95 if k else 0.8, hue)
        c.label((a + 3.25, 1.35), rf"{n} \times (+1) + x + 6 \times (-1) = 0", pos="center")
        c.label((a + 3.25, 0.65), rf"x = +{x}", pos="center", color=hue)
