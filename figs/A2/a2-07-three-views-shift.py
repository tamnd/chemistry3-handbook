"""A2, Chapter 7, fig:shi-three-views. The signal that moves, the thinner cloud, and the smaller shielding."""

from _a2_07 import ALIEN, FULL, GREY, PROTON, STRUT, Sheet, figure, page, proton_in_cloud


@figure("a2-07-three-views-shift", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a sheet with a pale signal at 0.9 ppm and a strong signal at 3.0 ppm, and an arrow to the left "
            "between them. What the particles do: a proton in a thick cloud above, a proton in a thin cloud below. What the symbols "
            "say: the field at the nucleus is the field of the magnet times one minus sigma; a smaller sigma gives a larger shift.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("What you see", "What the particles do", "What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 6.62), STRUT + words)
    s = Sheet(c, (0.4, 4.05, 1.45, 5.3), 4.2, -0.2, "proton", range(5), "shift in ppm", mark=False)
    s.bar(0.9, 0.62, colour=GREY, width=1.4, dash="dashed")
    s.bar(3.0, 0.62, colour=PROTON, width=2.2)
    c.arrow((s.x(1.0), s.y(0.75)), (s.x(2.9), s.y(0.75)), color=PROTON, width=1.4)
    c.text((s.x(1.95), s.y(0.9)), STRUT + "to the left", color=PROTON)
    proton_in_cloud(c, 5.6, 4.55, 0.8, 1.0)
    proton_in_cloud(c, 5.6, 1.6, 0.8, 0.28)
    c.arrow((5.6, 3.5), (5.6, 2.65), color="ink", width=1.4)
    c.text((6.55, 4.77), STRUT + "thick cloud", pos="right", gap=0)
    c.text((6.55, 4.3), STRUT + "CH$_{3}$ on a chain", color="mutedtext", pos="right", gap=0)
    c.text((6.55, 1.82), STRUT + "thin cloud", pos="right", gap=0)
    c.text((6.55, 1.35), STRUT + "CH$_{3}$ on chlorine", color="mutedtext", pos="right", gap=0)
    c.text((11.25, 5.3), STRUT + r"$B = B_{0}\,(1 - \sigma)$", size="large")
    c.segment((9.5, 4.65), (13.0, 4.65), color=GREY, width=0.5)
    c.text((11.25, 3.95), STRUT + r"$\delta \approx \sigma_{\mathrm{ref}} - \sigma$", size="large")
    c.text((11.25, 2.7), STRUT + r"$\sigma$ gets smaller", color=ALIEN)
    c.text((11.25, 2.1), STRUT + "$B$ gets larger", color=ALIEN)
    c.text((11.25, 1.5), STRUT + r"$\delta$ gets larger", color=ALIEN)
