"""E3, Chapter 1, Section 4: sorption curves, their three constants, two measured curves and the food stability map."""

from _e3_01 import *

W = 2.54 * FULL
FAT_INK = "#A16207"


def held(a, first, big_c, k):
    """The equation of Guggenheim, Anderson and de Boer, in g per 100 g of dry matter."""
    return first * big_c * k * a / ((1 - k * a) * (1 - k * a + big_c * k * a))


@figure("e3-01-damp-biscuit", size=(FULL, 2.9), kind="graph",
        alt="A sorption curve: water in g per 100 g of dry matter against water activity. It goes through 4.2 at 0.1, 6.0 at 0.2, 8.7 at 0.4, 11.8 at 0.6, 16.8 at 0.8 and 20.9 at 0.9. An arrow leads from a dry kitchen at 0.4 to a damp kitchen at 0.7. A dashed line at 0.65 has the words breakfast flakes lose their crunch.")
def damp(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.3, W - 0.4, 6.4), (0, 1.0), (0, 25))
    p.axes((0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 5, 10, 15, 20, 25), "water activity", "water in g per 100 g of dry matter", fx="{:.1f}")
    p.curve(gab, 0.0, 0.94, color=COMPUTED, width=1.8)
    a = np.array((0.1, 0.2, 0.4, 0.6, 0.8, 0.9))
    p.dots(a, gab(a), 1.8, COMPUTED)
    p.upright(0.65, 0, 22, color=SUGAR, width=1.1)
    p.text(0.64, 23.4, "breakfast flakes lose their crunch near here", color=SUGAR, pos="center", size=FINE)
    for u, name, side in ((0.4, "dry kitchen", "left"), (0.7, "damp kitchen", "right")):
        p.upright(u, 0, gab(u), color=WATER, width=1.0, dash="solid")
        p.text(u + (0.01 if side == "right" else -0.01), 1.3, name, pos=side, size=FINE, color=WATER)
    p.level(gab(0.4), 0.4, 0.93, color=GREY, width=0.7)
    p.level(gab(0.7), 0.7, 0.93, color=GREY, width=0.7)
    c.arrow(p.at(0.92, gab(0.4)), p.at(0.92, gab(0.7)), color=WATER, width=1.6)
    p.text(0.93, (gab(0.4) + gab(0.7)) / 2, "5.2 g", pos="right", size=FINE, color=WATER)
    words(c, 1.5, p.at(0, 21)[1], "model", pos="right", color=COMPUTED, size=FINE)


@figure("e3-01-three-pieces", size=(FULL, 3.2), kind="graph",
        alt="The same sorption curve in three stripes. Up to an activity of 0.25 single drops sit on a wall. From 0.25 to 0.7 drops lie in layers on the wall. Above 0.7 water fills a pore. The curve is steep, then flat, then steep again.")
def pieces(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.3, 1.3, W - 0.4, 5.0), (0, 1.0), (0, 25))
    p.axes((0, 0.2, 0.4, 0.6, 0.8, 1.0), (0, 5, 10, 15, 20, 25), "water activity", "", fx="{:.1f}")
    words(c, 0.55, 7.75, "water in g per 100 g of dry matter", pos="right", size=FINE, color=GREY)
    p.curve(gab, 0.0, 0.94, color=COMPUTED, width=1.8)
    for a, b, k in ((0, 0.25, 0.92), (0.25, 0.7, 0.85), (0.7, 1.0, 0.76)):
        p.room(a, b, color=WATER, k=k)
    y = 5.5
    for a, b, name in ((0, 0.25, "one layer"), (0.25, 0.7, "more layers"), (0.7, 1, "water in pores")):
        x0, x1 = p.at(a, 0)[0] + 0.12, p.at(b, 0)[0] - 0.12
        m = (x0 + x1) / 2
        words(c, m, 7.25, name, size=FINE)
        if name != "water in pores":
            c.polygon([(x0, y), (x1, y), (x1, y + 0.26), (x0, y + 0.26)], fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8)
            n = int((x1 - x0) / 0.33)
            for row in range(1 if name == "one layer" else 3):
                for k in range(n):
                    if (k * 7 + row * 5) % 4 or row == 1:
                        disc(c, x0 + 0.2 + 0.33 * k + 0.12 * (row % 2), y + 0.42 + 0.3 * row, 0.13)
        else:
            c.polygon([(x0, y), (x1, y), (x1, y + 1.4), (x1 - 0.5, y + 1.4), (x1 - 0.7, y + 0.3), (x0 + 0.7, y + 0.3), (x0 + 0.5, y + 1.4), (x0, y + 1.4)], fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8)
            c.polygon([(x0 + 0.71, y + 0.31), (x1 - 0.71, y + 0.31), (x1 - 0.53, y + 1.2), (x0 + 0.53, y + 1.2)], fill=tint(WATER, 0.5), color=WATER, width=0.8)
    p.text(0.93, 14, "model", color=COMPUTED, pos="center", size=FINE)


