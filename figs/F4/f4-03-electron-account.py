"""F4, Chapter 3, fig:sal-account. The four rules of the oxidation number, with potassium permanganate as the example.
The rules are those of figs/P2/p2-11-oxidation-rules.py."""

from _f4_tags import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

RULES = (("An element by itself", "0", "not here"),
         ("An ion of one atom", "its charge", r"$\mathrm{K^+}$: +1"),
         ("In this order: F, group 1, group 2, H, O", "−1, +1, +2, +1, −2", "O: −2 each"),
         ("What is left", "the sum is the charge of the whole", r"Mn: +7"))
assert 1 + 7 + 4 * -2 == 0


@figure("f4-03-electron-account", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Four rules from top to bottom, with potassium permanganate, KMnO4, as the example. One: an element by "
            "itself has zero. Two: an ion of one atom has its charge, so potassium has plus one. Three: in this order, "
            "fluorine has minus one, group 1 plus one, group 2 plus two, hydrogen plus one and oxygen minus two, so "
            "each oxygen has minus two. Four: what is left makes the sum equal to the charge of the whole, so "
            "manganese has plus seven.")
def electron_account(c):
    page(c, FULL, 2.0)
    for k, (who, what, example) in enumerate(RULES):
        y = 3.35 - 1.02 * k
        last = k == 3
        c.rounded_rect(0.1, y, 10.2, y + 0.82, 0.1, color=MARK if last else "muted", width=0.8,
                       fill=tint(MARK if last else "muted", 0.9))
        c.text((0.35, y + 0.41), rf"\strut {k + 1}", pos="right", gap=0, color="muted")
        c.text((0.85, y + 0.41), r"\strut " + who, pos="right", gap=0)
        c.text((10.0, y + 0.41), r"\strut " + what, pos="left", gap=0)
        c.text((11.85, y + 0.41), r"\strut " + example, color="muted" if k == 0 else COUNT)
    c.label((11.85, 4.68), r"\mathrm{KMnO_4}", pos="center")
