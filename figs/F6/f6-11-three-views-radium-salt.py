"""F6, Chapter 11, fig:irb-three-views. A white salt, thirty of its metal atoms, and the line in the notebook."""

from _f6_11 import CREAM, FULL, GREY, INK, RED, SOURCE, WOOD, bold, box, figure, mean, page, rect, say


@figure("f6-11-three-views-radium-salt", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three views of one salt. Left: a small heap of white salt on black paper. Middle: thirty balls in rows, twenty-nine grey ones for barium and one red one for radium. Right: a sheet with the formulas of barium chloride and radium chloride, 29 parts and one part, "
            "and the mean weight 140.")
def views(c):
    page(c, FULL, 2.3)
    for k, name in enumerate(("what you see", "what we draw", "what you write")):
        say(c, 2.1 + 4.63 * k, 5.45, bold(name), size="small")
    box(c, 0.1, 0.9, 4.1, 5.0, INK, "#1F2937", 1.0)
    heap = [(0.8, 2.0), (1.1, 2.35), (1.35, 2.5), (1.6, 2.95), (1.95, 3.15), (2.2, 3.35), (2.5, 3.1), (2.75, 2.75), (3.0, 2.55), (3.2, 2.2), (3.45, 2.0)]
    c.polygon(heap, color="#D1D5DB", fill="white", width=0.8)
    for a, b in ((1.5, 2.3), (1.9, 2.6), (2.2, 2.2), (2.5, 2.6), (2.8, 2.25), (2.15, 2.95), (1.2, 2.15)):
        c.polygon([(a, b), (a + 0.16, b + 0.05), (a + 0.12, b + 0.2), (a - 0.04, b + 0.15)], color="#9CA3AF", fill="#F3F4F6", width=0.5)
    box(c, 4.73, 0.9, 8.73, 5.0, GREY, "white")
    for j in range(5):
        for i in range(6):
            new = (i, j) == (4, 3)
            c.circle((5.23 + 0.6 * i, 1.55 + 0.7 * j), 0.27, n=36, color=RED if new else GREY, fill=RED if new else "#D1D5DB", width=0.9)
    rect(c, 9.36, 0.9, 13.36, 5.0, WOOD, CREAM, 1.0)
    say(c, 11.36, 4.4, r"29 parts BaCl\textsubscript{2}")
    say(c, 11.36, 3.85, r"1 part RaCl\textsubscript{2}")
    say(c, 11.36, 2.9, ["mean weight", "of the metal"], color=GREY)
    say(c, 11.36, 1.65, bold(f"{mean(1 / 30):.0f}"), color=SOURCE, size="Large")
    say(c, 2.1, 0.45, "a white salt", color=GREY)
    c.circle((5.0, 0.45), 0.14, n=30, color=RED, fill=RED)
    say(c, 5.25, 0.45, "radium", pos="right")
    c.circle((6.85, 0.45), 0.14, n=30, color=GREY, fill="#D1D5DB")
    say(c, 7.1, 0.45, "barium", pos="right")
    say(c, 11.36, 0.45, "one number", color=GREY)
