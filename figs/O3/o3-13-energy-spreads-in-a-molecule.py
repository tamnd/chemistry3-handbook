"""O3, Chapter 13: energy spreads in a molecule."""

from _o3_13 import INK, OUT, lines, mix, model, page, words
from chb.figlib import FULL, figure


@figure("o3-13-energy-spreads-in-a-molecule", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Four rows of six joined atoms at 0, 0.2, 1 and 5 picoseconds. At the start only the first atom has a dark ring. "
            "Later the ring of the first atom is lighter and those of its neighbours are darker. After 5 picoseconds all six are "
            "nearly equal.")
def energy_spreads_in_a_molecule(c):
    page(c, FULL, 2.1)
    e, step, rate, shown = [1.0, 0, 0, 0, 0, 0], 0.002, 4.0, {}
    for n in range(2501):
        if n in (0, 100, 500, 2500):
            shown[n] = list(e)
        flow = [rate * step * (e[i] - e[i + 1]) for i in range(5)]
        for i, f in enumerate(flow):
            e[i] -= f
            e[i + 1] += f
    assert max(e) - min(e) < 0.02
    for k, (n, row) in enumerate(shown.items()):
        y = 4.6 - 1.15 * k
        words(c, 2.5, y, f"{n * step:g} ps", pos="left")
        for i, v in enumerate(row):
            x = 3.4 + 1.45 * i
            if i:
                c.segment((x - 1.45, y), (x, y), color=INK, width=2.0)
        for i, v in enumerate(row):
            x = 3.4 + 1.45 * i
            c.circle((x, y), 0.46, fill=mix("#FFF7E6", "#B45309", min(1.0, v ** 0.6)), color=OUT, width=0.6, layer=3)
            c.circle((x, y), 0.22, fill=INK, color="white", width=0.8, layer=3)
    lines(c, 12.3, 4.6, ["all in", "one end"], "mutedtext")
    lines(c, 12.3, 1.15, ["shared", "by all"], "mutedtext")
    model(c, 13.2, 0.25)
