"""A2, Chapter 12, fig:hnd-hsqc. The part of the measured HSQC of (R)-carvone with its two CH2 groups and the CH of the centre."""

from _a2_12 import FULL, MAPS, figure, np, page, rows, tint, words

INK = MAPS["HSQC"][0]
LEVELS = (0.10, 0.22, 0.45)


def table():
    found = rows("map-001202.csv")
    carbon = sorted({float(r["carbon_ppm"]) for r in found})
    proton = sorted({float(r["proton_ppm"]) for r in found})
    at = np.zeros((len(carbon), len(proton)))
    for r in found:
        at[carbon.index(float(r["carbon_ppm"])), proton.index(float(r["proton_ppm"]))] = float(r["height"])
    return np.array(carbon), np.array(proton), at


@figure("a2-12-carvone-hsqc", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="A map with the proton shift across from 2.85 to 2.10 ppm and the carbon shift down from 26 to 48 ppm. Five spots: two at 31.2 ppm, over 2.44 and 2.29 ppm, two at 43.0 "
            "ppm, over 2.58 and 2.35 ppm, and one at 42.2 ppm over 2.68 ppm. Lines join the two spots of each pair.")
def hsqc(c):
    page(c, FULL, 3.2)
    x0, x1, y0, y1 = 1.4, 11.6, 1.45, 7.45
    carbon, proton, high = table()
    x = lambda v: x0 + (2.85 - v) / 0.75 * (x1 - x0)
    y = lambda v: y1 - (v - 26.0) / 22.0 * (y1 - y0)
    dc, dp = np.diff(carbon).mean() / 2, np.diff(proton).mean() / 2
    for k, level in enumerate(LEVELS):
        for i, a in enumerate(carbon):
            on = high[i] >= level
            j = 0
            while j < len(proton):
                if not on[j]:
                    j += 1
                    continue
                e = j
                while e + 1 < len(proton) and on[e + 1]:
                    e += 1
                p, q = max(x(proton[e] + dp), x0), min(x(proton[j] - dp), x1)
                c.path([(p, y(a - dc)), (q, y(a - dc)), (q, y(a + dc)), (p, y(a + dc))], closed=True, fill=tint(INK, (0.65, 0.35, 0.0)[k]), color=None)
                j = e + 1
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.7)
    for t in (2.8, 2.6, 2.4, 2.2):
        c.tick((x(t), y0), (0, 1), length=5)
        c.label((x(t), y0), f"{t:.1f}", pos="below", gap=3.4, tick=True)
    for t in (30, 35, 40, 45):
        c.tick((x1, y(t)), (1, 0), length=5)
        c.label((x1, y(t)), str(t), pos="right", gap=3.4, tick=True)
    spots = [(float(r["carbon_ppm"]), float(r["proton_ppm"])) for r in rows("hsqc-spots.csv") if 28.5 < float(r["carbon_ppm"]) < 45.5]
    assert len(spots) == 5
    for near, up, name in ((31.18, 1, "a CH$_2$ group"), (42.99, -1, "a CH$_2$ group")):
        two = sorted(p for a, p in spots if abs(a - near) < 0.1)
        assert len(two) == 2
        h = y(near) + up * 0.75
        c.path([(x(two[1]), h - up * 0.25), (x(two[1]), h), (x(two[0]), h), (x(two[0]), h - up * 0.25)], color="ink", width=1.0)
        words(c, x(sum(two) / 2), h + up * 0.28, name)
    words(c, x(2.68), y(42.25) + 0.95, "CH, the centre")
    words(c, (x0 + x1) / 2, 0.4, "shift of the proton in ppm")
    words(c, 13.4, 7.8, "carbon in ppm", pos="left")
