"""F6, Chapter 14, fig:wim-hands. The tasks behind the night with the mice of 1940 and the months after it, with the names."""

from _f6_14 import CREAM, FULL, GREY, INK, SLIP, WOOD, bold, box, figure, page, say

TOP = ((3.55, "keeps the mould alive", ["Alexander Fleming*"]), (2.9, "leads the group", ["Howard Florey*"]), (3.3, "gets the substance out", ["Ernst Chain*", "Norman Heatley"]),
       (3.65, "vessels, the night watch", ["Norman Heatley"]))
LOW = ((3.07, "tests on animals", ["Margaret Jennings"]), (3.03, "gives it to patients", ["Mary Ethel Florey"]),
       (4.8, "grow the mould", ["Ruth Callow, Claire Inayat,", "Betty Cooke, Peggy Gardner,", "Megan Lancaster,", "Patricia McKegney"]), (2.5, "burn the vessels", ["potters,", "no name", "found"]))


@figure("f6-14-hands-of-one-experiment", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Eight boxes with tasks and names. Keeps the mould alive: Fleming, with a star. Leads the group: Florey, star. Gets the substance out: Chain, star, and Heatley. Vessels and the night watch: Heatley. Tests on animals: Jennings. Gives it to patients: Mary Ethel Florey. Grow the mould: six women. Burn the vessels: potters, no name found, in a dashed box.")
def hands(c):
    page(c, FULL, 2.0)
    for line, y1, h in ((TOP, 5.0, 1.65), (LOW, 3.2, 2.55)):
        x = 0.03
        for w, task, names in line:
            none = "potters," in names
            box(c, x, y1 - h, x + w - 0.12, y1, GREY if none else WOOD, "white" if none else CREAM, 1.2, "dashed" if none else "solid")
            m = x + (w - 0.12) / 2
            say(c, m, y1 - 0.33, task, color=GREY)
            for j, n in enumerate(names):
                star = "*" in n
                say(c, m, y1 - 0.83 - 0.43 * j, bold(n.replace("*", "")) + (r" $\star$" if star else ""), color=SLIP if star else GREY if none else INK)
            x += w
    say(c, 0.1, 0.27, r"$\star$ on the prize of 1945", pos="right", color=SLIP)
