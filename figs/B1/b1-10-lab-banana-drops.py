"""B1, Chapter 10, fig:swe-banana. Three slices of banana with a drop of iodine, as we expect them, and the ranges of starch and sugar in the fruit."""

import numpy as np
from _b1 import page, tint
from _b1_10 import GREY, IODINE, STAIN, heading, polar, say
from chb.figlib import FULL, figure

H = 3.45
COLOURS = "real"
FLESH, SEED = "#F6E7B4", "#C9A35A"
SLICES = (("green", "#6E9B2E"), ("yellow", "#E8C21C"), ("spotted", "#D9A514"))
STARCH = {"green": (12, 35), "spotted": (1, 15)}           # grams in 100 g of fresh fruit, from the review
SUGAR = 20


def blob(c, p, r, colour, rng, rough=0.12, squash=1.0, turn=0.0):
    t = np.linspace(0, 2 * np.pi, 41)[:-1]
    s = r * (1 + sum(rough / k * np.sin(k * t + rng.uniform(0, 6)) for k in (2, 3, 5)))
    w = np.radians(turn)
    x, y = s * np.cos(t), squash * s * np.sin(t)
    c.polygon(np.column_stack([p[0] + x * np.cos(w) - y * np.sin(w), p[1] + x * np.sin(w) + y * np.cos(w)]), color=None, fill=colour)


@figure("b1-10-lab-banana-drops", size=(FULL, H), kind="drawing",
        alt="Three round slices of banana, each with a drop of iodine. The green one is dark blue nearly everywhere. The yellow one has blue patches near the edge and brown in the middle. The spotted one has only the brown of the drop. Below are bars of grams in 100 grams of fruit. Green: starch from 12 to 35. Spotted: starch from below 1 to 15, and sugar up to 20. For the yellow one the words in between.")
def f(c):
    page(c, FULL, H)
    rng = np.random.default_rng(6)
    y, xs = 6.0, (2.3, 6.73, 11.15)
    for x, (name, peel) in zip(xs, SLICES, strict=True):
        o = np.array([x, y])
        blob(c, o, 1.62, peel, rng, 0.03)
        if name == "spotted":
            for a in rng.uniform(0, 360, 11):
                blob(c, o + 1.56 * polar(a), rng.uniform(0.06, 0.12), "#6B4A1B", rng)
        blob(c, o, 1.42, FLESH, rng, 0.03)
        if name == "green":
            blob(c, o, 1.3, IODINE, rng, 0.05)
            blob(c, o + (0.95, 0.75), 0.2, tint(STAIN, 0.35), rng)
        elif name == "yellow":
            blob(c, o, 0.95, tint(STAIN, 0.45), rng, 0.15)
            for a, r, z in ((20, 1.0, 0.34), (95, 0.95, 0.3), (160, 1.02, 0.36), (235, 0.98, 0.28), (310, 0.95, 0.33)):
                blob(c, o + r * polar(a), z, IODINE, rng, 0.2, 0.7, a + 90)
        else:
            blob(c, o, 1.0, tint(STAIN, 0.45), rng, 0.15)
        for a in (90, 210, 330):
            blob(c, o + 0.33 * polar(a), 0.13, "#0E1633" if name == "green" else SEED, rng, 0.1, 0.55, a)
        heading(c, x, 8.2, name)
    k = 3.1 / 40
    for x, (name, _) in zip(xs, SLICES, strict=True):
        x0 = x - 1.55
        if name == "yellow":
            say(c, x, 2.5, "in between", GREY)
            continue
        a, b = STARCH[name]
        c.polygon([(x0 + k * a, 2.75), (x0 + k * b, 2.75), (x0 + k * b, 3.15), (x0 + k * a, 3.15)], color=None, fill=IODINE)
        if name == "spotted":
            c.polygon([(x0, 1.95), (x0 + k * SUGAR, 1.95), (x0 + k * SUGAR, 2.35), (x0, 2.35)], color=None, fill="#C2410C")
            say(c, x0 + k * SUGAR + 0.15, 2.15, "sugar", "#C2410C", "right")
        say(c, x0 + k * b + 0.15, 2.95, "starch", IODINE, "right")
        c.path([(x0, 1.5), (x0 + 40 * k, 1.5)], color="ink", width=0.8)
        for t in (0, 10, 20, 30, 40):
            c.segment((x0 + k * t, 1.5), (x0 + k * t, 1.41), color="ink", width=0.7)
            c.text((x0 + k * t, 1.2), str(t), gap=0)
        say(c, x, 0.6, "g in 100 g of fruit", GREY)
