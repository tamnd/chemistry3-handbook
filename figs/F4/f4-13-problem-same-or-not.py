"""F4, Chapter 13, fig:wor-problem-same. Four pairs of labels for exr:wor-same-or-not. The CAS numbers are those of PubChem."""

from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

PT = r"$\mathrm{[PtCl_2(NH_3)_2]}$"
PAIRS = (("A", (("glucose", "50-99-7"), ("glucose", "492-61-5"))), ("B", (("copper(II) sulfate, blue", "7758-99-8"), ("copper(II) sulfate, white", "7758-98-7"))),
         ("C", (("E 300", "50-81-7"), ("ascorbic acid", "50-81-7"))), ("D", ((PT, "15663-27-1"), (PT, "14913-33-8"))))


@figure("f4-13-problem-same-or-not", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four pairs of labels. A: glucose 50-99-7 and glucose 492-61-5. B: copper(II) sulfate, blue, 7758-99-8 and copper(II) "
            "sulfate, white, 7758-98-7. C: E 300 50-81-7 and ascorbic acid 50-81-7. D: [PtCl2(NH3)2] 15663-27-1 and [PtCl2(NH3)2] 14913-33-8.")
def problem_same_or_not(c):
    page(c, FULL, 2.0)
    for k, (letter, sides) in enumerate(PAIRS):
        y = 3.85 - 1.24 * k
        c.text((0.45, y + 0.55), STRUT + rf"\textbf{{{letter}}}", color=MARK)
        for j, (name, number) in enumerate(sides):
            x = 1.0 + 6.25 * j
            c.rounded_rect(x, y, x + 6.05, y + 1.1, 0.1, fill="white" if k % 2 else tint(MARK, 0.94), color=MARK, width=0.9)
            c.text((x + 0.25, y + 0.55), STRUT + name, pos="right", gap=0)
            c.text((x + 5.85, y + 0.55), STRUT + number, pos="left", gap=0, color=COUNT)
