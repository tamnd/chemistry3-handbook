"""A2, Chapter 13, fig:wrg-form. The form for the lab: five boxes and a line for the new verdict."""

from _a2_13 import A, FULL, GREY, STRUT, figure, page


@figure("a2-13-form-five-boxes", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A sheet of paper with five empty boxes, three above and two below. Their titles are: 1 a suspect outside the list, 2 a line without "
            "an atom, 3 a forecast, 4 twice the error, 5 the second person. A larger box in the second row has four lines for the new verdict: "
            "fits, excluded, open, would change it.")
def form_five_boxes(c):
    page(c, FULL, 2.8)
    c.polygon([(0.1, 0.1), (13.3, 0.1), (13.3, 6.6), (12.9, 7.0), (0.1, 7.0)], color=GREY, width=0.9, fill="white")
    c.path([(12.9, 7.0), (12.9, 6.6), (13.3, 6.6)], color=GREY, width=0.9)
    titles = ("1 a suspect outside the list", "2 a line without an atom", "3 a forecast", "4 twice the error", "5 the second person")
    for k, words in enumerate(titles):
        x0, y0 = ((0.4 + 4.25 * k, 3.9) if k < 3 else (0.4 + 3.3 * (k - 3), 0.4))
        w, h = ((4.0, 2.6) if k < 3 else (3.15, 3.2))
        c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.06, color="ink", width=0.9)
        c.text((x0 + 0.12, y0 + h - 0.3), STRUT + words, pos="right", gap=0, size="footnotesize")
    c.rounded_rect(7.0, 0.4, 12.9, 3.6, 0.06, color=A, width=1.5)
    c.text((7.12, 3.3), STRUT + "the new verdict", pos="right", gap=0, color=A)
    for k, words in enumerate(("fits", "excluded", "open", "would change it")):
        y = 2.6 - 0.62 * k
        c.text((7.12, y), STRUT + words, pos="right", gap=0, size="footnotesize")
        c.segment((9.55, y - 0.12), (12.7, y - 0.12), color=GREY, width=0.6, dash="dotted")
