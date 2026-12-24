"""I2, Chapter 2, fig:lig-bite-graph. The bite of en on five metals against the distance to nitrogen, and the line of a chain of 279.6 pm."""

from _i2_02 import bite, bites, page

from chb.figlib import FULL, figure

FIVE = ((2200710, "Co", "III", "right"), (7052006, "Cr", "III", "left"), (2300357, "Ni", "II", "above right"), (2104880, "Zn", "II", "above right"),
        (7710003, "Mn", "II", "above"))
LINE, DOTS = "#B45309", "#2563EB"


@figure("i2-02-bite-against-chain", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph. To the right the distance from metal to nitrogen, 190 to 230 pm; upwards the bite, 74 to 94 degrees. Five points fall from "
            "85 degrees for cobalt(III) over chromium(III), nickel(II) and zinc(II) to 78 degrees for manganese(II). A steeper line for a chain "
            "of fixed length goes through nickel, from 90.5 degrees at cobalt to 76 degrees at manganese.")
def bite_against_chain(c):
    page(c, FULL, 2.85)
    x0, x1, y0, y1 = 1.6, 12.9, 1.25, 7.0

    def at(d, a):
        return x0 + (x1 - x0) * (d - 190) / 40, y0 + (y1 - y0) * (a - 74) / 20
    c.arrow((x0, y0), (x1 + 0.25, y0), width=1.0)
    c.arrow((x0, y0), (x0, y1 + 0.2), width=1.0)
    for d in range(190, 231, 10):
        p = at(d, 74)
        c.tick(p, (0, 1))
        c.label(p, str(d), pos="below", gap=4, size="footnotesize", tick=True)
    for a in range(74, 95, 4):
        p = at(190, a)
        c.tick(p, (1, 0))
        c.label(p, rf"{a}^\circ", pos="left", gap=4, size="footnotesize", tick=True)
        if a > 74:
            c.segment(p, at(230, a), color="light", width=0.6)
    c.text(((x0 + x1) / 2, 0.3), r"\strut distance from the metal to nitrogen, pm", gap=0)
    c.text((x0 + 0.25, 6.88), r"\strut the bite", pos="right", gap=0)
    c.path([at(d, bite(d, 279.6)) for d in (194 + 0.5 * k for k in range(71))], color=LINE, width=1.6, dash="dashed")
    c.text((4.6, 6.6), r"\strut a chain of fixed length, 279.6 pm", pos="right", gap=0, color=LINE)
    seen = []
    for record, word, roman, pos in FIVE:
        d, a, _ = bites(record)
        seen.append((d, a))
        p = at(d, a)
        c.circle(p, 0.1, fill=DOTS, color="white", width=0.6)
        shift = {"right": (-0.05, -0.38), "left": (-0.12, -0.32), "above right": (0.12, 0.3), "above": (0.0, 0.36)}[pos]
        c.text((p[0] + shift[0], p[1] + shift[1]), rf"\strut {word}({roman})", pos="center" if pos in ("right", "above") else "left" if pos == "left" else "right",
               gap=0, color=DOTS)
    text = [(196.8, 85.2), (207.5, 82.6), (213.2, 81.9), (218.3, 80.4), (227.0, 78.2)]           # the table of the text
    assert all(abs(x - y) < 0.06 for p, q in zip(seen, text, strict=True) for x, y in zip(p, q, strict=True)), seen
    assert (round(bite(196.8, 279.6), 1), round(bite(227.0, 279.6), 1)) == (90.5, 76.0)
