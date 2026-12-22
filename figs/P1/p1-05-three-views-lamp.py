"""P1, Chapter 5, fig:lin-three-views-lamp. A tube with hydrogen in three views: the glow, one atom that goes from level 3
to level 2, and the symbols."""

from _p1_05 import HC, colour, level, line_h, wave

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

RED = colour(656)
GAP = level(3) - level(2)
assert f"{GAP:.3f}" == "1.889" and round(HC / GAP) == round(line_h(2, 3)) == 656


@figure("p1-05-three-views-lamp", size=(FULL, 2.4), kind="three-views",
        alt="Three pictures. A narrow glass tube with a metal cap at each end glows pink. An energy drawing of one atom: the "
            "electron goes down from level 3 to level 2, and a red packet leaves. The symbols: H star becomes H and a "
            "photon; minus 1.511 minus minus 3.400 is 1.889 electronvolts, which is 656 nanometres.")
def three_views_lamp(c):
    for x, words in ((1.9, "what you see"), (6.6, "what one atom does"), (11.4, "what the symbols say")):
        c.text((x, 5.2), words)
    pink = "#F472B6"
    for w, k in ((0.75, 0.85), (0.5, 0.65)):
        c.rounded_rect(1.9 - w, 1.0, 1.9 + w, 4.0, 0.3, fill=tint(pink, k), width=0, color=None)
    c.rounded_rect(1.7, 0.9, 2.1, 4.1, 0.15, fill=tint(pink, 0.15), width=0.8)
    for y in (0.35, 4.0):
        c.rounded_rect(1.45, y, 2.35, y + 0.65, 0.1, fill="light", width=0.8)
    c.text((1.9, -0.25), "hydrogen, with a current")
    for y, n in ((1.2, 2), (3.8, 3)):
        c.segment((5.3, y), (7.3, y), color="ink", width=1.4)
        c.label((5.3, y), f"n = {n}", pos="left", gap=4)
    c.arrow((6.3, 3.65), (6.3, 1.35), color="ink", width=1.2)
    c.circle((6.3, 3.8), 0.13, color="#1D4ED8", width=1.0, fill="#FFFFFF")
    c.circle((6.3, 1.2), 0.13, color=None, fill="#1D4ED8")
    wave(c, 6.8, 8.4, 2.5, 0.13, 0.4, color=RED, width=1.3)
    c.arrow((8.38, 2.5), (8.75, 2.5), color=RED, width=1.3)
    c.text((6.6, -0.25), "the height is energy, not place")
    c.label((11.4, 3.8), r"\mathrm{H^{*} \rightarrow H + photon}", pos="center")
    c.label((11.4, 2.75), r"-1.511-(-3.400)", pos="center")
    c.label((11.4, 2.05), r"=1.889\ \mathrm{eV}", pos="center")
    c.label((11.4, 1.0), r"\lambda = 656\ \mathrm{nm}", pos="center")
