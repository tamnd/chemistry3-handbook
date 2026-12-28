"""E4, Chapter 9, opening and Section 9.1: the step at the church, the three views, two ways to break a stone, rain that becomes an acid, a feldspar that becomes a clay, and the check on who pays."""

# names
from _e4_wea import BIO, BLUE, CALC, CLAY, FULL, GREY, KFS, LINE, MARK, PLAG, QUARTZ, RUST, W, AIR, BACK, FILL, arrow, cloud, drop, figure, grain, grid, page, panel, rect, says, soft, tint, words
# end

GRAINS = [(PLAG, 0.38), (QUARTZ, 0.6), (KFS, 0.4), (PLAG, 0.38), (QUARTZ, 0.6), (BIO, 0.1), (KFS, 0.4), (PLAG, 0.38), (QUARTZ, 0.6), (PLAG, 0.38), (KFS, 0.4), (BIO, 0.1)]


def granite(c, x0, y0, x1, y1, size=0.5, shift=0, layer=BACK):
    """A cut through a granite: a field of grains that fill the rectangle."""
    nx, ny = max(1, round((x1 - x0) / size)), max(1, round((y1 - y0) / size))
    w, h = (x1 - x0) / nx, (y1 - y0) / ny

    def corner(i, j):
        if i in (0, nx) or j in (0, ny):
            return x0 + i * w, y0 + j * h
        a = ((i * 37 + j * 71 + shift * 13) % 17) / 17 - 0.5
        b = ((i * 53 + j * 29 + shift * 7) % 19) / 19 - 0.5
        return x0 + (i + 0.55 * a) * w, y0 + (j + 0.55 * b) * h

    for i in range(nx):
        for j in range(ny):
            colour, share = GRAINS[(i * 5 + j * 7 + shift) % len(GRAINS)]
            c.path([corner(i, j), corner(i + 1, j), corner(i + 1, j + 1), corner(i, j + 1)], closed=True, color=LINE, width=0.5, fill=tint(colour, share), layer=layer)


