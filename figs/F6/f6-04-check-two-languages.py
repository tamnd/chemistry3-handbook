"""F6, Chapter 4, fig:phg-check-translate. Two cards of two languages, each filled in on one side only."""

from _f6_04 import CREAM, GREY, OXYGEN, SOURCE, WOOD, box, figure, page, say


@figure("f6-04-check-two-languages", size=(4.77, 1.75), aspect="auto", kind="drawing",
        alt="Two cards with two halves each. Card a: on the left, phlogiston, stands: the nail has given its phlogiston to the damp "
            "air; the right half, oxygen, has empty lines. Card b: the left half has empty lines; on the right stands: the plant "
            "gives off oxygen and builds wood from the rest.")
def check_two_languages(c):
    page(c, 4.77, 1.75)
    M = 2.54 * 4.77
    say(c, 0.9 + (M - 1) / 4, 4.1, r"\textbf{phlogiston}", color=GREY, size="normalsize")
    say(c, 0.9 + 3 * (M - 1) / 4, 4.1, r"\textbf{oxygen}", color=OXYGEN, size="normalsize")
    for y, name, left, right in ((2.95, "a", ["The iron nail has given its", "phlogiston to the damp air."], None), (1.05, "b", None, ["The plant gives off oxygen and", "builds wood from the rest."])):
        say(c, 0.4, y, rf"\textbf{{{name}}}", size="large", color=SOURCE)
        for a, b, words in ((0.9, 0.9 + (M - 1) / 2 - 0.08, left), (0.9 + (M - 1) / 2 + 0.08, M - 0.1, right)):
            box(c, a, y - 0.8, b, y + 0.75, CREAM if words else "white", WOOD, 1.0)
            if words:
                say(c, (a + b) / 2, y + 0.2, words, lead=0.46)
            else:
                for v in (0.25, -0.3):
                    c.segment((a + 0.4, y + v), (b - 0.4, y + v), color=GREY, width=0.7, dash="dotted")
                say(c, b - 0.3, y + 0.42, "?", color=SOURCE, size="normalsize")
