"""P3, Chapter 4, fig:one-sum-of-q-over-t. Heat, work and heat over temperature for the four strokes."""

from _p3_04 import BIG, CV, ENTROPY, GREY, HEAT, QC, QH, ROUND, STOCK, TC, TH, WORK, page, say, signed, tint

from chb.figlib import BACK, FULL, figure

H = 2.2
SLEEVE = CV * (TH - TC)
ROWS = (("1", "on the hot bath, 500 K", QH, -QH, QH / TH), ("2", "in the sleeve", 0, -SLEEVE, 0), ("3", "on the cold bath, 300 K", QC, -QC, QC / TC), ("4", "in the sleeve", 0, SLEEVE, 0))
SUM = [sum(r[k] for r in ROWS) for k in (2, 3, 4)]
assert round(SUM[0]) == 1153 and abs(SUM[0] + SUM[1]) < 1e-9 and abs(SUM[2]) < 1e-12 and abs(SUM[0] - ROUND) < 1e-9 and round(SLEEVE) == 4157


@figure("p3-04-sum-of-q-over-t", size=(FULL, H), kind="drawing",
        alt="A table of the four strokes with heat, work and heat over temperature. 1: 2882 joules, minus 2882 joules, 5.76 joules per kelvin. 2: 0, minus 4157, 0. 3: minus "
            "1729, 1729, minus 5.76. 4: 0, 4157, 0. The sums are 1153, minus 1153 and 0.")
def table(c):
    page(c, FULL, H)
    cols = (7.9, 10.35, 13.1)
    top, step = 4.15, 0.78
    c.polygon([(cols[1] + 0.35, 0.2), (BIG, 0.2), (BIG, 5.45), (cols[1] + 0.35, 5.45)], fill=tint(ENTROPY, 0.9), color=None, layer=BACK)
    say(c, 0.2, 4.95, "stroke", "mutedtext", "right", gap=0)
    for x, t, col in zip(cols, ("$q$, J", "$w$, J", "$q/T$, J/K"), (HEAT, WORK, ENTROPY), strict=True):
        say(c, x, 4.95, t, col, "left", gap=0)
    c.segment((0, 4.57), (BIG, 4.57), color=STOCK, width=0.9)
    for k, (name, where, *v) in enumerate(ROWS):
        y = top - k * step
        say(c, 0.2, y, name, pos="right", gap=0)
        say(c, 0.8, y, where, pos="right", gap=0)
        for x, u, d in zip(cols, v, (0, 0, 2), strict=True):
            say(c, x, y, f"${signed(u, d)}$" if u else "$0$", "ink" if u else "mutedtext", "left", gap=0)
        if name != "4":
            c.segment((0, y - step / 2), (BIG, y - step / 2), color=GREY, width=0.35)
    y = top - 4 * step - 0.3
    c.segment((0, y + 0.45), (BIG, y + 0.45), color=STOCK, width=0.9)
    say(c, 0.2, y, "sum of the round", pos="right", gap=0)
    for x, u, col in zip(cols, SUM, (HEAT, WORK, ENTROPY), strict=True):
        say(c, x, y, f"${signed(u, 0)}$" if abs(u) > 1e-6 else "$0$", col, "left", gap=0, size="large" if col == ENTROPY else "")