@figure("e4-09-opening-church-step", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A granite step in front of a door. Drops fall from the roof on its right end, and there the face is rough and pitted. In the joint below the step lie loose pale grains of quartz and a soft pale mass.")
def opening(c):
    page(c, FULL, 2.9)
    h = 2.54 * 2.9
    rect(c, 0.2, 0.2, W - 0.2, h - 0.2, colour=None, width=0, fill=tint("#D6CFC4", 0.6), layer=BACK)
    for k in range(5):                                               # the wall
        y = 3.7 + 0.72 * k
        c.segment((0.2, y), (3.0, y), color=GREY, width=0.6, layer=BACK)
        c.segment((8.0, y), (W - 0.2, y), color=GREY, width=0.6, layer=BACK)
        for x in ([0.9, 2.2] if k % 2 else [1.5]) + ([9.2, 11.0, 12.6] if k % 2 else [8.6, 10.2, 11.8]):
            c.segment((x, y), (x, min(y + 0.72, h - 0.2)), color=GREY, width=0.6, layer=BACK)
    rect(c, 3.0, 3.7, 8.0, h - 0.2, colour=BIO, width=1.4, fill=tint(BIO, 0.5), layer=BACK)
    for x in (4.25, 5.5, 6.75):
        c.segment((x, 3.7), (x, h - 0.2), color=BIO, width=0.8)
    c.circle((7.4, 5.4), 0.13, fill=LINE, color=LINE, width=0.6)
    granite(c, 1.2, 1.9, 12.4, 3.68, size=0.42)
    top = [(1.2, 3.7), (1.2, 3.62), (3.2, 3.5), (5.6, 3.36), (7.8, 3.48), (9.4, 3.6), (9.8, 3.5), (10.0, 3.57), (10.3, 3.38), (10.6, 3.52), (10.9, 3.33), (11.25, 3.5), (11.5, 3.36), (11.9, 3.55), (12.4, 3.6), (12.4, 3.7)]
    c.path(top, closed=True, color=None, width=0, fill=tint("#D6CFC4", 0.6), layer=FILL)
    c.path(top[1:-1], color=LINE, width=1.4)
    c.path([(1.2, 3.62), (1.2, 1.9), (12.4, 1.9), (12.4, 3.6)], color=LINE, width=1.4)
    for x, y in ((10.3, 6.6), (10.9, 5.5), (10.5, 4.5), (11.5, 6.0), (11.4, 4.3)):
        drop(c, x, y, 0.12)
    rect(c, 0.2, 0.2, W - 0.2, 1.05, colour=None, width=0, fill=tint(GREY, 0.55), layer=BACK)
    c.segment((0.2, 1.05), (W - 0.2, 1.05), color=LINE, width=1.0)
    c.path(soft([(8.3, 1.05), (9.0, 1.3), (10.2, 1.62), (11.3, 1.6), (12.2, 1.35), (12.9, 1.05)]), closed=True, color=CLAY, width=0.8, fill=tint(CLAY, 0.6), layer=FILL)
    for k, (x, y) in enumerate(((8.9, 1.2), (9.5, 1.28), (10.1, 1.5), (10.7, 1.42), (11.3, 1.3), (11.9, 1.25), (12.5, 1.15), (10.4, 1.18), (9.9, 1.12))):
        grain(c, x, y, 0.13, QUARTZ, turn=k, share=0.75)
    words(c, 3.3, 1.45, "the joint below the step")
    arrow(c, 5.5, 1.45, 8.3, 1.3, colour=LINE, width=1.0)
    words(c, 4.0, 0.62, "quartz grains in something soft and pale")


@figure("e4-09-three-views-granite-to-clay", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. Left: a granite block from which grains fall. Middle: a face of feldspar with water, where a hydrogen ion goes in and a sodium ion comes out. Right: feldspar, carbon dioxide and water become clay, sodium, hydrogencarbonate and silica.")
def views(c):
    page(c, FULL, 2.7)
    h = 2.54 * 2.7
    x = [0.15, 4.4, 8.85, W - 0.15]
    for k, t in enumerate(("what you see", "the model", "the signs")):
        panel(c, x[k], 0.2, x[k + 1] - 0.2, h - 0.15, t)
    granite(c, 0.6, 2.5, 3.7, 5.2, size=0.5, shift=2)
    c.path([(0.6, 5.2), (0.6, 2.5), (3.7, 2.5), (3.7, 4.3), (3.4, 4.5), (3.35, 4.9), (2.9, 5.0), (2.7, 5.2)], closed=True, color=LINE, width=1.4)
    c.path([(3.75, 5.25), (3.75, 4.3), (3.4, 4.5), (3.35, 4.9), (2.9, 5.0), (2.7, 5.25)], closed=True, color=None, width=0, fill=tint(GREY, 0.94), layer=FILL)
    for k, (u, v) in enumerate(((1.0, 1.55), (1.7, 1.45), (2.4, 1.6), (3.1, 1.45), (3.65, 1.7))):
        grain(c, u, v, 0.17, QUARTZ, turn=k, share=0.7)
    c.path(soft([(0.5, 1.2), (1.4, 1.4), (2.6, 1.38), (3.9, 1.2)]), closed=True, color=CLAY, width=0.8, fill=tint(CLAY, 0.55), layer=BACK)
    words(c, 2.2, 0.72, "sand and clay")
    rect(c, 4.7, 1.3, 6.2, 5.6, colour=PLAG, width=1.2, fill=tint(PLAG, 0.7), layer=BACK)
    rect(c, 6.2, 1.3, 8.35, 5.6, colour=None, width=0, fill=tint(BLUE, 0.88), layer=BACK)
    words(c, 5.4, 5.2, "feldspar")
    words(c, 7.3, 5.2, "water")
    for y in (2.2, 3.1, 4.4):
        c.circle((5.85, y), 0.24, fill=tint("#C026D3", 0.7), color="#C026D3", width=1.0)
        words(c, 5.85, y, r"$\mathrm{Na}$", gap=0)
    c.circle((7.85, 4.35), 0.24, fill="#ffffff", color=LINE, width=1.0)
    words(c, 7.85, 4.35, r"$\mathrm{H^+}$", gap=0)
    arrow(c, 7.5, 4.35, 6.4, 4.0, colour=LINE, width=1.4)
    arrow(c, 6.2, 3.1, 7.33, 2.83, colour="#C026D3", width=1.4)
    c.circle((7.75, 2.75), 0.31, fill=tint("#C026D3", 0.7), color="#C026D3", width=1.0)
    words(c, 7.75, 2.75, r"$\mathrm{Na^+}$", gap=0)
    words(c, 6.5, 0.72, "one goes in, one comes out")
    m = (x[2] + x[3] - 0.2) / 2
    words(c, m, 5.1, r"$2\,\mathrm{NaAlSi_3O_8}$")
    words(c, m, 4.6, r"$+\ 2\,\mathrm{CO_2} + 11\,\mathrm{H_2O}$")
    arrow(c, m, 4.25, m, 3.65, colour=LINE, width=1.4)
    words(c, m, 3.3, r"$\mathrm{Al_2Si_2O_5(OH)_4}$")
    words(c, m, 2.8, r"$+\ 2\,\mathrm{Na^+} + 2\,\mathrm{HCO_3^-}$")
    words(c, m, 2.3, r"$+\ 4\,\mathrm{H_4SiO_4}$")
    words(c, m, 1.35, "a clay and a solution")


@figure("e4-09-break-or-react", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A block of granite in the middle. To the left, force gives many small blocks with the same grains. To the right, reaction gives quartz grains, clay and water with ions.")
def ways(c):
    page(c, FULL, 2.6)
    h = 2.54 * 2.6
    granite(c, 5.6, 3.6, 7.9, 5.6, size=0.5)
    rect(c, 5.6, 3.6, 7.9, 5.6, colour=LINE, width=1.4)
    words(c, 6.75, 5.98, "granite")
    arrow(c, 5.3, 4.6, 4.2, 4.6, colour=LINE)
    arrow(c, 8.2, 4.6, 9.3, 4.6, colour=LINE)
    words(c, 4.75, 5.0, r"\textbf{force}")
    words(c, 8.75, 5.0, r"\textbf{reaction}")
    for i in range(3):
        for j in range(3):
            u, v = 0.5 + 1.25 * i, 2.75 + 1.05 * j
            granite(c, u, v, u + 0.85, v + 0.75, size=0.42, shift=i + 3 * j)
            rect(c, u, v, u + 0.85, v + 0.75, colour=LINE, width=1.0)
    words(c, 2.1, 2.1, ["the same minerals,", "more face"])
    c.path(soft([(9.6, 2.8), (9.9, 3.5), (11.2, 3.75), (12.7, 3.5), (13.1, 2.8)]), closed=True, color=CLAY, width=0.9, fill=tint(CLAY, 0.55), layer=FILL)
    for k, (u, v) in enumerate(((10.1, 3.05), (10.8, 3.2), (11.6, 3.1), (12.4, 3.15))):
        grain(c, u, v, 0.2, QUARTZ, turn=k, share=0.75)
    words(c, 11.35, 4.0, "clay and quartz")
    drop(c, 10.2, 4.9, 0.22)
    drop(c, 12.5, 4.9, 0.22)
    words(c, 11.35, 5.5, "ions and silica")
    words(c, 11.35, 4.95, "in the water")
    words(c, 11.35, 2.1, ["new substances,", "some of the rock is gone"])
    c.path(soft([(2.1, 1.55), (3.0, 0.95), (6.7, 0.8), (10.2, 0.95), (11.2, 1.5)]), arrow="->", color=RUST, width=1.6)
    words(c, 6.7, 0.42, "more face, quicker reaction")


@figure("e4-09-rain-becomes-an-acid", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A large drop of rain takes up carbon dioxide from the air. One litre holds 14.7 micromoles of dissolved carbon dioxide, 2.6 of hydrogen ions and 2.6 of hydrogencarbonate. The pH is 5.6.")
def rain(c):
    page(c, FULL, 2.4)
    h = 2.54 * 2.4
    cloud(c, 1.9, 4.6, 1.3)
    words(c, 1.95, 4.65, r"air with $\mathrm{CO_2}$")
    arrow(c, 3.5, 4.3, 4.6, 3.7, colour=LINE)
    drop(c, 6.3, 2.5, 1.55)
    words(c, 6.3, 3.2, "one litre of rain")
    words(c, 6.3, 2.5, r"\textbf{pH 5.6}")
    words(c, 6.3, 1.8, r"at 25 °C")
    k = 3.6 / 14.7
    for y, n, name, colour in ((4.5, 14.7, r"$\mathrm{CO_2}$ in the water", AIR), (3.0, 2.6, r"$\mathrm{H^+}$", RUST), (1.5, 2.6, r"$\mathrm{HCO_3^-}$", CALC)):
        rect(c, 8.7, y - 0.25, 8.7 + k * n, y + 0.25, colour=colour, width=1.2, fill=tint(colour, 0.6), layer=FILL)
        words(c, 8.7, y + 0.55, name, pos="right", gap=0)
        words(c, 8.7 + k * n + 0.1, y, f"{n}", pos="right", gap=1)
    says(c, W - 0.2, 0.4, "computed, in µmol")


@figure("e4-09-one-solid-becomes-another", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="On the left two units of albite with 2 sodium, 2 aluminium and 6 silicon. On the right kaolinite with 2 aluminium and 2 silicon, and water with 2 sodium and 4 silicon.")
def solid(c):
    page(c, FULL, 2.8)
    h = 2.54 * 2.8
    na, al, si = "#C026D3", "#64748B", "#B7791F"

    def balls(x, y, n, colour, name, gap=0.62):
        for k in range(n):
            c.circle((x + gap * k, y), 0.26, fill=tint(colour, 0.65), color=colour, width=1.1, layer=MARK)
            words(c, x + gap * k, y, f"$\\mathrm{{{name}}}$", gap=0)

    panel(c, 0.2, 1.0, 4.7, h - 0.2, "two albites, a solid", PLAG, 0.88)
    balls(0.75, 5.2, 2, na, "Na")
    balls(0.75, 4.2, 2, al, "Al")
    balls(0.75, 3.2, 6, si, "Si")
    words(c, 2.45, 1.75, r"$2\,\mathrm{NaAlSi_3O_8}$")
    panel(c, 8.4, 3.75, W - 0.2, h - 0.2, "water", BLUE, 0.9)
    balls(8.95, 5.5, 2, na, "Na")
    balls(8.95, 4.5, 4, si, "Si")
    words(c, 11.55, 5.5, r"$+\ 2\,\mathrm{HCO_3^-}$", pos="center")
    panel(c, 8.4, 1.0, W - 0.2, 3.5, "one kaolinite, a solid", CLAY, 0.85)
    balls(8.95, 2.5, 2, al, "Al")
    balls(8.95, 1.6, 2, si, "Si")
    words(c, 11.7, 2.05, r"$\mathrm{Al_2Si_2O_5(OH)_4}$")
    arrow(c, 4.95, 4.4, 8.15, 5.0, colour=LINE)
    arrow(c, 4.95, 3.3, 8.15, 2.3, colour=LINE)
    words(c, 6.0, 5.6, r"$+\ 2\,\mathrm{CO_2}$")
    words(c, 6.0, 5.1, r"$+\ 11\,\mathrm{H_2O}$")
    words(c, 6.7, 0.5, "Oxygen and hydrogen are not drawn.", colour="mutedtext")


@figure("e4-09-check-who-pays", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four minerals and their formulas: albite, anorthite, potassium feldspar and calcite. Two columns are empty: which ion balances the hydrogencarbonate, and how much of the hydrogencarbonate comes from the air.")
def pays(c):
    page(c, FULL, 1.75)
    h = 2.54 * 1.75
    grid(c, 0.2, h - 0.15, (3.0, 3.2, 3.4, 3.45),
         [("mineral", "formula", ("ion that balances",), ("share from the air",)), ("albite", r"$\mathrm{NaAlSi_3O_8}$", None, None), ("anorthite", r"$\mathrm{CaAl_2Si_2O_8}$", None, None),
          ("K-feldspar", r"$\mathrm{KAlSi_3O_8}$", None, None), ("calcite", r"$\mathrm{CaCO_3}$", None, None)], height=0.78)
