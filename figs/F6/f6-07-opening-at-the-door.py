"""F6, Chapter 7, fig:krl-opening. The hall empties, and a small print goes from one hand to another at the door."""

from _f6_07 import CREAM, FULL, GREY, INK, SOURCE, W, WOOD, box, figure, math, page, say, tint


def sleeve(c, x, y, s, ink, cuff):
    """An arm that comes from the side: s = 1 from the left, -1 from the right. The fist ends at x + s * 0.6."""
    c.polygon([(x - s * 5.0, y - 1.25), (x - s * 0.35, y - 0.38), (x - s * 0.35, y + 0.36), (x - s * 5.0, y + 0.35)], color=ink, fill=tint(ink, 0.35), width=1.2)
    c.polygon([(x - s * 0.38, y - 0.33), (x - s * 0.1, y - 0.29), (x - s * 0.1, y + 0.29), (x - s * 0.38, y + 0.32)], color=GREY, fill=cuff, width=0.9)
    skin, line = "#E8C4A2", "#8A6242"
    palm = [(x - s * 0.1, y - 0.27), (x + s * 0.45, y - 0.36), (x + s * 0.95, y - 0.3), (x + s * 1.02, y - 0.17), (x + s * 0.6, y - 0.1), (x + s * 0.55, y + 0.02),
            (x + s * 0.92, y + 0.08), (x + s * 0.95, y + 0.22), (x + s * 0.5, y + 0.3), (x - s * 0.1, y + 0.27)]
    c.polygon(palm, color=line, fill=skin, width=1.0)


@figure("f6-07-opening-at-the-door", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A hall seen from the back wall: five rows of chairs, most of them empty, a table with a lamp and a high window. At the "
            "right an open door. In front, large, one hand gives a small cream-coloured print to another hand. On the print: "
            "Sunto, Cannizzaro, 1858.")
def opening_at_the_door(c):
    page(c, FULL, 3.1)
    H = 7.87
    box(c, 0, 2.6, W, H, "#F3EDE1")
    box(c, 0, 0, W, 2.6, "#E0D3BC")
    # windows, the table of the chairman, and the door
    for x in (1.7, 4.3, 6.9):
        top = [(x + 0.62 * math.cos(math.pi * k / 16), 6.55 + 0.62 * math.sin(math.pi * k / 16)) for k in range(17)]
        c.polygon([(x + 0.62, 4.75), *top, (x - 0.62, 4.75)], color=WOOD, fill="#40506B", width=1.4)
        c.segment((x, 4.75), (x, 7.17), color=WOOD, width=1.0)
        c.segment((x - 0.62, 5.75), (x + 0.62, 5.75), color=WOOD, width=1.0)
    c.polygon([(9.55, 2.3), (9.55, 6.9), (12.4, 6.9), (12.4, 2.3)], color=WOOD, fill="#40506B", width=2.2)
    c.polygon([(12.4, 2.3), (12.4, 6.9), (13.3, 7.3), (13.3, 1.8)], color=WOOD, fill=tint(WOOD, 0.45), width=1.6)
    c.circle((13.05, 4.5), 0.07, n=20, color=INK, fill=INK)
    for x, y in ((10.2, 6.2), (11.6, 5.9), (10.9, 6.5), (12.0, 6.55)):
        c.circle((x, y), 0.03, n=10, color="white", fill="white")
    # rows of chairs
    for row, (y, s) in enumerate(((3.55, 0.62), (3.0, 0.78), (2.3, 0.98))):
        n = (11, 9, 7)[row]
        for k in range(n):
            x = 0.55 + k * (8.4 / (n - 1))
            c.segment((x - 0.3 * s, y - 0.42 * s), (x - 0.3 * s, y + 0.95 * s), color=WOOD, width=1.7)
            c.segment((x + 0.3 * s, y - 0.42 * s), (x + 0.3 * s, y + 0.95 * s), color=WOOD, width=1.7)
            for v in (0.9, 0.55):
                box(c, x - 0.3 * s, y + (v - 0.17) * s, x + 0.3 * s, y + v * s, tint(WOOD, 0.35), WOOD, 0.7)
            box(c, x - 0.36 * s, y - 0.05 * s, x + 0.36 * s, y + 0.1 * s, tint(WOOD, 0.55), WOOD, 0.7)
    # the hands and the print
    sleeve(c, 4.7, 1.35, 1, "#4B5563", "white")
    sleeve(c, 10.05, 1.2, -1, "#6B4E37", "white")
    c.polygon([(5.45, 0.15), (9.15, 0.35), (9.0, 3.05), (5.3, 2.85)], color=WOOD, fill=CREAM, width=1.4)
    c.segment((5.52, 0.2), (5.37, 2.8), color=WOOD, width=0.6)
    say(c, 7.23, 2.4, "SUNTO", size="large", color=INK)
    say(c, 7.24, 1.85, "di un corso di", size="footnotesize")
    say(c, 7.25, 1.45, "filosofia chimica", size="footnotesize")
    say(c, 7.27, 0.85, "S. Cannizzaro, 1858", color=SOURCE)
    for s, x, y in ((1, 5.55, 1.27), (-1, 9.12, 1.12)):
        c.polygon([(x - s * 0.28, y + 0.2), (x + s * 0.4, y + 0.16), (x + s * 0.44, y - 0.02), (x - s * 0.28, y - 0.06)], color="#8A6242", fill="#E8C4A2", width=1.0)
