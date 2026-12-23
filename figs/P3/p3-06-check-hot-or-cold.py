"""P3, Chapter 6, fig:gib-check-hot-or-cold. Four changes with their heats and entropies."""

from _p3_06 import BACK, ENTROPY, FREE, GREY, HEAT, STOCK, ce, gibbs, page, say, signed, tint

from chb.figlib import WIDE, figure

H = 2.35
ROWS = ((ce("2 NO2(g) -> N2O4(g)"), -57.2, -175.8), (ce("H2O(l) -> H2O(g)"), 44.0, 118.9), (ce("H2O(s) -> H2O(l)"), 6.01, 22.0), (ce("C(s) + O2(g) -> CO2(g)"), -393.5, 2.9))
assert [round(gibbs(h, s), 1) for _, h, s in ROWS] in ([-4.8, 8.5, -0.5, -394.4], [-4.8, 8.6, -0.5, -394.4])


@figure("p3-06-check-hot-or-cold", size=(WIDE, H), kind="drawing",
        alt="A table of four changes at 25 degrees Celsius with delta H in kilojoules and delta S in joules per kelvin. Two NO2 to N2O4: minus 57.2 and minus 175.8. Water to vapour of 1 bar: plus 44.0 and "
            "plus 118.9. Ice to water: plus 6.01 and plus 22.0. Carbon and oxygen to carbon dioxide: minus 393.5 and plus 2.9. The last column has question marks.")
def four_changes(c):
    page(c, WIDE, H)
    right = 10.75
    for x, t, col in ((7.0, r"$\Delta H^\circ$, kJ", HEAT), (9.15, r"$\Delta S^\circ$, J/K", ENTROPY), (10.35, "runs?", FREE)):
        say(c, x, 5.35, t, col, "left" if x < 10 else "center", gap=0)
    c.segment((0, 4.95), (right, 4.95), color=STOCK, width=0.9)
    for k, (t, h, s) in enumerate(ROWS):
        y = 4.3 - 1.1 * k
        if k % 2 == 0:
            c.polygon([(0, y - 0.5), (right, y - 0.5), (right, y + 0.5), (0, y + 0.5)], fill=tint(GREY, 0.92), color=None, layer=BACK)
        say(c, 0.15, y, t, pos="right", gap=0)
        say(c, 7.0, y, f"${signed(h, 2 if h == 6.01 else 1)}$", HEAT, "left", gap=0)
        say(c, 9.15, y, f"${signed(s)}$", ENTROPY, "left", gap=0)
        c.rounded_rect(9.95, y - 0.33, 10.7, y + 0.33, 0.06, color=FREE, fill="white", width=0.8)
        say(c, 10.33, y, "?", FREE)
