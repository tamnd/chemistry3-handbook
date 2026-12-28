"""Q2, Chapter 2, fig:lev-lab. The eleven cards of the activity on their map. Data: data/Q2/methods-15."""
from _q2_02 import COLOUR, FULL, HF, HYBRID, INK, SET, SLOPE, STRUT, WAVE, card, figure, method, page, tint
from _q2_02_shop import clock, shop

SETS = ("sto-3g", "6-31g*", "def2-tzvp", "cc-pvtz")
ROWS = (("HF", ("HF",), HF), ("LDA", ("LDA",), SLOPE), ("PBE", ("PBE",), SLOPE), ("hybrids", ("B3LYP", "B3LYP-D4", "PBE0", "wB97X-V"), HYBRID), ("MP2", ("MP2",), WAVE), ("CCSD(T)", ("CCSD(T)",), WAVE))


@figure("q2-02-lab-cards-on-the-map", size=(FULL, 3.3), kind="drawing",
        alt="A map with four sets from left to right, STO-3G, 6-31G*, def2-TZVP and cc-pVTZ, and the methods from HF at the bottom to CCSD(T) at the top. Eleven cards with a name and a time lie on it. "
            "Four cards with hybrids lie in one field. Most fields are empty.")
def cards(c):
    page(c, FULL, 3.3)
    b, x0, w, y = shop(), 1.7, (2.25, 2.25, 4.8, 2.25), 1.15
    x = [x0]
    for v in w:
        x.append(x[-1] + v)
    for i, basis in enumerate(SETS):
        c.text(((x[i] + x[i + 1]) / 2, 0.75), STRUT + SET[basis])
    c.arrow((4.6, 0.25), (10.4, 0.25), color="muted", width=0.9)
    c.text((4.5, 0.25), STRUT + "small sets", pos="left", gap=0, color="muted", size="small")
    c.text((10.5, 0.25), STRUT + "large sets", pos="right", gap=0, color="muted", size="small")
    for name, members, colour in ROWS:
        h = 1.95 if len(members) > 1 else 0.98
        c.text((1.6, y + h / 2), STRUT + name, pos="left", gap=0, color=colour)
        for i, basis in enumerate(SETS):
            c.polygon([(x[i], y), (x[i + 1], y), (x[i + 1], y + h), (x[i], y + h)], color="light", fill=None, width=0.8)
            here = [m for m in members if (m, basis) in b]
            for j, m in enumerate(here):
                many = len(here) > 1
                a = x[i] + (0.08 + 2.36 * (j % 2) if many else (w[i] - 2.05) / 2)
                d = y + (1.0 - 0.94 * (j // 2) if many else (h - 0.86) / 2)
                a1 = a + (2.28 if many else 2.05)
                card(c, a, d, a1, d + 0.86, color=COLOUR[m], fill=tint(COLOUR[m], 0.88), width=1.0, r=0.06)
                c.text(((a + a1) / 2, d + 0.62), STRUT + method(m), size="small", color=INK)
                c.text(((a + a1) / 2, d + 0.23), STRUT + clock(b[m, basis]["ethanol"]), size="small", color=INK)
        y += h
