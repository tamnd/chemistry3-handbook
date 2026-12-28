"""M3, Chapter 14, fig:las-error. Seven poles, divided by steel: by the kilogram, and by the pole that stays straight (map-of-solids, embodied-energy)."""

from _m3_14 import (
    BACK,
    BILL,
    FULL,
    INK,
    METAL,
    NAME,
    H,
    figure,
    log_axis,
    page,
    says,
    tint,
    words,
)

ORDER = ("Pi", "St", "tube", "CF", "Al", "Mg", "Ti")
KILO = {k: H["Al" if k == "tube" else k] / H["St"] for k in ORDER}
POLE = {k: BILL["stays" if k == "St" else k] / BILL["stays"] for k in ORDER}
assert (round(KILO["Al"], 1), round(POLE["tube"], 1), round(1 / POLE["Pi"]), round(1 / KILO["Pi"], 1)) == (7.7, 1.2, 11, 2.4)


@figure("m3-14-error-by-the-kilogram", size=(FULL, 3.2), kind="graph",
        alt="Two lists with bars from a line at 1, which is steel. By the kilogram: pine 0.42, steel 1, aluminium tube 7.7, carbon fibre 7.6, aluminium rod 7.7, magnesium 13, titanium 35. By the pole: pine 0.093, steel 1, aluminium tube 1.2, carbon fibre 1.3, aluminium rod 3.7, magnesium 5.0, titanium 21.")
def error(c):
    page(c, FULL, 3.2)
    for x0, x1, values, head in ((3.3, 7.4, KILO, "by the kilogram"), (8.5, 12.6, POLE, "by the pole")):
        at = log_axis(c, x0, x1, 1.4, 0.01, 100, "steel = 1")
        words(c, (x0 + x1) / 2, 7.65, rf"\textbf{{{head}}}")
        for k, key in enumerate(ORDER):
            y, v = 6.95 - 0.78 * k, values[key]
            a, b = sorted((at(1), at(v)))
            if b - a > 0.01:
                c.polygon([(a, y - 0.22), (b, y - 0.22), (b, y + 0.22), (a, y + 0.22)], color=INK[key], width=0.9, fill=tint(INK[key], 0.55))
            word = f"{v:.0f}" if v >= 9.5 else f"{v:.1f}" if v > 1.001 else "1" if v > 0.99 else f"{v:.2g}"
            words(c, at(v) + (0.12 if v > 0.99 else -0.12), y, word, pos="right" if v > 0.99 else "left", gap=0, colour=INK[key])
        c.segment((at(1), 1.4), (at(1), 7.3), color=METAL, width=1.3, layer=BACK)
    for k, key in enumerate(ORDER):
        words(c, 0.3, 6.95 - 0.78 * k, {"Al": "aluminium rod", "CF": "carbon fibre", "Ti": "titanium rod", "Mg": "magnesium rod"}.get(key, NAME[key]), pos="right", gap=0, colour=INK[key])
    says(c, 13.2, 0.2, "computed")
