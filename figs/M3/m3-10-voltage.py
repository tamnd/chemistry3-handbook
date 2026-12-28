"""M3, Chapter 10, Section 5: warm end and cold end, what a module gives, three numbers that hang together, and a watch on a wrist."""

from _m3_10 import *


@figure("m3-10-warm-end-cold-end", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Two rods, each with a warm end at the left and a cold end at the right. In the left rod electrons run to the cold end and gather there, and the cold end has a minus sign. In the right rod electron holes, open rings with a plus sign, gather at the cold end, and it has a plus sign.")
def ends(c):
    page(c, FULL, 2.1)
    warmside = ((0.55, 0.45), (0.8, 1.35), (1.75, 0.8), (2.35, 1.5))
    coldside = ((3.3, 0.5), (3.55, 1.3), (4.0, 0.85), (4.25, 1.45), (4.45, 0.45), (4.75, 1.05), (4.95, 1.55), (5.0, 0.5), (5.25, 1.0), (5.35, 1.45))
    for x, name, draw, sign in ((0.3, "electrons", electron, "$-$"), (7.1, "electron holes", hole, "+")):
        rod(c, x + 0.1, x + 5.9, 1.9, 3.9, lambda s: 150 * (1 - s) ** 1.1 + 20)
        rect(c, x + 0.1, 1.9, x + 5.9, 3.9, colour=LINE, fill=None, width=1.2)
        for u, v in (*warmside, *coldside):
            draw(c, x + 0.1 + u, 1.9 + v)
        for u, v in ((0.8, 1.35), (1.75, 0.8)):
            c.path([(x + 0.3 + u, 1.9 + v), (x + 1.0 + u, 1.9 + v)], arrow="->", color="ink", width=1.3, layer=MARK)
        words(c, x + 3.0, 4.75, r"\textbf{" + name + "}")
        words(c, x + 0.1, 4.25, "warm", pos="right", gap=0, colour=WARM)
        words(c, x + 5.9, 4.25, "cold", pos="left", gap=0, colour=COLD)
        other = "+" if name == "electrons" else "$-$"
        for px, s in ((x + 0.5, other), (x + 5.5, sign)):
            c.circle((px, 1.35), 0.25, fill="#ffffff", color=LINE, width=1.1)
            c.text((px, 1.35), s)
        c.path([(x + 0.9, 1.35), (x + 5.1, 1.35)], arrow="<->", color=GREY, width=1.0)
        words(c, x + 3.0, 0.9, "a voltage stays", colour="mutedtext")
    says(c, 13.35, 0.3, "model")


@figure("m3-10-little-from-warm", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The best share of the heat that becomes work between 100 and 20 degrees, in percent, against zT from 0 to 10. The curve begins at 0, has 4.0 percent at a zT of 1, 7.7 percent at 3 and 12 percent at 10. A line at 21.4 percent is the limit of nature.")
def little(c):
    page(c, FULL, 2.4)
    top = 100 * 80 / 373.15
    assert round(top, 1) == 21.4 and round(100 * share(1, 100, 20), 1) == 4.0 and round(100 * share(3, 100, 20), 1) == 7.7
    at = plot(c, (1.2, 1.2, 9.4, 5.25), (0, 10), (0, 25), (0, 2, 4, 6, 8, 10), (0, 5, 10, 15, 20, 25), "$zT$", r"share of the heat in percent")
    c.segment(at(0, top), at(10, top), color=WRONG, width=1.5, dash="dashed")
    words(c, 9.65, at(0, top)[1], "limit of nature, 21.4", pos="right", gap=0, colour=WRONG)
    curve(c, at, lambda z: 100 * share(z, 100, 20), 0, 10, colour=METAL, width=2.2)
    for z, t in ((1, "4.0"), (3, "7.7")):
        x, y = at(z, 100 * share(z, 100, 20))
        mark(c, x, y)
        words(c, x + 0.1, y - 0.32, t, pos="right", gap=0)
    words(c, 9.65, at(0, 100 * share(10, 100, 20))[1], "a perfect module", pos="right", gap=0, colour=METAL)
    c.path([(3.4, 4.0), (2.2, 2.25)], arrow="->", color=GREY, width=1.0)
    words(c, 3.5, 4.1, "the best solids of today", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.3, "model")


@figure("m3-10-three-numbers-that-hang-together", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two graphs over the number of carriers, from a twentieth to five times that of the example leg. Above: the voltage for a kelvin falls from 458 to 61 microvolts, the conductivity for the current rises in proportion, and the conductivity for heat rises from 0.8 to 4.4. Below: zT rises to 0.89 at half the carriers of the example and falls again.")
def three(c):
    page(c, FULL, 3.4)
    best = root(lambda x: leg(x * 1.0001)[3] - leg(x)[3], 0.1, 2)
    assert round(leg(best)[3], 2) == 0.89 and abs(leg(best)[0] - 257) < 1
    at = plot(c, (1.2, 4.15, 9.2, 7.75), (math.log10(0.05), math.log10(5)), (0, 5), (), (0, 1, 2, 3, 4, 5))
    low = plot(c, (1.2, 1.25, 9.2, 3.3), (math.log10(0.05), math.log10(5)), (0, 1), [math.log10(v) for v in (0.05, 0.1, 0.5, 1, 5)], (0, 0.5, 1), "number of carriers, the leg of the example is 1", tick=lambda u: f"{10**u:.2g}")
    a, b = math.log10(0.05), math.log10(5)
    curve(c, at, lambda u: leg(10**u)[0] / 100, a, b, colour=CRACK, width=2.0)
    curve(c, at, lambda u: leg(10**u)[1] / 1e5, a, b, colour=PULL, width=2.0)
    curve(c, at, lambda u: leg(10**u)[2], a, b, colour=CERAMIC, width=2.0)
    curve(c, low, lambda u: leg(10**u)[3], a, b, colour=METAL, width=2.4)
    words(c, 9.5, 7.72, "for the current,", pos="right", gap=0, colour=PULL)
    words(c, 9.5, 7.32, "in 100,000 S/m", pos="right", gap=0, colour=PULL)
    words(c, 9.5, 6.7, "for heat, in W/(m K)", pos="right", gap=0, colour=CERAMIC)
    words(c, 9.5, 4.65, "voltage,", pos="right", gap=0, colour=CRACK)
    words(c, 9.5, 4.25, "in 100 µV/K", pos="right", gap=0, colour=CRACK)
    words(c, 9.5, 2.3, "$zT$", pos="right", gap=0, colour=METAL)
    x = low(math.log10(best), 0)[0]
    c.segment((x, 1.25), (x, 7.75), color=GREY, width=0.9, dash="dashed", layer=BACK)
    mark(c, *low(math.log10(best), leg(best)[3]), colour=WRONG)
    words(c, x + 0.15, low(0, 0.3)[1], "best place, 0.89", pos="right", gap=0, colour=WRONG)
    says(c, 13.35, 0.3, "model")


@figure("m3-10-check-watch-on-a-wrist", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A watch on a wrist in cross-section. The skin has 33 degrees, the plate of the watch has 10 square centimetres, and the air has 23 degrees. An arrow of heat goes from the skin through the plate into the air: 10 watts for each square metre and each kelvin.")
def wrist(c):
    page(c, FULL, 1.95)
    c.path(soft([(0.4, 0.5), (0.4, 1.9), (1.4, 2.45), (3.8, 2.6), (6.2, 2.45), (7.2, 1.9), (7.2, 0.5)]) + [(0.4, 0.5)], color=SKINLINE, width=1.3, fill=SKIN, layer=FILL)
    words(c, 3.8, 1.5, "skin, 33 °C")
    rect(c, 2.3, 2.55, 5.3, 2.8, colour=METAL, fill=tint(METAL, 0.4))
    c.rounded_rect(2.5, 2.8, 5.1, 3.35, 0.12, color=METAL, width=1.2, fill="#ffffff")
    words(c, 3.8, 3.07, "watch")
    for x in (2.75, 4.85):
        arrow(c, x, 3.45, x, 4.35, colour=WARM, width=2.4)
    words(c, 3.8, 4.55, "air, 23 °C", colour=COLD)
    c.path([(8.1, 3.55), (5.4, 2.7)], arrow="->", color=GREY, width=1.0)
    words(c, 8.2, 3.6, "plate of 10 cm²", pos="right", gap=0)
    words(c, 8.2, 2.5, ["the air takes 10 W", "from each square metre", "for each kelvin"], pos="right", gap=0, line=0.42)
    says(c, 13.35, 0.4, "invented numbers")
