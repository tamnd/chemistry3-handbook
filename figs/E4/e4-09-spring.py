"""E4, Chapter 9, Section 9.4: snow and two kinds of springs, the two ways of the snow, the balance of a litre, who gives the silica, and the check on two springs."""

# names
from _e4_wea import BIO, BLUE, CALC, CLAY, FULL, GAIN, GREY, KFS, LINE, PLAG, W, WATER, BACK, FILL, drop, figure, grid, minerals_of, page, rect, says, soft, tint, words
# end


@figure("e4-09-snow-spring-spring", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Six substances, each with three bars for snow, short-lived springs and long-lived springs. Silica rises from 3 to 273 and 409 micromoles in a litre, hydrogencarbonate from 47 to 328 and 895. Chloride is the same in snow and in the short-lived springs.")
def waters(c):
    page(c, FULL, 2.9)
    x0, y0, y1, top = 1.5, 1.35, 5.9, 900
    for v in (0, 300, 600, 900):
        y = y0 + (y1 - y0) * v / top
        c.segment((x0, y), (W - 0.3, y), color="light" if v else "ink", width=0.7 if v else 1.0, layer=BACK)
        words(c, x0 - 0.1, y, str(v), pos="left")
    kinds = (("snow", "snow", "#93C5FD"), ("short", "short-lived springs", "#2563EB"), ("long", "long-lived springs", "#1E3A8A"))
    for k, (s, name) in enumerate((("SiO2", r"$\mathrm{SiO_2}$"), ("Ca", r"$\mathrm{Ca^{2+}}$"), ("Mg", r"$\mathrm{Mg^{2+}}$"), ("Na", r"$\mathrm{Na^+}$"), ("HCO3", r"$\mathrm{HCO_3^-}$"), ("Cl", r"$\mathrm{Cl^-}$"))):
        x = x0 + 0.35 + 1.93 * k
        for j, (w, _, colour) in enumerate(kinds):
            v = y0 + (y1 - y0) * WATER[w][s] / top
            rect(c, x + 0.46 * j, y0, x + 0.46 * j + 0.4, v, colour=colour, width=0.8, fill=tint(colour, 0.35), layer=FILL)
        words(c, x + 0.68, y0 - 0.4, name)
    words(c, 0.4, 6.5, "µmol in one litre", pos="right", colour="mutedtext")
    for x, (_, name, colour) in zip((4.4, 6.1, 9.8), kinds):
        rect(c, x, 6.95, x + 0.35, 7.2, colour=colour, width=0.8, fill=tint(colour, 0.35), layer=FILL)
        words(c, x + 0.4, 7.07, name, pos="right")
    says(c, W - 0.2, 0.35, "measured, means")


@figure("e4-09-where-the-snow-goes", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A slope cut open. Snow lies at the top. One way runs a short distance through the soil to a spring high on the slope. Another way goes deep through cracks in the granite to a spring at the foot.")
def snow(c):
    page(c, FULL, 2.7)
    top = [(0.3, 5.9), (2.6, 5.7), (5.2, 4.6), (8.2, 3.2), (11.0, 2.2), (W - 0.3, 1.9)]
    s = soft(top)
    c.path([(0.3, 0.3), *s, (W - 0.3, 0.3)], closed=True, color=LINE, width=1.0, fill=tint(GREY, 0.75), layer=BACK)
    c.path([*s, *reversed([(u, v - 0.75) for u, v in s])], closed=True, color=None, width=0, fill=tint(CLAY, 0.45), layer=BACK)
    c.path(soft([(0.3, 5.9), (0.6, 6.45), (2.2, 6.4), (3.2, 5.6), (3.4, 5.4), (2.6, 5.7)]), closed=True, color=BLUE, width=1.0, fill="#FFFFFF", layer=FILL)
    words(c, 1.6, 6.05, "snow")
    for pts in ([(1.0, 4.9), (1.5, 3.4), (1.2, 1.8), (1.9, 0.6)], [(3.3, 4.3), (3.0, 2.9), (4.2, 1.8), (4.0, 0.6)], [(5.6, 3.4), (6.3, 2.2), (6.0, 0.9)], [(1.5, 3.4), (3.0, 2.9)], [(4.2, 1.8), (6.3, 2.2), (8.8, 1.6)]):
        c.path(pts, color=GREY, width=1.0, layer=FILL)
    c.path(soft([(2.6, 5.25), (4.2, 4.7), (5.8, 4.0), (6.75, 3.75)]), arrow="->", color=BLUE, width=2.2)
    c.path(soft([(1.0, 5.4), (1.05, 4.9), (1.5, 3.4), (3.0, 2.9), (4.2, 1.8), (6.3, 2.2), (8.8, 1.6), (10.7, 2.05)]), arrow="->", color="#1E3A8A", width=2.2)
    drop(c, 7.1, 3.95, 0.16)
    drop(c, 11.1, 2.45, 0.16)
    words(c, 7.4, 5.7, ["short-lived spring,", "old water from the soil"], pos="right")
    c.segment((7.5, 5.15), (7.18, 4.35), color=LINE, width=0.8)
    words(c, 10.7, 3.6, ["long-lived spring,", "runs all year"], pos="right")
    c.segment((11.2, 3.15), (11.15, 2.85), color=LINE, width=0.8)
    words(c, 9.0, 4.4, "soil and rotten rock")
    c.segment((8.9, 4.1), (8.4, 2.75), color=LINE, width=0.8)
    words(c, 9.9, 0.95, "granite with cracks")


@figure("e4-09-balance-of-a-spring", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table. 179.4 plagioclase give 111.8 sodium, 67.6 calcium and 223.6 silica. 7.3 biotite give 7.3 potassium, 21.8 magnesium and 14.5 silica. 12.4 K-feldspar give 12.4 potassium and 24.9 silica. The silica sums to 263, measured are 270.")
def balance(c):
    page(c, FULL, 2.3)
    h = 2.54 * 2.3
    g = GAIN["short"]
    pl, an, bio, kf = minerals_of(g)
    f = lambda v: f"{v:.1f}"  # noqa: E731
    silica = (2 * g["Na"], 2 * bio, 2 * kf)
    acid = (g["Na"] + 2 * g["Ca"], bio * 7, kf)
    assert abs(sum(silica) - 263) < 0.1 and abs(sum(acid) - 310.3) < 0.1
    rows = [("µmol", "amount", r"$\mathrm{Na^+}$", r"$\mathrm{Ca^{2+}}$", r"$\mathrm{Mg^{2+}}$", r"$\mathrm{K^+}$", "silica", r"$\mathrm{HCO_3^-}$"),
            ("plagioclase An38", f(pl), f(g["Na"]), f(g["Ca"]), None, None, f(silica[0]), f(acid[0])),
            ("biotite", f(bio), None, None, f(g["Mg"]), f(bio), f(silica[1]), f(acid[1])),
            ("K-feldspar", f(kf), None, None, None, f(kf), f(silica[2]), f(acid[2])),
            ("sum", None, f(g["Na"]), f(g["Ca"]), f(g["Mg"]), f(g["K"]), f(sum(silica)), f(sum(acid))),
            ("measured gain", None, f(g["Na"]), f(g["Ca"]), f(g["Mg"]), f(g["K"]), f(g["SiO2"]), f(g["HCO3"]))]
    grid(c, 0.2, h - 0.15, (3.05, 1.5, 1.35, 1.35, 1.35, 1.35, 1.45, 1.65), rows, height=0.8, bold=False,
         fills={(4, 6): tint("#F59E0B", 0.7), (5, 6): tint("#F59E0B", 0.7), (4, 7): tint(CALC, 0.8), (5, 7): tint(CALC, 0.8)})
    words(c, 0.3, 0.45, "The shaded pairs were not used to find the amounts.", pos="right", colour="mutedtext")


@figure("e4-09-feldspar-does-the-work", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="One long bar for the 263 micromoles of silica of the first spring. 85 percent come from plagioclase, 9 percent from K-feldspar, 6 percent from biotite, and nothing from quartz.")
def work(c):
    page(c, FULL, 1.75)
    g = GAIN["short"]
    _, _, bio, kf = minerals_of(g)
    parts = (("plagioclase", 2 * g["Na"], PLAG), ("K-feldspar", 2 * kf, KFS), ("biotite", 2 * bio, BIO))
    total = sum(v for _, v, _ in parts)
    assert [round(100 * v / total) for _, v, _ in parts] == [85, 9, 6]
    x0, width = 0.4, W - 0.8
    x = x0
    for name, v, colour in parts:
        u = x + width * v / total
        rect(c, x, 1.9, u, 3.0, colour=colour, width=1.2, fill=tint(colour, 0.5), layer=FILL)
        if name == "plagioclase":
            words(c, (x + u) / 2, 2.45, name + r", 85\%")
        else:
            m, z = (x + u) / 2, (10.6 if name == "K-feldspar" else 12.4)
            words(c, z, 3.85, name + (r", 9\%" if name == "K-feldspar" else r", 6\%"))
            c.segment((z, 3.6), (m, 3.05), color=LINE, width=0.8)
        x = u
    c.segment((x, 1.7), (x, 3.2), color=GREY, width=2.4)
    words(c, 12.4, 1.3, r"quartz, 0\%")
    says(c, 5.0, 0.6, "computed, 263 µmol of silica")


@figure("e4-09-check-which-rock-is-above", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="A table with two invented springs. Spring 1 has 1400 calcium, 60 magnesium, 30 sodium, 70 silica and 2940 hydrogencarbonate. Spring 2 has 90, 20, 150, 290 and 375.")
def above(c):
    page(c, FULL, 1.45)
    h = 2.54 * 1.45
    one, two = (1400, 60, 30, 8, 20, 70), (90, 20, 150, 25, 20, 290)
    hc = [2 * a + 2 * m + n + k - cl for a, m, n, k, cl, _ in (one, two)]
    assert hc == [2938, 375]
    rows = [("µmol in one litre", r"$\mathrm{Ca^{2+}}$", r"$\mathrm{Mg^{2+}}$", r"$\mathrm{Na^+}$", r"$\mathrm{K^+}$", r"$\mathrm{Cl^-}$", r"$\mathrm{SiO_2}$", r"$\mathrm{HCO_3^-}$")]
    for name, r, b in (("spring 1", one, "2940"), ("spring 2", two, "375")):
        rows.append((name, *(str(v) for v in r), b))
    grid(c, 0.2, h - 0.15, (3.2, 1.4, 1.4, 1.4, 1.3, 1.3, 1.4, 1.65), rows, height=0.8, bold=False)
    says(c, W - 0.2, 0.45, "invented")
