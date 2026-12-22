"""F2, Chapter 4, fig:wei-summary-map. Three questions lead to a tool for a volume, and one test is for all of them."""

from _f2_04 import PUSH, STEEL, WATER, tint

from chb.figlib import FULL, figure

H = 3.1 * 2.54
ENDS = ((0.1, STEEL, "beaker, cylinder", "a hint, or 0.5 percent"), (3.5, PUSH, "burette", "two readings, 0.03 mL"),
        (6.9, WATER, "volumetric flask", "0.08 mL in 100 mL"), (10.3, WATER, "pipette, syringe", "0.03 mL in 25 mL"))
W = 3.25


@figure("f2-04-summary-choose-a-tool", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A tree with three questions. Does the volume stand in the result? No leads to a beaker or a cylinder. Yes leads to: do you know the volume "
            "beforehand? No leads to a burette. Yes leads to: is it filled up to a ring, or taken out? Filled up leads to a volumetric flask, taken out to a pipette "
            "or a syringe. A bar under all four says: weigh the water that it gives.")
def choose_a_tool(c):
    c.view(0, 13.7, 0, H * 13.7 / (FULL * 2.54))

    def ask(x0, x1, y, *lines):
        c.rounded_rect(x0, y, x1, y + 1.1, 0.12, fill=tint("muted", 0.9), color="muted", width=0.9)
        for k, line in enumerate(lines):
            c.text(((x0 + x1) / 2, y + 0.55 + 0.23 * (len(lines) - 1) - 0.46 * k), r"\strut " + line, gap=0)

    def way(pts, words, at, colour="ink"):
        c.path(pts, color=colour, width=1.5, arrow="->")
        c.text(at, words, color=colour, gap=0)
    ask(2.3, 7.0, 6.6, "Does this volume stand", "in the result?")
    ask(5.6, 10.2, 4.75, "Do you know beforehand", "how much it is?")
    ask(8.2, 13.6, 2.95, "Do you fill up to it,", "or do you take it out?")
    way([(2.9, 6.55), (2.9, 5.6), (1.7, 5.6), (1.7, 2.45)], "no", (2.3, 5.88), STEEL)
    way([(7.05, 7.15), (8.0, 7.15), (8.0, 5.9)], "yes", (7.6, 7.42))
    way([(6.2, 4.7), (6.2, 3.8), (5.1, 3.8), (5.1, 2.45)], "no", (5.65, 4.08), PUSH)
    way([(10.25, 5.3), (11.2, 5.3), (11.2, 4.1)], "yes", (10.75, 5.57))
    way([(8.8, 2.9), (8.8, 2.45)], "fill up", (8.05, 2.68), WATER)
    way([(12.4, 2.9), (12.4, 2.45)], "take out", (11.5, 2.68), WATER)
    for x, colour, name, good in ENDS:
        c.rounded_rect(x, 1.1, x + W, 2.4, 0.12, fill=tint(colour, 0.86), color=colour, width=1.2)
        c.text((x + W / 2, 2.05), r"\strut " + name, color=colour, gap=0)
        c.text((x + W / 2, 1.45), r"\strut " + good, gap=0, size="footnotesize")
    c.rounded_rect(0.1, 0.1, 10.3 + W, 0.8, 0.12, fill="white", color="ink", width=0.9)
    c.text((6.8, 0.45), r"\strut one test for all of them: weigh the water that it gives", gap=0)
