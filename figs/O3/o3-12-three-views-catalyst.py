"""O3, Chapter 12: three views catalyst."""

from _o3_12_draw import FULL, page, ACID, BASE, bond_letters, FREE, GREY, math, np, RICH, WATER, words, figure


@figure("o3-12-three-views-catalyst", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a glass of clear water with a spoon in it. (b) What the particles do: an acid "
            "with the letter A gives its proton to the oxygen atom of the sugar. (c) What the symbols say: the rate constant "
            "as a sum with one term for water, one for free protons, one for hydroxide and one for each acid.")
def three_views_catalyst(c):
    page(c, FULL, 2.35)
    for k, t in enumerate(("(a) what you see", "(b) what the particles do", "(c) what the symbols say")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.75, 0.06, color=GREY, width=0.7)
        words(c, x + 2.1, 0.35, t)
    c.polygon([(1.2, 1.6), (3.3, 1.6), (3.38, 3.9), (1.12, 3.9)], fill="#E3EEF8", color=None, layer=1)
    c.path([(1.05, 4.7), (1.2, 1.6), (3.3, 1.6), (3.45, 4.7)], color=GREY, width=1.3)
    c.segment((1.7, 1.9), (3.35, 5.2), color="#6B7280", width=2.2)
    c.polygon([(1.55 + 0.33 * math.cos(a) * 0.5 - 0.1 * math.sin(a), 1.85 + 0.33 * math.cos(a) * 0.86 * 0.7 + 0.16 * math.sin(a)) for a in np.linspace(0, 6.28, 30)], fill="#CBD5E1", color=GREY, width=0.8)
    words(c, 2.25, 1.15, "sugar in water, clear", "mutedtext")
    o = np.array([6.0, 2.75])
    for p, q in (((-0.85, -0.75), (0, 0)), ((0.85, -0.75), (0, 0))):
        c.segment(o + p, o + q, color="ink", width=1.4)
    bond_letters(c, tuple(o), "O", 0.24, RICH)
    words(c, 6.0, 1.55, "the sugar", "mutedtext")
    h, a = o + (0.62, 1.05), o + (1.45, 2.0)
    c.segment(h, a, color="ink", width=1.2)
    c.segment(o + (0.13, 0.24), h - (0.12, 0.2), color=FREE, width=1.2, dash="dotted")
    bond_letters(c, tuple(h), "H", 0.22, FREE)
    bond_letters(c, tuple(a), "A", 0.24, ACID)
    words(c, 7.05, 5.2, "an acid", ACID)
    c.arrow((5.75, 4.35), (5.85, 3.35), color=FREE, width=1.0)
    words(c, 5.6, 4.65, "a proton", FREE)
    words(c, 9.35, 5.2, "$k_\\mathrm{obs} =$", pos="right")
    for k, (term, say, ink) in enumerate((("$k_0$", "water", WATER), ("$+\\ k_{\\mathrm{H}^+}[\\mathrm{H}^+]$", "free protons", FREE), ("$+\\ k_{\\mathrm{OH}^-}[\\mathrm{OH}^-]$", "hydroxide", BASE), ("$+\\ k_\\mathrm{HA}[\\mathrm{HA}]$", "each acid", ACID))):
        y = 4.35 - 0.9 * k
        words(c, 9.35 + (0.4 if k == 0 else 0), y, term, ink, pos="right")
        words(c, 13.1, y, say, "mutedtext", pos="left")
