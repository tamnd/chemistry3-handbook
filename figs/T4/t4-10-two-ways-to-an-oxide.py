"""T4, Chapter 10, fig:ole-two-ways-to-an-oxide. Bands of mass for one tonne of ethylene oxide, over chlorine and over silver."""

from _t4_10 import ASH, CHLOR, FULL, GONE, GOOD, H2O, OLD_IN, OLD_OUT, OXY, EO, WATER, ash_per_tonne, band, ethene_per_tonne, figure, oxygen_per_tonne, page, says, words

H = 3.4
WIDE = 1.15                                                                     # centimetres for one tonne
S = 0.8
SILVER_IN = {"ethene": ethene_per_tonne(S), "oxygen": oxygen_per_tonne(S)}
SILVER_OUT = {"oxide": 1.0, "carbon dioxide": ash_per_tonne(S), "water": 2 * H2O / EO * (1 / S - 1)}
assert abs(sum(SILVER_IN.values()) - sum(SILVER_OUT.values())) < 0.002 and round(SILVER_OUT["water"], 2) == 0.2
INK = {"ethene": GOOD, "chlorine": CHLOR, "lime": GONE, "oxide": GOOD, "salt": CHLOR, "water": WATER, "oxygen": OXY, "carbon dioxide": ASH}
NAME = {"oxide": "ethylene oxide", "salt": "calcium chloride"}


@figure("t4-10-two-ways-to-an-oxide", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two band charts. Left, over chlorine: 0.64 tonnes of ethene, 1.61 of chlorine and 1.68 of lime become 1 tonne of ethylene oxide, 2.52 of calcium "
            "chloride and 0.41 of water. Right, over silver: 0.80 tonnes of ethene and 0.91 of oxygen become 1 tonne of ethylene oxide, 0.50 of carbon "
            "dioxide and 0.20 of water.")
def views(c):
    page(c, FULL, H)
    for x0, title, goes_in, out in ((0.2, "over chlorine", OLD_IN, OLD_OUT), (7.0, "over silver", SILVER_IN, SILVER_OUT)):
        words(c, x0 + 3.0, 8.3, title)
        total = sum(goes_in.values()) * WIDE
        y0 = 4.2
        c.rounded_rect(x0 + 2.75, y0 - total / 2 - 0.15, x0 + 3.25, y0 + total / 2 + 0.15, 0.08, fill="#ffffff", color="ink", width=1.1)
        for side, some in ((-1, goes_in), (1, out)):
            gap = 0.42 if len(some) == 3 else 0.6
            high = total + gap * (len(some) - 1)
            near, far = y0 + total / 2, y0 + high / 2
            for k, v in some.items():
                w = v * WIDE
                a, b = near - w / 2, far - w / 2
                if side < 0:
                    band(c, x0 + 1.55, b, x0 + 2.75, a, w, INK[k])
                else:
                    band(c, x0 + 3.25, a, x0 + 4.45, b, w, INK[k])
                name = NAME.get(k, k)
                pos, x = ("left", x0 + 1.45) if side < 0 else ("right", x0 + 4.55)
                if w > 0.42 and name != "carbon dioxide":
                    words(c, x, b, [name, f"{v:.2f} t"] if len(name) < 10 else [name.split()[0], name.split()[1] + f" {v:.2f} t"], pos=pos, colour=INK[k])
                elif name == "carbon dioxide":
                    words(c, x, b, ["carbon", f"dioxide {v:.2f} t"], pos=pos, colour=INK[k])
                else:
                    words(c, x, b, f"{name} {v:.2f} t", pos=pos, colour=INK[k])
                near -= w
                far -= w + gap
    says(c, 13.2, 0.35, "computed from the equations")
