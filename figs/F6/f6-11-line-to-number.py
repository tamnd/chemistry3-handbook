"""F6, Chapter 11, fig:irb-line-to-number. From a metal in a tube to a line, to Q and to a place: copper."""

from _f6_11 import FULL, GREY, INK, K, RYD, SOURCE, VIOLET, arrow, bold, box, figure, page, q_of, rect, say, tint

COPPER = K[29]


@figure("f6-11-line-to-number", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="Four boxes in a row with arrows. First: a metal plate in a glass tube, hit by electrons, sends out rays. Second: a photographic plate with two lines, the strong one at 1.549 angstrom. Third: the square root of 1215.2 over 1.549 is 28.01. Fourth: one more is 29, the place of copper.")
def way(c):
    page(c, FULL, 1.95)
    xs = (0.05, 3.55, 7.05, 10.55)
    for x, name in zip(xs, ("copper in the tube", "a line", "a number Q", "a place N")):
        box(c, x, 0.75, x + 2.85, 4.1, GREY, "white")
        say(c, x + 1.42, 4.5, bold(name))
    for x in xs[1:]:
        arrow(c, (x - 0.6, 2.4), (x - 0.08, 2.4), INK, 1.4)
    c.rounded_rect(0.3, 1.35, 2.65, 3.5, 0.5, color=GREY, fill="#F3F8FC", width=1.2)
    c.polygon([(1.75, 1.7), (2.0, 1.7), (2.3, 3.1), (2.05, 3.1)], color="#8A4B16", fill="#D08A4E", width=0.9)
    arrow(c, (0.45, 2.6), (1.85, 2.6), SOURCE, 1.4)
    say(c, 1.05, 2.98, "electrons", color=SOURCE)
    for k in range(3):
        arrow(c, (1.75 - 0.1 * k, 2.3 - 0.25 * k), (1.15 - 0.1 * k, 1.75 - 0.25 * k + 0.12 * k), VIOLET, 1.1)
    say(c, 1.5, 1.05, "rays go out", color=VIOLET)
    rect(c, 3.85, 1.7, 6.1, 3.5, INK, "#F8FAFC", 0.9)
    c.segment((4.35, 1.7), (4.35, 3.5), color=GREY, width=1.2)
    c.segment((5.3, 1.7), (5.3, 3.5), color=INK, width=3.0)
    say(c, 4.97, 1.25, rf"{COPPER} \AA", color=SOURCE)
    say(c, 8.47, 2.75, rf"$\sqrt{{\dfrac{{{RYD}}}{{{COPPER}}}}}$", size="small")
    say(c, 8.47, 1.4, bold(f"{q_of(COPPER):.2f}"), color=SOURCE, size="large")
    say(c, 11.97, 2.95, f"${q_of(COPPER):.2f} + 1$", size="small")
    say(c, 11.97, 1.95, bold("29"), color=SOURCE, size="LARGE")
    say(c, 6.73, 0.32, "one spectrum for one metal, and the same way for every metal", color=GREY)
