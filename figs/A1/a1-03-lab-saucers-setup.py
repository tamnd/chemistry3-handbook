"""A1, Chapter 3, fig:std-saucers-setup. Four labelled saucers on a high shelf, the scale and the sheet."""

from _a1_03 import METAL, STRUT, heap, page, paper, saucer

from chb.figlib import FULL, figure


@figure("a1-03-lab-saucers-setup", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A high shelf with four saucers. Under them are labels: sugar, salt, baking soda, empty, and on each one: Lab, not food. The first three have a flat layer of white powder. "
            "Below, on a table, a small flat scale with an empty pan, and a sheet with a table and a pencil.")
def setup(c):
    page(c, FULL, 2.35)
    c.polygon([(0.2, 3.35), (13.3, 3.35), (13.3, 3.52), (0.2, 3.52)], fill="#D9C7A5", color="#A08A66", width=0.8)
    for x in (1.0, 12.5):
        c.polygon([(x - 0.08, 3.35), (x + 0.08, 3.35), (x + 0.08, 2.75)], fill="#C9B48E", color="#A08A66", width=0.7)
    for k, n in enumerate(("sugar", "salt", "baking soda", "empty")):
        x = 1.9 + 3.2 * k
        z = saucer(c, x, 4.72, 2.4)
        if k < 3:
            heap(c, x, z, 1.5, 0.26, seed=k + 3)
        c.polygon([(x - 1.15, 3.58), (x + 1.15, 3.58), (x + 1.15, 4.6), (x - 1.15, 4.6)], fill="#FFFEF7", color="muted", width=0.8)
        c.text((x, 4.34), STRUT + "\\textbf{" + n + "}")
        c.text((x, 3.86), STRUT + "Lab, not food", color="mutedtext")
    c.polygon([(0.2, 0.12), (13.3, 0.12), (13.3, 0.28), (0.2, 0.28)], fill="#D9C7A5", color="#A08A66", width=0.8)
    c.rounded_rect(2.2, 0.28, 5.4, 0.98, 0.08, fill=METAL, color="#6B7280", width=1.0)
    c.rounded_rect(2.95, 0.41, 4.65, 0.85, 0.05, fill="#EEF6E8", color="#6B7280", width=0.7)
    c.text((3.8, 0.63), STRUT + "0.00 g")
    c.rounded_rect(2.5, 0.98, 5.1, 1.12, 0.04, fill="#C5CAD3", color="#6B7280", width=0.8)
    c.text((3.8, 1.6), STRUT + "scale", color="mutedtext")
    paper(c, 7.6, 0.4, 3.9, 2.2, 0.3)
    for i in range(5):
        c.segment((7.85, 0.65 + 0.32 * i), (11.2, 0.65 + 0.32 * i), color="#9CA3AF", width=0.6)
    for i in range(6):
        c.segment((7.85 + 0.67 * i, 0.65), (7.85 + 0.67 * i, 1.93), color="#9CA3AF", width=0.6)
    c.text((7.85, 2.24), STRUT + "day by day", pos="right", color="mutedtext")
    c.polygon([(11.85, 0.5), (12.0, 0.45), (12.55, 2.0), (12.4, 2.05)], fill="#E9B44C", color="ink", width=0.7)
    c.polygon([(11.85, 0.5), (12.0, 0.45), (11.85, 0.3)], fill="ink", color="ink", width=0.5)
