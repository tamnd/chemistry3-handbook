"""Q2, Chapter 7, fig:cnf-without-pull. The gauche shape of butane above anti by four methods. Data: data/Q2/butane-turn, good.csv; the measured value is that of balabin2009."""
from _q2_07 import EXACT, FULL, GREY, HARTREE, HYBRID, INK, data, figure, num, page, rect, tint, words


@figure("q2-07-without-the-far-pull", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four bars for the energy of the gauche shape of butane above anti, by HF, B3LYP, B3LYP-D4 and MP2, with a black line at the measured value of 2.76 kJ/mol. The bars of the two methods without a far pull, HF and B3LYP, are longer than the line. Those of B3LYP-D4 and MP2 end near it.")
def pull(c):
    page(c, FULL, 2.7)
    r = {float(v["angle_deg"]) > 170: v for v in data("butane-turn", "good") if v["held_deg"] == "free"}
    x0, w = 2.8, 1.75
    c.path([(x0 + w * 2.67, 1.5), (x0 + w * 2.85, 1.5), (x0 + w * 2.85, 6.1), (x0 + w * 2.67, 6.1)], closed=True, color=tint(GREY, 0.7), fill=tint(GREY, 0.7), width=0.2)
    for k, (key, name, col) in enumerate((("HF_Eh", "HF", GREY), ("B3LYP_Eh", "B3LYP", HYBRID), ("B3LYP_D4_Eh", "B3LYP-D4", HYBRID), ("MP2_Eh", "MP2", EXACT))):
        e, y = HARTREE * (float(r[False][key]) - float(r[True][key])), 5.2 - 1.1 * k
        rect(c, x0, y, x0 + w * e, y + 0.7, color=col, fill=col, k=0.6)
        words(c, x0 - 0.2, y + 0.35, name, pos="left", gap=0)
        words(c, x0 + w * e + 0.15, y + 0.35, num(e), pos="right", gap=0, color=col)
    c.segment((x0 + w * 2.76, 1.5), (x0 + w * 2.76, 6.1), color=INK, width=1.6)
    words(c, x0 + w * 2.76, 6.42, "measured: 2.76 ± 0.09")
    c.segment((x0, 1.5), (x0 + w * 5.9, 1.5), color=GREY, width=0.9)
    for v in range(6):
        c.segment((x0 + w * v, 1.5), (x0 + w * v, 1.38), color=GREY, width=0.8)
        words(c, x0 + w * v, 1.1, str(v))
    words(c, x0 + w * 2.95, 0.5, "gauche above anti, kJ/mol")
