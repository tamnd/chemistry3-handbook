"""A2, Chapter 13, fig:wrg-fourth-suspect. Three suspects share 100 percent, and a fourth one stands outside the frame."""

from _a2_13 import A, B, C, FULL, GREY, STRUT, WRONG, card, figure, page, tint


@figure("a2-13-the-suspect-who-was-not-asked", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A frame with the words the list of the program holds three cards: A with 99 percent, B with 0.7 percent and C with 0.3 percent. "
            "Outside the frame stands a fourth card, D, with a question mark in place of a share.")
def the_suspect_who_was_not_asked(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.1, 0.55, 9.6, 5.05, 0.15, color=GREY, width=1.2, fill=tint(GREY, 0.93))
    c.text((4.85, 5.4), STRUT + "the list of the program")
    for k, (name, share, ink) in enumerate((("A", r"99\,\%", A), ("B", r"0.7\,\%", B), ("C", r"0.3\,\%", C))):
        x = 1.75 + 3.1 * k
        card(c, x, 3.35, 2.6, 2.6, "", colour=ink, strong=k == 0)
        c.text((x, 3.6), rf"\Huge\textbf{{{name}}}", color=ink)
        c.text((x, 2.45), STRUT + "suspect " + name)
        c.text((x, 1.5), STRUT + share, color=ink)
    c.segment((0.75, 1.05), (9.0, 1.05), color="ink", width=0.7)
    c.text((4.85, 0.8), STRUT + r"together 100\,\%", size="footnotesize")
    card(c, 11.65, 3.35, 2.6, 2.6, "", colour=WRONG)
    c.text((11.65, 3.6), r"\Huge\textbf{D}", color=WRONG)
    c.text((11.65, 2.45), STRUT + "not asked")
    c.text((11.65, 1.5), STRUT + r"?\,\%", color=WRONG)