@figure("e3-01-two-curves", size=(FULL, 2.9), kind="graph",
        alt="Two sorption curves at 25 °C from published constants. Maltodextrin takes up 7.7 g and dried mango 17.6 g of water per 100 g of dry matter at an activity of 0.5. Above 0.75 the mango curve climbs steeply over 40.")
def curves(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.3, W - 3.1, 6.4), (0, 0.9), (0, 60))
    p.axes((0, 0.2, 0.4, 0.6, 0.8), (0, 10, 20, 30, 40, 50, 60), "water activity", "water in g per 100 g of dry matter", fx="{:.1f}")
    malto, mango = (4.3, 9.192, 0.995), (16.1, 1.686, 0.920)
    p.curve(lambda a: held(a, *malto), color=COMPUTED, width=1.8)
    p.curve(lambda a: held(a, *mango), 0, 0.82, color=SUGAR, width=1.8)
    for v, col in ((held(0.5, *malto), COMPUTED), (held(0.5, *mango), SUGAR)):
        p.dots((0.5,), (v,), 2.0, col)
        p.text(0.485, v + 2.4, f"{v:.1f}", color=col, pos="left", size=FINE)
    p.upright(0.5, 0, held(0.5, *mango), width=0.8)
    p.text(0.79, 54, "dried mango,", color=SUGAR, pos="left", size=FINE)
    p.text(0.79, 49.5, "soluble part", color=SUGAR, pos="left", size=FINE)
    p.text(0.91, held(0.9, *malto) + 1, "maltodextrin", color=COMPUTED, pos="right", size=FINE)


@figure("e3-01-three-constants", size=(FULL, 2.4), kind="graph",
        alt="Three small graphs of the sorption curve, each with a grey curve for the constants 7, 15 and 0.75. In the first the water of the first layer goes to 10, and the whole curve is higher. In the second C goes to 2, and the curve loses its early bend. In the third K goes to 0.95, and the curve climbs steeply at the end.")
def three(c):
    page(c, FULL, 2.4)
    w = 3.55
    for k, (name, const) in enumerate(((r"$w_0$ from 7 to 10", (10, 15, 0.75)), (r"$C_\mathrm{G}$ from 15 to 2", (7, 2, 0.75)), (r"$K_\mathrm{G}$ from 0.75 to 0.95", (7, 15, 0.95)))):
        x = 0.8 + k * (w + 0.9)
        p = Plot(c, (x, 1.2, x + w, 5.2), (0, 1.0), (0, 40))
        p.axes((0, 0.5, 1.0), (0, 20, 40), "water activity" if k == 1 else "", "", fx="{:g}")
        p.curve(gab, 0, 1, color=GREY, width=1.2, dash="dashed")
        a = np.linspace(0, 1, 400)
        v = held(a, *const)
        p.points(a[v <= 40], v[v <= 40], COMPUTED, 1.9)
        words(c, x + w / 2, 5.65, name)


@figure("e3-01-stability-map", size=(FULL, 2.9), kind="graph",
        alt="A map with the water activity from 0 to 1 and the relative rate upward, without numbers. The rate at which fat goes rancid is high at 0, lowest between 0.2 and 0.4 and rises again. Browning begins above 0.2 and has a hump near 0.65. Moulds begin at 0.8 and bacteria at 0.9. The words drawn as an idea stand in the corner.")
def stability(c):
    page(c, FULL, 2.9)
    p = Plot(c, (0.7, 1.3, W - 1.8, 6.2), (0, 1.0), (0, 1.0))
    p.axes((0, 0.2, 0.4, 0.6, 0.8, 1.0), (), "water activity", "how fast (each curve has its own scale)", fx="{:.1f}")
    a = np.linspace(0, 1, 400)
    fat = 0.18 + 2.6 * np.clip(0.3 - a, 0, 1) ** 1.6 + 0.42 / (1 + np.exp(-(a - 0.58) / 0.07)) - 0.25 / (1 + np.exp(-(a - 0.9) / 0.03))
    p.points(a, fat, FAT_INK, 1.9)
    brown = 0.80 * np.exp(-((a - 0.67) / 0.17) ** 2) * (a > 0)
    p.points(a, brown, SUGAR, 1.9, "dashed")
    for start, col, name, u in ((0.80, "#4D7C0F", "moulds", 0.855), (0.90, PROTEIN, "bacteria", 0.955)):
        v = np.clip((a - start) / (1 - start), 0, 1) ** 1.3 * 0.95
        p.points(a[a >= start], v[a >= start], col, 1.9)
    p.text(0.035, 0.62, "fat goes", color=FAT_INK, size=FINE, pos="right")
    p.text(0.035, 0.53, "rancid", color=FAT_INK, size=FINE, pos="right")
    p.text(0.60, 0.88, "browning", color=SUGAR, size=FINE)
    p.text(0.945, 0.80, "moulds", color="#4D7C0F", size=FINE, pos="left")
    p.text(1.01, 0.72, "bacteria", color=PROTEIN, size=FINE, pos="right")
    p.text(0.28, 0.94, "drawn as an idea", color=GREY, size=FINE)
