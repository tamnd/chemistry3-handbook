"""M3, Chapter 9, fig:lum-problem-greenhouse. One pane between plants and wind, and the two ways on each side."""

from _m3_09 import BACK, FILL, GLASS, METAL, page, rect, tint, words

from chb.figlib import FULL, figure

H = 2.6
COLOURS = "real"
assert round(0.83 * 5.14, 2) == 4.27


@figure("m3-09-problem-greenhouse-pane", size=(FULL, H), kind="drawing",
        alt="A single pane in the middle. Left the room with a plant, right the night with wind. Two arrows lead from the room to the pane: air 3 and radiation 4.27. Two arrows lead from the pane to the wind: air 19, drawn very "
            "thick, and radiation 4.27. On each side of the pane a dashed line shows where the film could lie.")
def house(c):
    page(c, FULL, H)
    rect(c, 0.3, 0.8, 6.45, 5.6, colour=None, width=0, fill="#F3F8EC", layer=BACK)
    rect(c, 7.0, 0.8, 13.15, 5.6, colour=None, width=0, fill="#E3EAF5", layer=BACK)
    rect(c, 6.45, 0.8, 7.0, 5.6, colour="#5B8FA3", width=1.2, fill=GLASS, layer=FILL)
    for x in (6.33, 7.12):
        c.segment((x, 0.8), (x, 5.6), color=METAL, width=1.8, dash="dashed")
    words(c, 6.73, 6.2, "film here, or here?")
    c.path([(6.0, 5.98), (6.3, 5.65)], color="ink", width=0.8, arrow="->")
    c.path([(7.45, 5.98), (7.15, 5.65)], color="ink", width=0.8, arrow="->")
    c.polygon([(0.6, 0.85), (1.4, 0.85), (1.52, 1.6), (0.48, 1.6)], color="#7C2D12", width=0.8, fill="#C2703D", layer=FILL)
    c.segment((1.0, 1.6), (1.0, 3.1), color="#15803D", width=2.0)
    for y, s in ((2.0, 1), (2.35, -1), (2.7, 1), (3.0, -1)):
        c.polygon([(1.0, y), (1.0 + 0.25 * s, y + 0.28), (1.0 + 0.55 * s, y + 0.22), (1.0 + 0.3 * s, y - 0.02)], color="#15803D", width=0.7, fill="#86C28B", layer=FILL)
    words(c, 1.65, 5.1, "plants, warm")
    words(c, 11.75, 5.1, "wind, cold")
    unit = 0.045                                            # half the width of an arrow for each W/(m2 K)
    for x0, x1, y, h, ink in ((4.1, 6.15, 3.9, 3, "#2563EB"), (4.1, 6.15, 2.0, 4.27, "#D97706"), (7.3, 9.95, 3.75, 19, "#2563EB"), (7.3, 9.95, 2.0, 4.27, "#D97706")):
        b = unit * h
        tip, wing = 0.35 + 0.3 * b, b + 0.13
        c.polygon([(x0, y - b), (x1 - tip, y - b), (x1 - tip, y - wing), (x1, y), (x1 - tip, y + wing), (x1 - tip, y + b), (x0, y + b)], color=ink, width=0.7, fill=tint(ink, 0.45), layer=FILL)
        word = f"{'air' if ink == '#2563EB' else 'radiation'}: {h}"
        words(c, x0 - 0.12 if x0 < 5 else x1 + 0.15, y, word, pos="left" if x0 < 5 else "right", gap=0)
    words(c, 6.73, 0.35, r"$\text{the numbers are for bare glass, in W/(m}^2\ \text{K)}$", colour="mutedtext")
