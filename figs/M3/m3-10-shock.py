"""M3, Chapter 10, Section 4: a skin that wants to shrink, the jump that four solids stand, and three dishes."""

from _m3_10 import *

# strength in MPa, Poisson's number, modulus in GPa, millionths for a kelvin
FOUR = (("soda-lime glass", 45, 0.22, 72, 9.0), ("borosilicate glass", 45, 0.20, 63, 3.3), ("fused silica", 45, 0.16, 73, 0.52), ("alumina", 267, 0.231, 416, 4.6))
assert [round(jump(*s)) for _, *s in FOUR] == [54, 173, 996, 107]


@figure("m3-10-skin-that-wants-to-shrink", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, a thick wall that is hot inside and has a thin cold skin, with cold water at its face. Two arrows along the skin pull it apart. Right, the skin enlarged with a small scratch: the pull opens the scratch to a wedge, and a dashed line shows where the crack would run into the wall.")
def skin(c):
    page(c, FULL, 2.35)
    rect(c, 0.3, 0.8, 1.7, 5.1, colour=COLD, fill=tint(COLD, 0.85), width=0.6)
    words(c, 1.0, 3.0, ["cold", "water"], colour=COLD)
    rect(c, 1.7, 0.8, 2.2, 5.1, colour=COLD, fill=tint(COLD, 0.6))
    rect(c, 2.2, 0.8, 6.0, 5.1, colour=WARM, fill=tint("#F4A259", 0.4))
    words(c, 4.2, 3.0, ["still hot:", "does not shrink"])
    arrow(c, 1.95, 3.2, 1.95, 4.9)
    arrow(c, 1.95, 2.7, 1.95, 1.0)
    words(c, 1.95, 5.5, "the skin wants to shrink", pos="center")
    words(c, 3.1, 0.4, "it is held long, so it is pulled", colour="mutedtext")
    # the scratch
    x, y = 7.6, 2.95
    c.polygon([(x, 0.8), (x + 1.7, 0.8), (x + 1.7, 5.1), (x, 5.1), (x, y + 0.32), (x + 1.15, y), (x, y - 0.32)], fill=tint(COLD, 0.6), color=COLD, width=1.0)
    rect(c, x + 1.7, 0.8, x + 5.4, 5.1, colour=WARM, fill=tint("#F4A259", 0.4))
    c.path([(x + 1.15, y), (x + 2.2, y + 0.07), (x + 3.3, y - 0.06), (x + 4.6, y + 0.04)], color=CRACK, width=1.5, dash="dashed")
    arrow(c, x + 0.6, 3.65, x + 0.6, 4.85)
    arrow(c, x + 0.6, 2.25, x + 0.6, 1.05)
    words(c, x + 3.55, 3.4, "the way of a crack", colour=CRACK)
    words(c, x + 0.05, 5.5, "a scratch opens", pos="right", gap=0)
    c.path([(2.2, 3.3), (7.5, 5.0)], color=GREY, width=0.7, dash="dashed")
    c.path([(2.2, 2.6), (7.5, 0.9)], color=GREY, width=0.7, dash="dashed")
    says(c, 13.35, 0.4, "drawn much too large")


@figure("m3-10-jump-that-a-glass-lives-through", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Bars for the sudden cooling that four solids stand by the formula: soda-lime glass 54 kelvins, alumina 107, borosilicate glass 173, fused silica about 1000.")
def lives(c):
    page(c, FULL, 1.95)
    x0, x1 = 3.3, 11.1
    for k, n in enumerate((0, 3, 1, 2)):
        name, *s = FOUR[n]
        v, y = jump(*s), 4.45 - 0.72 * k
        words(c, x0 - 0.15, y, name, pos="left", gap=0)
        rect(c, x0, y - 0.22, x0 + (x1 - x0) * v / 1000, y + 0.22, colour=CERAMIC, fill=tint(CERAMIC, 0.6))
        words(c, x0 + (x1 - x0) * v / 1000 + 0.13, y, f"{v:.0f} K" if v < 900 else "about 1000 K", pos="right", gap=0)
    c.segment((x0, 1.6), (x1 + 0.1, 1.6), width=1.0)
    for v in (0, 200, 400, 600, 800, 1000):
        x = x0 + (x1 - x0) * v / 1000
        c.segment((x, 1.52), (x, 1.6), width=0.8)
        words(c, x, 1.27, str(v))
    words(c, (x0 + x1) / 2, 0.8, "sudden cooling in kelvins", colour="mutedtext")
    says(c, 13.35, 0.25, "model, a first estimate")


@figure("m3-10-why-fused-silica-wins", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Three groups of bars for soda-lime glass, borosilicate glass, fused silica and alumina, each number divided by that of soda-lime glass. Strength: 1, 1, 1 and 5.9. Modulus: 1, 0.88, 1.01 and 5.8. Expansion: 1, 0.37, 0.06 and 0.51.")
def why(c):
    page(c, FULL, 2.35)
    names = ("soda-lime", "borosilicate", "fused silica", "alumina")
    base = FOUR[0]
    for g, (title, i) in enumerate((("strength", 1), ("modulus", 3), ("expansion", 4))):
        x0, wide = 2.6 + 3.65 * g, 2.35
        words(c, x0, 5.45, title, pos="right", gap=0)
        for k, row in enumerate(FOUR):
            v, y = row[i] / base[i], 4.8 - 0.72 * k
            if g == 0:
                words(c, x0 - 0.15, y, names[k], pos="left", gap=0)
            colour = RIGHT if i == 4 else CERAMIC
            rect(c, x0, y - 0.22, x0 + wide * v / 6, y + 0.22, colour=colour, fill=tint(colour, 0.55))
            words(c, x0 + wide * max(v, 1) / 6 + 0.13, y, f"{v:.1f}" if v > 1.5 else f"{v:.2f}".rstrip("0").rstrip("."), pos="right", gap=0)
        c.segment((x0, 2.3), (x0, 5.15), width=1.0)
        c.segment((x0 + wide / 6, 2.3), (x0 + wide / 6, 5.15), color=GREY, width=0.9, dash="dashed", layer=BACK)
    words(c, 2.6, 1.8, "good when large", pos="right", gap=0, colour="mutedtext")
    words(c, 6.25, 1.8, "bad when large", pos="right", gap=0, colour="mutedtext")
    words(c, 9.9, 1.8, "bad when large", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.35, "computed, soda-lime glass is 1")


@figure("m3-10-check-oven-or-freezer", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A scale of jumps from 0 to 260 kelvins. Three lines stand for changes: 90-degree tea into a glass of 20 degrees, 70 kelvins; a dish of 180 degrees onto a wet table of 10 degrees, 170 kelvins; a dish of minus 18 degrees into an oven of 200 degrees, 218 kelvins. Bars show what the dishes stand: soda-lime glass 54, borosilicate glass 173, steel with no end.")
def dish(c):
    page(c, FULL, 2.3)
    x0, x1 = 3.3, 12.6

    def at(v):
        return x0 + (x1 - x0) * v / 260

    for k, (name, v) in enumerate((("soda-lime glass", 54), ("borosilicate glass", 173), ("steel", None))):
        y = 2.95 - 0.6 * k
        colour = CERAMIC if v else METAL
        words(c, x0 - 0.15, y, name, pos="left", gap=0)
        rect(c, x0, y - 0.2, at(v or 257), y + 0.2, colour=colour, fill=tint(colour, 0.65), layer=BACK)
        words(c, x0 + 0.12, y, str(v) if v else "yields", pos="right", gap=0)
    for v, y, t in ((70, 4.2, "tea of 90 °C into a cold glass"), (170, 4.75, "from the oven to a wet table"), (218, 5.3, "from the freezer into the oven")):
        c.segment((at(v), 1.4), (at(v), y + 0.2), color=WRONG, width=1.5, dash="dashed")
        words(c, at(v) - 0.12, y, f"{t}, {v} K", pos="left", gap=0, colour=WRONG)
    c.segment((x0, 1.4), (x1 + 0.1, 1.4), width=1.0)
    for v in (0, 50, 100, 150, 200, 250):
        c.segment((at(v), 1.32), (at(v), 1.4), width=0.8)
        words(c, at(v), 1.07, str(v))
    words(c, (x0 + x1) / 2, 0.6, "jump in kelvins", colour="mutedtext")
    says(c, 13.35, 0.25, "model")
