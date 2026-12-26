"""I2, Chapter 9, fig:hsb-four-heats. Mercury(II) with four halides: the push, the heat and the freedom."""

from _i2_09 import FOUR, FREEDOM, HEAT, STRUT, number, page, push, tint

from chb.figlib import FULL, figure


@figure("i2-09-four-heats-of-mercury", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Groups of three bars for fluoride, chloride, bromide and iodide. The push is 9.0, 41.7, 54.9, 76.5. The heat is minus 4.0, 23.0, 42.2, 71.5. The freedom is 13.0, "
            "18.7, 12.7, 5.0 kilojoules per mole.")
def heats(c):
    page(c, FULL, 2.7)
    k, zero = 0.064, 1.0
    c.segment((0.9, zero), (13.2, zero), width=0.9)
    for v in (0, 20, 40, 60, 80):
        c.segment((0.82, zero + k * v), (0.9, zero + k * v), width=0.8)
        c.text((0.75, zero + k * v), str(v), pos="left", gap=0, size="footnotesize", tick=True)
    c.segment((0.9, 0.7), (0.9, zero + k * 84), width=0.8)
    for j, x in enumerate(FOUR):
        a = 1.25 + 3.05 * j
        total, heat, free = push("Hg2+", x)
        for i, (v, hue, letter) in enumerate(((total, "#475569", "G"), (heat, HEAT, "H"), (free, FREEDOM, "S"))):
            p = a + 0.9 * i
            c.polygon([(p, zero), (p + 0.72, zero), (p + 0.72, zero + k * v), (p, zero + k * v)], fill=tint(hue, 0.45), color=hue, width=0.9)
            up = zero + k * max(v, 0) + 0.25
            c.label((p + 0.36, up), number(v, 1), pos="center", gap=0, color=hue, size="footnotesize", tick=True)
            c.text((p + 0.36, up + 0.36), r"\textbf{" + letter + "}", gap=0, color=hue)
        c.label((a + 1.26, 0.33), rf"\mathrm{{{x}^-}}", pos="center", gap=0)
    c.text((1.1, 6.2), STRUT + "kJ/mol", pos="right", gap=0)
    for y, s, hue in ((5.55, "G: the whole push", "#475569"), (5.08, "H: heat given", HEAT), (4.61, "S: freedom won", FREEDOM)):
        c.text((1.3, y), STRUT + s, pos="right", gap=0, color=hue)
