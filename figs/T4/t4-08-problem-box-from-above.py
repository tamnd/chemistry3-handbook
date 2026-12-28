"""T4, Chapter 8: one box of apatite seen along its height"""

from _t4_08 import CALCIUM, FLUORIDE, GREY, math, orbit, page, PHOSPHATE_INK, says, SITES, tint, words

from chb.figlib import FULL, figure

H = 3.3


@figure("t4-08-problem-box-from-above", size=(FULL, H), aspect="auto", kind="crystal",
        alt="A rhombus with sides of 0.939 nanometres and angles of 60 and 120 degrees. Violet calcium ions, brown phosphate groups and green fluoride ions, each with its height as a share of the box. Fluoride sits at the four corners at 1/4 and 3/4. Two columns of calcium inside have the heights 0, 1/2 and 1. Around the corners stand six more calcium ions and six phosphate groups, at 1/4 or 3/4.")
def f(c):
    page(c, FULL, H)
    S = 5.9


    def at(x, y):
        return 1.4 + S * (x + y / 2), 1.55 + S * y * math.sqrt(3) / 2


    names = {0.0: "0", 0.25: "1/4", 0.5: "1/2", 0.75: "3/4", 1.0: "1"}
    c.path([at(0, 0), at(1, 0), at(1, 1), at(0, 1), at(0, 0)], color="ink", width=1.4)
    count = {}
    for kind, r, ink in (("P", 0.33, PHOSPHATE_INK), ("Ca2", 0.33, CALCIUM), ("Ca1", 0.33, CALCIUM), ("F", 0.22, FLUORIDE)):
        columns = {}
        for x, y, z in orbit(SITES[kind]):
            x, y, z = x % 1, y % 1, z % 1
            columns.setdefault((round(x, 3) % 1, round(y, 3) % 1), set()).add(round(z, 2) % 1)
        count[kind] = sum(len(v) for v in columns.values())
        for (x, y), high in columns.items():
            spots = [(x, y)] if kind != "F" else [(0, 0), (1, 0), (0, 1), (1, 1)]
            shown = sorted(high | ({1.0} if 0.0 in high else set()))
            for a, b in spots:
                p = at(a, b)
                c.circle(p, r, fill=tint(ink, 0.45), color=ink, width=1.0)
                off = {"P": 0, "Ca2": 0, "Ca1": -0.5, "F": 0.45 if b else -0.45}[kind]
                words(c, p[0], p[1] + off, ", ".join(names[h] for h in shown))
    assert count == {"P": 6, "Ca2": 6, "Ca1": 4, "F": 2}, count
    words(c, at(0.5, 0)[0], 0.8, "0.939 nm", colour=GREY)
    for y, r, ink, name in ((5.6, 0.33, CALCIUM, "calcium ion"), (4.8, 0.33, PHOSPHATE_INK, "phosphate group"), (4.0, 0.22, FLUORIDE, "fluoride ion")):
        c.circle((10.25, y - 2.2), r, fill=tint(ink, 0.45), color=ink, width=1.0)
        words(c, 10.7, y - 2.2, name, pos="right", colour=ink)
    says(c, 13.3, 0.4, "measured, heights rounded")
