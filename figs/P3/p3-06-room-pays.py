"""P3, Chapter 6, fig:gib-room-pays. The entropy of the system and of the room for four changes, and the sum times -T."""

from _p3_06 import BIG, CHANGES, ENTROPY, FREE, GREY, HEAT, STOCK, T25, gibbs, page, room, say, signed, tint

from chb.figlib import FULL, figure

H = 3.3
SCALE = {"cold bag": (0.015, ""), "warm bag": (0.0015, "ten times smaller"), "ice melts": (0.075, "five times larger"), "water evaporates": (0.015, "")}
SUMS = {k: v[1] + room(v[0]) for k, v in CHANGES.items()}
assert all(abs(-T25 * SUMS[k] / 1000 - gibbs(*v)) < 1e-9 for k, v in CHANGES.items())
assert [round(x, 1) for x in SUMS.values()] == [22.5, 1244.7, 1.8, -28.7]


@figure("p3-06-room-pays", size=(FULL, H), kind="graph",
        alt="Four groups of three bars, entropies in joules per kelvin. Cold bag: system plus 108.7, room minus 86.2, sum plus 22.5. Warm bag: minus 137.5, plus 1382, plus 1245. Ice melts: "
            "plus 22.0, minus 20.1, plus 1.8. Water evaporates to vapour of 1 bar: plus 118.9, minus 147.6, minus 28.7. Below: minus 6.7, minus 371.1, minus 0.5 and plus 8.6 kilojoules.")
def both_accounts(c):
    page(c, FULL, H)
    y0, w = 4.7, 0.78
    for k, (name, (h, s)) in enumerate(CHANGES.items()):
        x = 1.0 + 3.3 * k
        f, note = SCALE[name]
        say(c, x + 0.95, 8.05, name)
        if note:
            say(c, x + 0.95, 7.62, note, "mutedtext", size="footnotesize")
        for i, (v, col, t) in enumerate(((s, STOCK, "system"), (room(h), HEAT, "room"), (SUMS[name], ENTROPY, "sum"))):
            a = x + 0.95 * i
            c.polygon([(a - w / 2, y0), (a + w / 2, y0), (a + w / 2, y0 + v * f), (a - w / 2, y0 + v * f)], fill=tint(col, 0.5), color=col, width=0.9)
            say(c, a, y0 + v * f, f"${signed(v, 0 if abs(v) > 1000 else 1)}$", col, "above" if v > 0 else "below", gap=2, size="footnotesize")
            say(c, a, 1.62, t, col, size="footnotesize")
        c.segment((x - 0.5, y0), (x + 2.4, y0), color=STOCK, width=0.9)
        g = gibbs(h, s)
        c.rounded_rect(x - 0.45, 0.2, x + 2.35, 1.2, 0.1, color=FREE, width=1.0, fill=tint(FREE, 0.88 if g < 0 else 1.0))
        say(c, x + 0.95, 0.7, f"${signed(g)}$ kJ", FREE)
        if k:
            c.segment((x - 0.68, 1.4), (x - 0.68, 8.2), color=GREY, width=0.4)
    assert x + 2.4 < BIG
