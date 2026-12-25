"""F6, Chapter 7, fig:krl-who-could-not-come. The door of the hall from outside, and an empty chair."""

from _f6_07 import CREAM, GREY, INK, WOOD, box, figure, math, page, say, tint


@figure("f6-07-who-could-not-come", size=(4.77, 3.0), aspect="auto", kind="drawing",
        alt="A closed double door with a lit window over it, seen from the street. On the door a sheet: chemists authorized by their work "
            "or position. Outside, at the right, an empty chair turned to the door.")
def who_could_not_come(c):
    page(c, 4.77, 3.0)
    box(c, 0, 1.3, 12.1, 7.6, "#E9E2D4")
    box(c, 0, 0, 12.1, 1.3, "#C9C3B6")
    for y in (2.6, 3.9, 5.2, 6.5):
        c.segment((0, y), (12.1, y), color="#D8CFBD", width=0.8)
    box(c, 2.3, 1.3, 7.3, 7.35, "#CFC4AE", WOOD, 1.4)
    arch = [(2.7, 5.75), (2.7, 6.3)] + [(4.8 - 2.1 * math.cos(math.pi * k / 30), 6.3 + 0.8 * math.sin(math.pi * k / 30)) for k in range(31)] + [(6.9, 5.75)]
    c.polygon(arch, color=WOOD, fill="#F6D98B", width=1.6)
    for x in (4.1, 5.5):
        c.segment((x, 5.75), (x, 7.05), color=WOOD, width=1.1)
    for x0 in (2.7, 4.82):
        box(c, x0, 1.3, x0 + 2.08, 5.65, "#7A5A3C", WOOD, 1.6)
        for y0, y1 in ((1.65, 2.75), (3.0, 5.3)):
            box(c, x0 + 0.28, y0, x0 + 1.8, y1, "#8F6D4B", "#5E432B", 1.0)
    c.circle((4.62, 2.88), 0.08, n=20, color=INK, fill="#D9B45B")
    c.circle((4.98, 2.88), 0.08, n=20, color=INK, fill="#D9B45B")
    c.polygon([(3.15, 3.25), (6.45, 3.25), (6.45, 5.1), (3.15, 5.1)], color=GREY, fill=CREAM, width=1.0)
    say(c, 4.8, 4.68, ["chemists authorized", "by their work", "or position"], lead=0.5)
    # an empty chair, three quarters from the front, with its back away from the door
    x, y = 9.4, 0.65
    dark, light = WOOD, tint(WOOD, 0.45)
    c.polygon([(x - 0.75, y + 1.5), (x + 0.55, y + 1.3), (x + 1.05, y + 1.65), (x - 0.25, y + 1.85)], color=dark, fill=light, width=1.3)
    for a, b in (((x - 0.75, y + 1.5), 1.5), ((x + 0.55, y + 1.3), 1.5), ((x - 0.2, y + 1.8), 1.35)):
        c.segment(a, (a[0], a[1] - b), color=dark, width=3.4)
    c.segment((x + 1.05, y + 0.25), (x + 1.05, y + 3.5), color=dark, width=3.4)
    c.segment((x + 0.55, y + 1.3), (x + 0.55, y + 3.2), color=dark, width=3.4)
    for v in (1.75, 2.45, 3.1):
        c.polygon([(x + 0.55, y + v - 0.17), (x + 1.05, y + v + 0.13), (x + 1.05, y + v + 0.38), (x + 0.55, y + v + 0.08)], color=dark, fill=light, width=1.0)
