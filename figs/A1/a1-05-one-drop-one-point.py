"""A1, Chapter 5, fig:abt-one-drop. Three stops on the curve of ethanoic acid, each with its crowd as a bar. The moving figure
is interactive/one-drop-one-point/."""

from _a1_05 import ANALYTE, ETHANOIC, FLASK, STRUT, dot, draw, graph, page, ph_at, shares, tint, volume, way

from chb.figlib import FULL, figure

STOPS = (12.5, 24.9, 25.1)
assert [f"{ph_at(v, FLASK):.2f}" for v in STOPS] == ["4.76", "7.15", "10.30"]


@figure("a1-05-one-drop-one-point", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The curve of ethanoic acid with dots at 12.5, 24.9 and 25.1 mL. On the right a bar for each stop: half acid and half ion with pH 4.76, 0.4 percent acid with "
            "pH 7.15, and no acid but free hydroxide with pH 10.30.")
def stops(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 30), (0, 14), (1.1, 1.15, 7.6, 6.3), range(0, 31, 5), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 30))
    for v, y in zip(STOPS, (1.75, 3.6, 5.45), strict=True):
        p = ph_at(v, FLASK)
        dot(c, f(v, p), "#B45309", 0.12)
        part = shares(ETHANOIC, p)[0]
        x0, x1 = 8.6, 13.1
        m = x0 + part * (x1 - x0)
        c.polygon([(m, y), (x1, y), (x1, y + 0.42), (m, y + 0.42)], fill=tint(ANALYTE, 0.9), color=ANALYTE, width=0.8)
        c.polygon([(x0, y), (max(m, x0 + 0.02), y), (max(m, x0 + 0.02), y + 0.42), (x0, y + 0.42)], fill=ANALYTE, color=ANALYTE, width=0.8)
        c.text((x0, y + 0.78), STRUT + f"{v:.1f} mL, pH {p:.2f}", pos="right", gap=0, color="#B45309")
        c.text((x1, y - 0.36), STRUT + (f"{100 * part:.2g} \\% left" if v < 25 else "none left, some hydroxide"), pos="left", gap=0, color=ANALYTE)
    c.text((8.6, 0.6), STRUT + "blue: molecules left, pale: ions", pos="right", gap=0, color="mutedtext")
