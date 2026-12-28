"""T4, Chapter 9, fig:crk-flame-or-current. One tube in a fire and one with an electric heater, and the carbon dioxide of the same heat."""

from _t4_09 import FULL, GREY, STEAM, figure, page, says, standard, tint, words

H = 3.5
KWH = 1e6 / 28.054 * standard("ethene")[0] / 3600
KINDS = [("flame of methane", 0.27, "#B91C1C"), ("electricity from coal", 1.0, GREY), ("electricity from gas", 0.4, GREY), ("a mixture", 0.3, GREY), ("wind or sun", 0.01, GREY)]
assert round(KWH, -1) in (1350, 1360)
TONNES = [KINDS[0][1]] + [round(KWH * v / 1000, 2) for _, v, _ in KINDS[1:]]


@figure("t4-09-flame-or-current", size=(FULL, H), kind="graph",
        alt="Above, the same tube over a row of flames and inside an electric coil. Below, five bars of carbon dioxide for the heat of one tonne of ethene: "
            "0.27 tonnes with a flame of methane, and with electricity 1.36 from coal, 0.54 from gas, 0.41 from a mixture and 0.01 from wind or sun.")
def views(c):
    page(c, FULL, H)
    for x, name in ((0.9, "a flame"), (7.4, "a current")):
        c.rounded_rect(x, 7.25, x + 5.2, 7.6, 0.05, fill=tint("#D9480F", 0.35), color="#7C2D12", width=1.1)
        words(c, x + 2.6, 8.3, name)
        for k in range(8):
            z = x + 0.5 + 0.6 * k
            if name == "a flame":
                c.path([(z - 0.13, 6.45), (z - 0.09, 6.75), (z, 7.1), (z + 0.09, 6.75), (z + 0.13, 6.45)], color="#B91C1C", width=0.9, fill=tint("#D9480F", 0.45), closed=True)
            else:
                c.path([(z - 0.15, 7.1), (z - 0.05, 7.75), (z + 0.1, 7.75), (z + 0.2, 7.1)], color=STEAM, width=1.6)
        if name == "a current":
            c.path([(x + 0.35, 7.1), (x + 0.35, 6.5)], color=STEAM, width=1.6)
            c.path([(x + 4.9, 7.1), (x + 4.9, 6.5)], color=STEAM, width=1.6)
            words(c, x + 2.6, 6.65, "a wire that glows", colour=STEAM)
    x0, k = 4.6, 5.2
    words(c, x0, 5.85, "carbon dioxide for 4.9 GJ, in t", pos="right")
    for i, ((name, _, ink), v) in enumerate(zip(KINDS, TONNES, strict=True)):
        y = 5.15 - 0.87 * i
        words(c, x0 - 0.2, y, name, pos="left")
        c.polygon([(x0, y - 0.27), (x0 + k * v, y - 0.27), (x0 + k * v, y + 0.27), (x0, y + 0.27)], fill=tint(ink, 0.5), color=ink, width=0.9)
        words(c, x0 + k * v + 0.15, y, f"{v:.2f}", pos="right")
    c.segment((x0, 1.25), (x0, 5.5), color="ink", width=1.0)
    says(c, 13.2, 0.35, "computed with invented numbers for the electricity")
