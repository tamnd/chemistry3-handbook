"""I2, Chapter 3, fig:cis-hexol-counts. The atoms of the hexol ion, counted by element."""

from _i2_03 import ELEMENT, f, page, tint

from chb.figlib import FULL, figure

COUNT = {"Co": 1 + 3, "O": 6, "N": 3 * 4, "H": 6 + 3 * 4 * 3, "C": 0}


@figure("i2-03-hexol-counts", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="A row of little discs for each element of the ion: four cobalt, six oxygen, twelve nitrogen, forty-two hydrogen. The row of carbon is empty and "
            "says 0. Together 64 atoms.")
def hexol_counts(c):
    page(c, FULL, 2.3)
    assert sum(COUNT.values()) == 64
    c.label((6.73, 5.4), f("[Co(Co(NH3)4(OH)2)3]", "6+"), pos="center", gap=0)
    for k, (e, n) in enumerate(COUNT.items()):
        y = 4.55 - 0.83 * k
        c.text((1.0, y), r"\strut " + {"Co": "cobalt", "O": "oxygen", "N": "nitrogen", "H": "hydrogen", "C": "carbon"}[e], gap=0)
        hue = ELEMENT[e]
        for m in range(n):
            c.circle((2.35 + 0.4 * (m % 21), y + (0.17 if n > 21 and m < 21 else -0.17 if n > 21 else 0)), 0.13, fill=tint(hue, 0.35), color="#475569",
                     width=0.8)
        if n == 0:
            c.rounded_rect(2.2, y - 0.25, 10.55, y + 0.25, 0.08, fill=None, color="#B91C1C", width=1.1, dash="dashed")
            c.text((6.4, y), r"\strut nothing in this row", gap=0, color="mutedtext")
        c.text((11.6, y), rf"\strut {n}", gap=0)
    c.text((12.0, 0.35), r"\strut together 64", pos="left", gap=0, color="mutedtext")
