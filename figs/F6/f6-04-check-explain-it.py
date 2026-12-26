"""F6, Chapter 4, fig:phg-check-ninth. Four metals that shine, and the four dull calxes that they leave."""

from _f6_04 import COAL, FULL, GREY, METAL, POWDER, RED, SOURCE, figure, heap, ingot, page, say

ROW = (("tin", METAL, (("white", POWDER, 0.85),)), ("lead", "#66707C", (("yellow", "#D9A400", 0.35), ("red", RED, 0.25))),
       ("iron", "#7B8794", (("black", COAL, 0.1), ("red", "#9A3B1E", 0.2))), ("copper", "#B5653A", (("black", COAL, 0.05),)))


@figure("f6-04-check-explain-it", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two rows with four things each. Upper row, metals: tin, lead, iron and copper, four shining bars. Lower row, calxes: a "
            "white heap of tin, a yellow and a red heap of lead, a black and a red heap of iron, and a black heap of copper. An "
            "arrow with a question mark goes down from each metal.")
def check_explain_it(c):
    page(c, FULL, 2.3)
    say(c, 0.15, 4.55, r"\textbf{metals}", pos="right")
    say(c, 0.15, 1.35, r"\textbf{calxes}", pos="right")
    for k, (name, metal, heaps) in enumerate(ROW):
        x = 3.2 + 2.95 * k
        ingot(c, x, 4.3, 1.7, 0.5, metal)
        c.path([(x - 0.55, 4.42), (x - 0.4, 4.7)], color="white", width=1.6)
        c.path([(x - 0.35, 4.42), (x - 0.2, 4.7)], color="white", width=1.6)
        say(c, x, 5.35, name, size="normalsize")
        c.arrow((x, 4.05), (x, 2.45), color=GREY, width=1.5)
        say(c, x + 0.3, 3.25, "?", color=SOURCE, size="large")
        w = 1.7 if len(heaps) == 1 else 1.15
        for q, (word, colour, light) in enumerate(heaps):
            u = x + (0 if len(heaps) == 1 else 1.22 * (q - 0.5))
            heap(c, u, 1.05, w, 0.85, colour, k=light)
            say(c, u, 0.6, word)
