"""A1, Chapter 5, fig:abt-cliff-builder. Three pairs of strength and concentration with the height of the cliff (still picture of cliff-builder)."""

from _a1_05 import ANALYTE, STRUT, TITRANT, draw, graph, height, page, volume, way

from chb.figlib import FULL, figure

PAIRS = ((4.0, 0.1, "0.1"), (4.0, 0.001, "0.001"), (8.0, 0.1, "0.1"))
HEIGHTS = [height(k, c / 2) for k, c, _ in PAIRS]
assert [f"{h:.2f}" for h in HEIGHTS] == ["2.70", "0.78", "0.10"], HEIGHTS


@figure("a1-05-cliff-builder", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three small titration curves. Constant 4 with 0.1 mol/L has a cliff of 2.70 units. Constant 4 with 0.001 mol/L has 0.78. Constant 8 with 0.1 mol/L has 0.10.")
def builder(c):
    page(c, FULL, 2.75)
    for j, ((k, x, name), h) in enumerate(zip(PAIRS, HEIGHTS, strict=True)):
        x0 = 0.85 + 4.4 * j
        f = graph(c, (0, 40), (0, 14), (x0, 1.15, x0 + 3.5, 4.75), range(0, 41, 10), range(0, 15, 2), y="")
        draw(c, f, way(lambda p, k=k, x=x: volume(p, [((k,), x)], cb=x), 0, 40), ANALYTE, 2.2)
        m = x0 + 1.75
        c.text((m, 6.55), STRUT + rf"$\mathrm{{p}}K_\mathrm{{a}} = {k:.0f}$", color=ANALYTE)
        c.text((m, 6.0), STRUT + name + " mol/L", color=ANALYTE)
        c.text((m, 5.3), STRUT + f"height {h:.2f}", color=TITRANT)
    c.text((0.05, 5.15), STRUT + "pH", pos="right", color="mutedtext", gap=0)
