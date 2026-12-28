"""E4, Chapter 9, Section 9.2: the two sheets of kaolinite, the elements that stay and that go, two hills, the wrong idea of the sugar, and the check on what stays."""

# names
from _e4_wea import BLUE, CLAY, FULL, GREY, LINE, MARK, PLAG, RUST, W, BACK, FILL, arrow, block, cross, dot, drop, figure, grain, grid, hook, page, plot, powers, says, soft, tint, words
# end

SI, AL, OX = "#B7791F", "#64748B", "#DC2626"
SHARE = {"Ca": 4.33, "Na": 4.30, "Mg": 2.25, "K": 1.07, "Si": 0.78, "Fe": 0.07, "Al": 0.011}      # feth1964, short-lived springs; also in the table of the section


def layer(c, y, x0, n, a=1.36):
    """One layer of kaolinite: a sheet of tetrahedra (silicon) below, a sheet of octahedra (aluminium) above, as a plan."""
    for k in range(n):
        x = x0 + a * k
        c.path([(x, y), (x + a, y), (x + a / 2, y + 0.62)], closed=True, color=SI, width=1.1, fill=tint(SI, 0.6), layer=FILL)
        c.path([(x + 0.12, y + 0.62), (x + a - 0.12, y + 0.62), (x + a + 0.1, y + 1.28), (x + 0.34, y + 1.28)], closed=True, color=AL, width=1.1, fill=tint(AL, 0.6), layer=FILL)
        for u, v in ((x, y), (x + a / 2, y + 0.62), (x + a, y)):
            c.circle((u, v), 0.09, fill=OX, color=OX, width=0.5, layer=MARK)
        for u in (x + 0.34, x + a + 0.1):
            c.circle((u, y + 1.28), 0.11, fill="#ffffff", color=OX, width=1.3, layer=MARK)


