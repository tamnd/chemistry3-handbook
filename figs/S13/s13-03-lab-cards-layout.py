"""S13, Chapter 3, fig:zed-lab-cards. Two ways to lay out the cards of the lab."""

from _s13 import page

from chb.figlib import FULL, figure


@figure("s13-03-lab-cards-layout", size=(FULL, 2.6), kind="drawing",
        alt=("Above: cards in rows, one row for each element, with the labels Z = 6, Z = 7 and Z = 8. Below: cards in heaps, one "
             "heap for each number of electrons, with the labels 6, 7 and 10 electrons. The cards are blank."))
def layout(c):
    page(c, FULL, 2.6)

    def blank(x, y):
        c.rounded_rect(x, y, x + 1.0, y + 0.72, 0.06, color="muted", width=0.8, fill="white")
        for k in range(3):
            c.segment((x + 0.12, y + 0.17 + 0.18 * k), (x + 0.88, y + 0.17 + 0.18 * k), color="light", width=0.8)

    c.text((0.3, 6.15), r"\textbf{by element}", pos="right", gap=0)
    for k, (z, n) in enumerate(((6, 3), (7, 2), (8, 3))):
        x = 0.3 + 4.35 * k
        c.text((x, 5.45), f"Z = {z}", pos="right", gap=0, size="footnotesize")
        for i in range(n):
            blank(x + 1.12 * i, 4.35)
    c.segment((0.3, 3.75), (13.1, 3.75), color="light", width=0.8)
    c.text((0.3, 3.25), r"\textbf{by the number of electrons}", pos="right", gap=0)
    for k, (e, n) in enumerate(((6, 3), (7, 1), (10, 7))):
        x = 0.3 + 4.35 * k
        c.text((x, 2.55), f"{e} electrons", pos="right", gap=0, size="footnotesize")
        step = 0.11 if n < 5 else 0.08
        for i in range(n):
            blank(x + step * (n - 1 - i), 0.98 + step * (n - 1 - i))
    c.text((0.3, 0.45), "a row holds one element, and a heap can hold several", pos="right", gap=0, color="mutedtext", size="footnotesize")
