"""P7, Chapter 6, fig:ent-wrong-all-the-heat. One number for a cell, and the two that it needs."""

from _p7 import STRUT, page
from _p7_06 import CELLS, bar, minus

from chb.figlib import FULL, figure, tint

THREE = [(words, -CELLS[k].g, CELLS[k].g - CELLS[k].h) for k, words in (("copper", "copper, zinc"), ("hydrogen", "hydrogen, oxygen"), ("lead", "lead"))]
assert [(round(w), round(q)) for _, w, q in THREE] == [(213, 6), (237, 49), (371, -12)]


@figure("p7-06-wrong-all-the-heat", size=(FULL, 2.6), kind="graph",
        alt="Left, with a cross: one box with the words 1.10 volts times the charge, 212 kilojoules, all the energy. Right: three cells with work and heat. Copper and zinc give 213 kilojoules of work and 6 "
            "of heat, hydrogen and oxygen 237 and 49, lead 371 of work and minus 12 of heat.")
def wrong(c):
    page(c, FULL, 2.6)
    c.text((2.1, 6.1), STRUT + "wrong", color="accent")
    c.rounded_rect(0.3, 2.2, 3.9, 4.6, 0.12, width=1.0, fill="#FFFFFF")
    for y, words in ((4.0, "1.10 V × charge"), (3.4, "= 212 kJ"), (2.8, "= all the energy")):
        c.text((2.1, y), STRUT + words)
    for d in (-0.22, 0.22):
        c.segment((3.9 - 0.22, 4.6 - d), (3.9 + 0.22, 4.6 + d), width=2.4, color="accent")
    c.segment((4.4, 0.4), (4.4, 6.3), width=0.6, color="muted")
    c.text((8.9, 6.1), STRUT + "right: work and heat in kJ")
    x0, k = 4.9, 0.0185
    for n, (words, w, q) in enumerate(THREE):
        y = 4.2 - 1.75 * n
        c.text((x0, y + 1.0), STRUT + words, pos="right", gap=0)
        bar(c, x0, y, x0 + k * w, y + 0.7, "ink", tint("ink", 0.75))
        c.text((x0 + k * w / 2, y + 0.35), STRUT + f"{w:.0f}")
        if q > 0:
            bar(c, x0 + k * w, y, x0 + k * (w + q), y + 0.7, "accent", tint("accent", 0.4))
        else:
            bar(c, x0 + k * (w + q), y + 0.08, x0 + k * w, y + 0.62, "accent", tint("accent", 0.85))
        c.text((x0 + k * (w + max(q, 0)), y + 0.35), STRUT + minus(q, "+.0f"), pos="right", gap=5, color="accent")
