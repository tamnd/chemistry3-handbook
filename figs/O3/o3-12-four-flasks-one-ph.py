"""O3, Chapter 12: four flasks one ph."""

from _o3_12_draw import FULL, page, ACID, BASE, flask, FREE, model, np, tint, words, figure


@figure("o3-12-four-flasks-one-ph", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four flasks in a row, each with pH 5.0 and three blue free protons. The flasks hold two, four, six and eight "
            "orange acid molecules HA and as many purple partners A minus.")
def four_flasks_one_ph(c):
    page(c, FULL, 2.75)
    g = np.random.default_rng(3)
    for k in range(4):
        x = 1.85 + 3.3 * k
        flask(c, x, 1.25, 2.9, 4.4, 0.75, neck=0.34)
        n = 2 * (k + 1)
        spots = []
        rowsy = [(1.55, 6), (2.02, 5), (2.49, 4), (2.96, 3), (3.4, 2)]
        for y, m in rowsy:
            half = 1.45 - (1.45 - 0.49) * (y - 1.25) / 3.17 - 0.24
            spots += [(x + half * (2 * i / (m - 1) - 1), y) for i in range(m)]
        order = g.permutation(len(spots))
        for i, s in enumerate(order[:2 * n + 3] if 2 * n + 3 <= len(spots) else order):
            kind = "p" if i < 3 else "HA" if i < 3 + n else "A"
            if kind == "p":
                c.circle(spots[s], 0.13, fill=FREE, color=FREE, width=0.6, layer=4)
            else:
                ink = ACID if kind == "HA" else BASE
                c.circle(spots[s], 0.17, fill=tint(ink, 0.35 if kind == "HA" else 0.75), color=ink, width=1.0, layer=4)
        words(c, x, 6.0, "pH 5.0")
        words(c, x, 0.88, f"{k + 1} × buffer")
    for x, ink, k, r, t in ((2.7, FREE, 0, 0.13, "free proton"), (6.2, ACID, 0.35, 0.17, "acid HA"), (9.2, BASE, 0.75, 0.17, "base A$^-$")):
        c.circle((x, 0.33), r, fill=tint(ink, k), color=ink, width=1.0)
        words(c, x + 0.3, 0.33, t, ink, pos="right")
    model(c, 13.4, 0.33)
