"""F6, Chapter 4, fig:phg-lab-jar. The two jars of the lab on their sticks in a dish of water, on the first day and after some days."""

from _f6_04 import FULL, GLASS, GREY, INK, METAL, SOURCE, WATER, WOOD, box, figure, math, page, say, smooth, tint


@figure("f6-04-lab-jar-over-water", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two pictures with an arrow between them. On the first day two jars stand upside down on flat sticks in a dish of "
            "water; in the bottom of the left jar, which is at the top now, is grey steel wool. Both jars are full of air down "
            "to the rim, and the water stands around them. After some days the wool is brown, the water in the left jar has risen, and a measure goes from "
            "the rim to the water. In the right jar the water is still at the rim.")
def lab_jar_over_water(c):
    page(c, FULL, 2.7)
    for x0, name, wool, rise in ((0.15, "first day", METAL, 0.0), (7.15, "after some days", "#9A4B1E", 1.1)):
        say(c, x0 + 3.05, 6.45, rf"\textbf{{{name}}}", size="normalsize")
        box(c, x0 + 0.1, 0.72, x0 + 6.0, 1.45, tint(WATER, 0.55), None)
        c.path([(x0, 1.75), (x0 + 0.1, 0.7), (x0 + 6.0, 0.7), (x0 + 6.1, 1.75)], color=GREY, width=1.8)
        c.segment((x0 + 0.1, 1.45), (x0 + 6.0, 1.45), color=WATER, width=1.2)
        for q, full in ((x0 + 1.55, True), (x0 + 4.5, False)):
            r, top = 0.95, 5.75
            for s in (-0.75, 0.75):
                box(c, q + s - 0.18, 0.74, q + s + 0.18, 0.88, tint(WOOD, 0.4), WOOD, 0.8)
            level = 0.95 + (rise if full else 0)
            box(c, q - r, 0.9, q + r, 1.5, "white", None)
            box(c, q - r, 0.9, q + r, level, tint(WATER, 0.45), None)
            c.segment((q - r, level), (q + r, level), color=GLASS, width=1.0)
            c.path([(q - r, 0.9), (q - r, top - 0.12), (q - r + 0.12, top), (q + r - 0.12, top), (q + r, top - 0.12), (q + r, 0.9)], color=GLASS, width=2.0)
            if full:
                for k in range(26):
                    a = 2.4 * k
                    u, v = q + 0.7 * math.cos(a) * ((k % 5) + 2) / 6, 5.3 + 0.32 * math.sin(1.7 * a) * ((k % 4) + 2) / 5
                    c.path(smooth([(u - 0.18, v - 0.06), (u, v + 0.08), (u + 0.08, v - 0.07), (u + 0.2, v + 0.05)]), color=wool, width=0.9)
                if rise:
                    c.path([(q + r + 0.25, 0.9), (q + r + 0.25, level)], color=SOURCE, width=1.4, arrow="<->")
                    say(c, q, level + 0.3, "measure", color=SOURCE)
        say(c, x0 + 1.55, 0.3, "with wool", color=INK)
        say(c, x0 + 4.5, 0.3, "without wool", color=INK)
    c.arrow((6.35, 3.6), (7.05, 3.6), color=INK, width=1.8)
