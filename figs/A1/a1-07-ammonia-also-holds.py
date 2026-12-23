"""A1, Chapter 7, fig:edt-ammonia. The price that zinc and calcium pay at pH 10 to the protons and to ammonia."""

import math

from _a1_07 import CA, EDGE, GREY, LOGK, STRUT, ZN, logk, metal, page, ring, tint

from chb.figlib import FULL, figure

FREE = {"Zn": 3.7e-6, "Ca": 0.94}                            # the share of the metal without ammonia, 0.1 mol/L; Harvey, Table 9.3.3
WHOLE = {m: (LOGK[m], logk(m, 10), logk(m, 10) + math.log10(FREE[m])) for m in FREE}
assert [f"{v:.2f}" for v in WHOLE["Zn"]] == ["16.50", "16.06", "10.63"] and [f"{v:.2f}" for v in WHOLE["Ca"]] == ["10.69", "10.25", "10.23"]
WORDS = ("table", "with the protons of pH 10", "and with ammonia")


@figure("a1-07-ammonia-also-holds", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Bars for the logarithm of the constant. Zinc: 16.50 in the table, 16.06 at pH 10, 10.63 at pH 10 with ammonia. Calcium: 10.69, 10.25 and 10.23.")
def ammonia(c):
    page(c, FULL, 2.5)
    x0, cm = 5.6, 0.42
    for k, (m, name, colour) in enumerate((("Zn", "zinc", ZN), ("Ca", "calcium", CA))):
        top = 5.55 - 2.6 * k
        c.text((0.15, top), STRUT + name, pos="right", gap=0, color=colour)
        for i, v in enumerate(WHOLE[m]):
            y = top - 0.62 * i
            c.polygon([(x0, y - 0.21), (x0 + cm * v, y - 0.21), (x0 + cm * v, y + 0.21), (x0, y + 0.21)], fill=tint(colour, (0.75, 0.5, 0.0)[i]), color=colour, width=0.8)
            if i and WHOLE[m][i - 1] - v > 0.2:
                c.polygon([(x0 + cm * v, y - 0.21), (x0 + cm * WHOLE[m][i - 1], y - 0.21), (x0 + cm * WHOLE[m][i - 1], y + 0.21), (x0 + cm * v, y + 0.21)], color=GREY, width=0.7)
            last = max(v, WHOLE[m][i - 1] if i else 0)
            c.text((x0 + cm * last + 0.12, y), STRUT + f"{v:.2f}", pos="right", gap=0, color=colour)
            c.text((x0 - 0.75, y), STRUT + WORDS[i], pos="left", gap=0, color="mutedtext")
            if i == 1:
                ring(c, x0 - 0.38, y, 0.2, protons=1)
            if i == 2:
                metal(c, x0 - 0.38, y, m, 0.09)
                for j in range(4):
                    a = math.radians(45 + 90 * j)
                    c.circle((x0 - 0.38 + 0.2 * math.cos(a), y + 0.2 * math.sin(a)), 0.06, n=12, fill="white", color=GREY, width=0.9)
    c.segment((x0, 0.95), (x0, 5.95), width=1.0)
    c.segment((0.15, 3.35), (13.3, 3.35), color=EDGE, width=0.6)
    for t in range(0, 17, 4):
        c.segment((x0 + cm * t, 0.95), (x0 + cm * t, 0.85), width=0.8)
        c.text((x0 + cm * t, 0.6), str(t))
    c.segment((x0, 0.95), (x0 + cm * 17.5, 0.95), width=1.0)
    c.text((x0 + cm * 8, 0.18), STRUT + "logarithm of the constant", color="mutedtext")
