"""F2, Chapter 2, fig:lbl-code-in-three. The code H225 cut into its three parts."""

from _f2_label import MARK

from chb.figlib import WIDE, figure


@figure("f2-02-code-in-three", size=(WIDE, 1.75), kind="drawing",
        alt="The code H 2 25 in large letters. Under H: a hazard. Under 2: the family; 2 for fire, pressure and metals, 3 for the body, 4 for "
            "the environment. Under 25: the number in the list. Below stand the words: Highly flammable liquid and vapour.")
def in_three(c):
    c.view(0, 10.8, 0, 4.4)
    for x, big, head, lines in ((1.6, "H", "hazard", ["P would be", "a precaution"]), (5.2, "2", "family", ["2 physical, 3 body,", "4 environment"]),
                                (9.0, "25", "number", ["its place", "in the list"])):
        c.rounded_rect(x - 0.75, 2.9, x + 0.75, 4.3, 0.12, fill="white", color=MARK, width=1.2)
        c.text((x, 3.6), rf"\Huge {big}", size="LARGE", gap=0)
        c.text((x, 2.4), head, size="normalsize", color=MARK, gap=0)
        for i, line in enumerate(lines):
            c.text((x, 1.92 - 0.42 * i), line, gap=0)
    c.segment((0.4, 0.95), (10.4, 0.95), color="light", width=0.8)
    c.text((5.4, 0.45), "Highly flammable liquid and vapour", size="large", gap=0)
