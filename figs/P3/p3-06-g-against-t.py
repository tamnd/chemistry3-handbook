"""P3, Chapter 6, fig:gib-g-against-t. The Gibbs energy of ice, water and steam against the temperature."""

from _p3_06 import BOIL, G_ICE, G_LIQUID, G_STEAM, GREY, HEAT, STOCK, WORK, ZERO, page, ph, say

from chb.figlib import FULL, figure

H = 3.2
COLD_BLUE = "#0E7490"
assert G_ICE(ZERO) == G_LIQUID(ZERO) == 0 and abs(G_STEAM(BOIL) - G_LIQUID(BOIL)) < 1e-9
assert min(G_ICE(260), G_LIQUID(260), G_STEAM(260)) == G_ICE(260) and min(G_ICE(390), G_LIQUID(390), G_STEAM(390)) == G_STEAM(390)
assert min(G_ICE(320), G_LIQUID(320), G_STEAM(320)) == G_LIQUID(320)


@figure("p3-06-g-against-t", size=(FULL, H), kind="graph",
        alt="The Gibbs energy of ice, water and steam from 240 to 400 kelvin, zero for water at 0 degrees Celsius. All three lines fall. The steam line is the steepest: it starts at 18 kilojoules and "
            "crosses the water line at 373 kelvin. The lowest line is thick. A small picture enlarges 263 to 283 kelvin: the lines of ice and water cross at 273 kelvin.")
def three_lines(c):
    page(c, FULL, H)
    f = ph.Frame(c, (240, 400), (-15, 18), box=(1.1, 0.5, 7.4, 7.5))
    f.axes("T", "G", "K", "kJ", xticks=(280, 320, 360, 400), yticks=(-10, 0, 10), over=0.25, grid=False, xat=-15)
    parts = ((G_ICE, COLD_BLUE, 240, ZERO), (G_LIQUID, WORK, ZERO, BOIL), (G_STEAM, HEAT, BOIL, 400))
    for g, col, a, b in parts:
        f.curve(g, 240, 400, color=col, width=0.7)
        f.curve(g, a, b, color=col, width=2.2)
    say(c, *f(306, 8.6), "steam", HEAT, "right", gap=2)
    say(c, *f(318, G_LIQUID(318)), "water", WORK, "below left", gap=5)
    say(c, *f(389, -5.0), "ice", COLD_BLUE, "above", gap=4)
    for t, words in ((ZERO, "0 °C"), (BOIL, "100 °C")):
        c.segment(f(t, -15), f(t, G_LIQUID(t)), color=GREY, width=0.6, dash="dashed")
        say(c, *f(t, -13.7), words, "mutedtext", "right" if t < 300 else "left", gap=3, size="footnotesize")
    p, q = f(263, 1.3), f(283, -1.3)
    c.path([p, (q[0], p[1]), q, (p[0], q[1]), p], color=STOCK, width=0.8)
    g = ph.Frame(c, (263, 283), (-700, 700), box=(9.4, 1.75, 12.0, 6.0))
    c.rounded_rect(8.35, 0.75, 13.4, 7.35, 0.1, color=STOCK, width=0.8)
    c.segment((q[0], p[1]), (8.35, 6.4), color=STOCK, width=0.5)
    g.axes("T", "G", "K", "J", xticks=(263, 273, 283), yticks=(-500, 0, 500), over=0.2, grid=False)
    for fn, col, a, b in ((G_ICE, COLD_BLUE, 263, ZERO), (G_LIQUID, WORK, ZERO, 283)):
        g.curve(lambda t, fn=fn: 1000 * fn(t), 263, 283, color=col, width=0.8)
        g.curve(lambda t, fn=fn: 1000 * fn(t), a, b, color=col, width=2.2)
    say(c, *g(266.5, 430), "water", WORK, "right", gap=6)
    say(c, *g(268.4, 190), "ice", COLD_BLUE, "below left", gap=4)
