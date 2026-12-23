"""O1, Chapter 13, fig:oxy-three-questions. Three questions to one powder, each with its tool."""

from _o1_13 import IN, OUT, arrow, lines, page, panel, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.75


@figure("o1-13-is-it-what-i-made", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Three panels. 1, is the start gone: a plate with three lanes. 2, is it one substance: a thin tube with powder beside a thermometer. 3, is it the right substance: "
            "two powders, the product and a known sample, that are mixed before the melting point is taken.")
def three_questions(c):
    page(c, FULL, H)
    for k, (q, tool) in enumerate(((["Is the start", "gone?"], "a plate"), (["Is it one", "substance?"], "the melting point"), (["Is it the right", "substance?"], "a mixed melting point"))):
        x = 2.25 + 4.48 * k
        panel(c, x - 2.05, 0.25, x + 2.05, 6.8, "accent", 0.95)
        words(c, x - 1.75, 6.4, f"{k + 1}", "accent")
        lines(c, x, 6.05, q)
        words(c, x, 0.65, tool, "accent")
    # the plate
    x = 2.25
    c.rounded_rect(x - 0.95, 1.3, x + 0.95, 4.9, 0.05, fill="white", color="ink", width=0.9)
    c.segment((x - 0.85, 1.75), (x + 0.85, 1.75), color="muted", width=0.7)
    c.segment((x - 0.85, 4.55), (x + 0.85, 4.55), color="muted", width=0.7, dash="dashed")
    for dx, ys in ((-0.55, (2.5,)), (0, (3.6,)), (0.55, (3.6,))):
        for y in ys:
            c.circle((x + dx, y), 0.14, fill="#6B7280", color=None)
    # the melting point
    x = 6.73
    c.path([(x - 0.75, 4.9), (x - 0.75, 1.55), (x - 0.62, 1.38), (x - 0.49, 1.55), (x - 0.49, 4.9)], color="ink", width=0.9)
    c.path([(x - 0.72, 2.1), (x - 0.72, 1.58), (x - 0.62, 1.43), (x - 0.52, 1.58), (x - 0.52, 2.1)], color=None, closed=True, fill="#D1D5DB")
    c.rounded_rect(x + 0.12, 1.6, x + 0.42, 4.9, 0.12, fill="white", color="ink", width=0.9)
    c.segment((x + 0.27, 1.6), (x + 0.27, 3.7), color="#C8102E", width=2.0)
    c.circle((x + 0.27, 1.6), 0.24, fill="#C8102E", color="ink", width=0.8)
    for j in range(7):
        c.segment((x + 0.42, 2.2 + 0.4 * j), (x + 0.58, 2.2 + 0.4 * j), color="ink", width=0.7)
    # the mixed melting point
    x = 11.21
    for dx, ink, said in ((-0.95, IN, "product"), (0.95, OUT, "sample")):
        c.path([(x + dx - 0.6, 3.6), (x + dx, 4.25), (x + dx + 0.6, 3.6)], color="ink", width=0.8, closed=True, fill="#E5E7EB")
        words(c, x + dx, 4.65, said, ink)
        arrow(c, (x + dx * 0.75, 3.4), (x + dx * 0.3, 2.6), ink)
    c.path([(x - 0.8, 1.5), (x, 2.4), (x + 0.8, 1.5)], color="ink", width=0.8, closed=True, fill="#E5E7EB")
