"""T4, Chapter 9, fig:crk-error-most-stable. Three states at 850 °C and 1 bar as valleys: ethane, ethene with hydrogen, soot with hydrogen."""

from _t4_09 import FEED, FULL, GAS, GOOD, GREY, SOOT, constant, figure, math, page, says, words

H = 3.1
T = 850 + 273.15
G1 = -8.314462618e-3 * T * math.log(constant("ethene", 850, False))           # with the heat and the entropy of 25 °C, as for the soot
LEVEL = {"ethane": 0.0, "ethene": 1.4, "soot": -110.7}
assert abs(G1 - LEVEL["ethene"]) < 0.06 and abs(LEVEL["ethene"] - GAS["C2H4"][0] - T * (2 * 5.74 + 2 * GAS["H2"][1] - GAS["C2H4"][1]) / 1000 - LEVEL["soot"]) < 0.1  # 5.74: graphite


@figure("t4-09-error-most-stable", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve with three valleys at 850 degrees. Ethane at 0 and ethene with hydrogen at about 1 kilojoule per mole lie at nearly the same height. "
            "Soot with hydrogen lies about 110 lower. A hill stands before each step, and the hill before the soot is crossed slowly.")
def views(c):
    page(c, FULL, H)
    y = lambda g: 4.65 + g * 0.027                                                             # noqa: E731
    pts = [(1.0, 0.0), (2.6, 0.0), (4.3, 60.0), (6.0, 1.4), (7.6, 1.4), (9.2, 45.0), (10.9, -110.7), (12.6, -110.7)]
    way = []
    for (a, u), (b, v) in zip(pts, pts[1:], strict=False):
        way += [(a + (b - a) * k / 30, y(u + (v - u) * (1 - math.cos(math.pi * k / 30)) / 2)) for k in range(31)]
    c.path(way, color=GREY, width=1.6, dash="dashed")
    for x, g, ink, name, num in ((1.8, 0.0, FEED, "ethane", "0"), (6.8, 1.4, GOOD, ["ethene and", "hydrogen"], "+1"), (11.75, -110.7, SOOT, "soot and hydrogen", "−111")):
        c.segment((x - 0.8, y(g)), (x + 0.8, y(g)), color=ink, width=3.0)
        words(c, x, y(g) - (0.45 if isinstance(name, str) else 0.65), name, colour=ink)
        words(c, x, y(g) + 0.35, num, colour=ink)
    words(c, 4.3, y(60) + 0.35, "fast at 850 °C")
    words(c, 9.2, y(45) + 0.35, "slower")
    words(c, 0.4, 7.45, "Gibbs energy in kJ for each mole of ethane", pos="right")
    words(c, 4.6, 2.2, ["The deepest valley is the soot.", "A cracker stops one valley before."])
    says(c, 13.2, 0.3, "computed with the values of 25 °C; hills drawn by hand")
