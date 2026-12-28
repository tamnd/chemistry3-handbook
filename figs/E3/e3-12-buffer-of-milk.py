"""E3, Chapter 12, fig:mbc-buffer. The pH of water and of milk against the lactic acid that was made."""

from _e3_12 import (
    ACID,
    FULL,
    GREY,
    PKA_LACTIC,
    WATER,
    arrow,
    dot,
    figure,
    graph,
    np,
    page,
    unsplit,
    words,
)


@figure("e3-12-buffer-of-milk", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two curves against the lactic acid from 0 to 14 grams in a litre. In pure water the pH falls at once from 7 to about 3 "
            "and then slowly to 2.4 at 10 grams. In milk it falls slowly from 6.6 and is 4.5 at 10 grams. An arrow between the two "
            "at 10 grams shows what milk holds up.")
def buffer_of_milk(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 14), (2, 7), (1.2, 1.35, 9.9, 7.0), [0, 2, 4, 6, 8, 10, 12, 14], [2, 3, 4, 5, 6, 7], "lactic acid in g/L", "pH")
    MOL, K = 90.08, 10 ** -PKA_LACTIC
    g = np.concatenate([np.linspace(0, 0.3, 120), np.linspace(0.3, 14, 120)])
    h = 1e-7 + (-K + np.sqrt(K * K + 4 * K * g / MOL)) / 2
    f.trace(g, -np.log10(h), WATER, 2.2)
    ph = np.linspace(6.6, 4.2, 200)
    m = 0.043 * (6.6 - ph) / (1 - unsplit(ph)) * MOL
    f.trace(m[m <= 14], ph[m <= 14], ACID, 2.2)
    ten = float(np.interp(10, m, ph[: len(m)]))
    wat = float(np.interp(10, g, -np.log10(h)))
    assert abs(ten - 4.5) < 0.05 and abs(wat - 2.4) < 0.05
    c.path([f.P((10, wat + 0.12)), f.P((10, ten - 0.12))], color=GREY, width=1.6, arrow="<->")
    dot(c, f.P((10, ten)), "open", ACID, 0.11)
    dot(c, f.P((10, wat)), "open", WATER, 0.11)
    words(c, 10.15, f.P((0, ten))[1] - 0.45, "milk (model)", "right", ACID)
    words(c, 10.15, f.P((0, wat))[1] - 0.12, "pure water", "right", WATER)
    words(c, 10.15, 3.15, "caught by phosphate,", "right", "mutedtext")
    words(c, 10.15, 2.7, "citrate and casein", "right", "mutedtext")
    words(c, 10.15, 6.45, "at 10 g/L:", "right")
    words(c, 10.15, 5.95, "milk pH 4.5", "right", ACID)
    words(c, 10.15, 5.45, "water pH 2.4", "right", WATER)
