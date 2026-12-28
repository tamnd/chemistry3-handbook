"""Q2, Chapter 2, fig:lev-lab. The nine cards of the activity on their map. Data: data/Q2/many-levels."""
from _q2_02 import COLOUR, FULL, HF, HYBRID, INK, SLOPE, STRUT, WAVE, card, figure, method, page, tint
from _q2_02_shop import shop, two

SETS = ("STO-3G", "6-31G*", "cc-pVDZ", "cc-pVTZ")
ROWS = (("HF", ("HF",), HF), ("PBE", ("PBE",), SLOPE), ("hybrids", ("B3LYP", "wB97X-D"), HYBRID), ("MP2", ("MP2",), WAVE), ("CCSD(T)", ("CCSD(T)",), WAVE))


@figure("q2-02-lab-cards-on-the-map", size=(FULL, 2.9), kind="drawing",
        alt="A map with four sets from left to right, STO-3G, 6-31G*, cc-pVDZ and cc-pVTZ, and the methods from HF at the bottom to CCSD(T) at the top. Nine cards with a name and an error lie on it. "
            "Two cards with hybrids lie in one field. Most fields are empty, and six cards lie in the last column.")
def cards(c):
    page(c, FULL, 2.9)
    b, x0, w, y = shop(), 1.7, (2.25, 2.25, 2.25, 4.8), 1.15
    x = [x0]
    for v in w:
        x.append(x[-1] + v)
    for i, basis in enumerate(SETS):
        c.text(((x[i] + x[i + 1]) / 2, 0.75), STRUT + basis)
    c.arrow((4.6, 0.25), (10.4, 0.25), color="muted", width=0.9)
    c.text((4.5, 0.25), STRUT + "small sets", pos="left", gap=0, color="muted", size="small")
    c.text((10.5, 0.25), STRUT + "large sets", pos="right", gap=0, color="muted", size="small")
    for name, members, colour in ROWS:
        h = 1.12
        c.text((1.6, y + h / 2), STRUT + name, pos="left", gap=0, color=colour)
        for i, basis in enumerate(SETS):
            c.polygon([(x[i], y), (x[i + 1], y), (x[i + 1], y + h), (x[i], y + h)], color="light", fill=None, width=0.8)
            here = [m for m in members if (m, basis) in b]
            for j, m in enumerate(here):
                a = x[i] + (w[i] - 2.05 * len(here) - 0.15 * (len(here) - 1)) / 2 + 2.2 * j
                d = y + (h - 0.92) / 2
                card(c, a, d, a + 2.05, d + 0.92, color=COLOUR[m], fill=tint(COLOUR[m], 0.88), width=1.0, r=0.06)
                c.text((a + 1.02, d + 0.66), STRUT + method(m), size="small", color=INK)
                c.text((a + 1.02, d + 0.25), STRUT + two(b[m, basis]["size"]) + " kJ/mol", size="small", color=INK)
        y += h
