"""F1, Chapter 11, fig:cha-boltzmann-levels. One hundred molecules on the ladder of their vibration: iodine at two temperatures, and nitrogen."""

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11d import IODINE, NA, NITROGEN, ROOM, ladder

from chb.figlib import FULL, figure

PANELS = (("iodine, 25 °C", IODINE, ROOM, LIGHT), ("iodine, 600 K", IODINE, 600, HEAVY), ("nitrogen, 25 °C", NITROGEN, ROOM, MARK))


def dots(step, temperature):
    """One hundred molecules on the rungs, the nearest whole numbers with the sum 100."""
    p = [100 * x for x in ladder(step, temperature, 40)]
    out = [int(x) for x in p]
    for j in sorted(range(41), key=lambda j: out[j] - p[j])[:100 - sum(out)]:
        out[j] += 1
    assert sum(out) == 100 and all(abs(n - x) < 1 for n, x in zip(out, p, strict=True))
    return out


@figure("f1-11-boltzmann-levels", size=(FULL, 3.3), kind="energy-profile",
        alt="Three ladders with one energy axis from 0 to 30 kJ/mol and 100 dots on each. Iodine at 25 degrees has 64, 23, 8, 3, 1 and 1 dots on its six lowest rungs, "
            "2.55 kJ/mol apart. At 600 K the dots reach higher, with 40 on the lowest. Nitrogen has its next rung only at 27.9 kJ/mol, and all 100 dots "
            "stand on the lowest one.")
def boltzmann_levels(c):
    tall = 0.27                                                         # cm for 1 kJ/mol
    for e in (0, 10, 20, 30):
        c.segment((-0.15, e * tall), (0, e * tall), color="ink", width=0.8)
        c.text((-0.25, e * tall), str(e), pos="left", gap=0)
    c.arrow((0, 0), (0, 30 * tall + 0.4), color="ink", width=0.9)
    c.text((-0.2, 30 * tall + 0.75), "energy in kJ/mol", pos="right", gap=0)
    for i, (words, step, temperature, color) in enumerate(PANELS):
        x0, gap = 0.6 + 4.85 * i, step * NA / 1000 * tall
        n = dots(step, temperature)
        assert n[:4] == [[64, 23, 8, 3], [40, 24, 14, 9], [100, 0, 0, 0]][i]
        for j in range(12):
            if j * gap > 29 * tall:
                break
            c.segment((x0, j * gap), (x0 + 4.1, j * gap), color="muted", width=0.8)
            wide = 34
            for m in range(n[j]):
                c.circle((x0 + 0.12 + 0.117 * (m % wide), j * gap + 0.1 + 0.15 * (m // wide)), 0.052, fill=color, color="none", width=0)
            if n[j]:
                c.text((x0 + 4.15, j * gap + 0.12), str(n[j]), pos="right", gap=0, size="scriptsize", color=color)
        c.text((x0 + 2.05, -0.5), words, pos="center", color=color)