@figure("e4-09-two-sheets-of-kaolinite", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Two layers of kaolinite from the side. Each has a row of triangles, the sheet of silicon, and on it a row of four-sided shapes, the sheet of aluminium. Between the two layers dashed lines show hydrogen bonds.")
def sheets(c):
    page(c, FULL, 2.15)
    x0, n, a = 0.5, 5, 1.36
    for y in (1.2, 3.65):
        layer(c, y, x0, n)
        words(c, 8.0, y + 0.95, "sheet with aluminium", pos="right")
        words(c, 8.0, y + 0.3, "sheet with silicon", pos="right")
        c.path([(12.0, y - 0.05), (12.2, y - 0.05), (12.2, y + 1.33), (12.0, y + 1.33)], color=LINE, width=1.2)
        words(c, 12.75, y + 0.64, ["one", "layer"])
    for k in range(n):
        x = x0 + a * k
        c.segment((x + 0.34, 1.2 + 1.4), (x + 0.02, 3.65 - 0.12), color=GREY, width=1.0, dash="dashed")
    words(c, 8.0, 3.1, "only hydrogen bonds", pos="right")
    for x, name, fill in ((0.9, "oxygen", OX), (3.3, "OH", "#ffffff")):
        c.circle((x, 0.62), 0.11, fill=fill, color=OX, width=1.2, layer=MARK)
        words(c, x + 0.12, 0.62, name, pos="right")
    words(c, 5.0, 0.62, "Silicon and aluminium sit inside the shapes.", pos="right", colour="mutedtext")


@figure("e4-09-aluminium-does-not-move", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: bars of the share that is still there when an albite has become kaolinite: sodium oxide 0, silica one third, aluminium oxide all. Right: a scale with powers of ten where calcium and sodium stand above 1, silicon near 1, iron at 0.07 and aluminium at 0.01.")
def moves(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.0, 1.3, 5.0, 5.7), (0, 3), (0, 100), (), (0, 50, 100), "", r"\% still there", drop=0.9)
    for k, (name, v, colour) in enumerate(((r"$\mathrm{Na_2O}$", 0, "#C026D3"), (r"$\mathrm{SiO_2}$", 100 / 3, SI), (r"$\mathrm{Al_2O_3}$", 100, AL))):
        block(c, at, k + 0.2, k + 0.8, v, colour) if v else c.segment(at(k + 0.2, 0), at(k + 0.8, 0), color=colour, width=3)
        words(c, at(k + 0.5, 0)[0], 0.95, name)
    says(c, 5.2, 0.35, "computed: albite to kaolinite")
    rows = SHARE
    names = ["Ca", "Na", "Mg", "K", "Si", "Fe", "Al"]
    at = powers(c, (7.0, 1.3, W - 0.6, 5.7), (0.01 / 1.6, 10), (0.01 / 1.6, 10), (), ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")), "", "water over rock", minor=False)
    for k, e in enumerate(names):
        x = 7.45 + 0.83 * k
        y = at(1, rows[e])[1]
        c.segment((x, 1.3), (x, y), color="light", width=1.0, layer=BACK)
        dot(c, x, y, colour=RUST if e == "Fe" else AL if e == "Al" else BLUE, r=0.13)
        words(c, x, 0.95, f"$\\mathrm{{{e}}}$")
    c.segment((7.0, at(1, 1)[1]), (W - 0.6, at(1, 1)[1]), color=LINE, width=1.1, dash="dashed")
    says(c, W - 0.2, 0.35, "measured: granite to spring")



@figure("e4-09-red-hill-white-clay", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two hills cut open. On both, fresh granite lies below and clay above. The left granite has many dark grains and its clay is red. The right granite has none and its clay is white.")
def hills(c):
    page(c, FULL, 2.4)
    for k, (x, soil, name, rock) in enumerate(((0.3, "#C2410C", "red clay", "granite with biotite"), (6.95, "#F3EFE6", "white clay", "granite without biotite"))):
        top = soft([(x, 2.2), (x + 1.2, 3.3), (x + 2.7, 4.6), (x + 4.2, 4.5), (x + 5.4, 3.3), (x + 6.2, 2.4)])
        c.path([(x, 0.3), *top, (x + 6.2, 0.3)], closed=True, color=LINE, width=1.0, fill=tint(soil, 0.35) if k == 0 else soil, layer=BACK)
        low = [(u, min(0.5 * v + 0.45, v)) for u, v in top]
        c.path([(x, 0.3), *low, (x + 6.2, 0.3)], closed=True, color=LINE, width=1.0, fill=tint(GREY, 0.75), layer=FILL)
        for i in range(24):
            row, col = divmod(i, 8)
            u = x + 0.45 + 0.72 * col + 0.3 * (row % 2) + 0.1 * ((i * 5) % 3 - 1)
            v = 0.55 + 0.42 * row + 0.07 * ((i * 7) % 5 - 2)
            colour = "#3F2A14" if (k == 0 and (i * 5) % 7 < 3) else (PLAG if i % 2 else "#FFFFFF")
            c.polygon([(u - 0.13, v - 0.08), (u + 0.12, v - 0.1), (u + 0.14, v + 0.09), (u - 0.1, v + 0.1)], fill=colour, color=LINE, width=0.5, layer=MARK)
        words(c, x + 3.3, 3.35, r"\textbf{" + name + "}")
        words(c, x + 3.1, 5.35, rock)
        c.path([(x + 5.35, 5.1), (x + 5.55, 3.4), (x + 5.2, 1.6)], arrow="->", color=LINE, width=1.0)


@figure("e4-09-error-it-dissolves-like-sugar", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rows with a grain and a glass. The upper row is crossed out: the glass holds only a solution. The lower row has a tick: the glass holds a solution with sodium ions and silica, and clay lies at the bottom.")
def sugar(c):
    page(c, FULL, 2.6)

    def glass(x, y, clay):
        c.path([(x, y), (x + 2.6, y), (x + 2.6, y + 1.75), (x, y + 1.75)], closed=True, color=None, width=0, fill=tint(BLUE, 0.85), layer=BACK)
        if clay:
            c.path(soft([(x, y + 0.45), (x + 0.6, y + 0.62), (x + 1.7, y + 0.55), (x + 2.6, y + 0.42)]) + [(x + 2.6, y), (x, y)], closed=True, color=CLAY, width=0.8, fill=tint(CLAY, 0.5), layer=FILL)
        c.path([(x, y + 2.2), (x, y), (x + 2.6, y), (x + 2.6, y + 2.2)], color=LINE, width=1.6)

    for y, ok in ((3.75, False), (0.4, True)):
        grain(c, 1.7, y + 1.1, 0.9, PLAG)
        words(c, 1.7, y + 1.1, "feldspar", gap=0)
        arrow(c, 3.0, y + 1.1, 4.4, y + 1.1, colour=LINE)
        glass(4.9, y, ok)
        words(c, 6.2, y + 1.25, r"$\mathrm{Na^+}$, $\mathrm{H_4SiO_4}$")
        (hook if ok else cross)(c, 8.35, y + 1.05, r=0.3)
    words(c, 8.9, 4.85, ["nothing is left,", "as with sugar"], pos="right")
    words(c, 8.9, 1.5, ["a clay is left, with all", "of the aluminium"], pos="right")
    words(c, 6.2, 0.65, "clay", gap=0)


@figure("e4-09-check-what-stays", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four elements of a granite: sodium in feldspar, silicon in all minerals, aluminium in feldspar and mica, iron in biotite. Two columns are empty: leaves or stays, and in which mineral at the end.")
def stays(c):
    page(c, FULL, 1.75)
    h = 2.54 * 1.75
    grid(c, 0.2, h - 0.15, (2.5, 3.9, 3.0, 3.65),
         [("element", "where in the granite", "leaves or stays?", "in which mineral?"), ("sodium", "plagioclase", None, None), ("silicon", "all its minerals", None, None),
          ("aluminium", "feldspars and micas", None, None), ("iron", "biotite", None, None)], height=0.78)
