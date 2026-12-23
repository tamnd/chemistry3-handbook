"""A1, Chapter 14, fig:qua-fit-for-whom. One titration with iodine and three people who ask for it."""

from _a1_14 import RIGHT, TITRANT, WRONG, bottle, card, cross, hook, page, tablet, words

from chb.figlib import FULL, figure

M, C, DROP = 176.1, 0.050, 0.05                      # g/mol, mol/L, mL
need = lambda mg: mg / M / C                         # mL
assert (round(need(100), 1), round(need(50), 1), round(need(0.010), 4)) == (11.4, 5.7, 0.0011)
assert round(100 * DROP / need(100), 1) == 0.4 and round(100 * DROP / need(50), 1) == 0.9 and round(DROP / need(0.010)) == 44


@figure("a1-14-fit-for-whom", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three cards. A tablet: 100 mg of the vitamin need 11.4 mL of iodine, one drop is 0.4 percent, the maker wants 5 percent: a hook. Juice: 50 mg need 5.7 mL, one drop is 0.9 percent: a hook with "
            "the condition that nothing else reacts. Blood serum: 0.01 mg needs 0.0011 mL, and one drop is 44 times too much: a cross.")
def fit(c):
    page(c, FULL, 2.75)
    rows = (("The tablet", "within 5 \\%", "11.4 mL", "0.4 \\% of it", RIGHT, "yes"), ("The juice", "the label", "5.7 mL", "0.9 \\% of it", TITRANT, "yes, if ..."),
            ("The blood", "a hundredth of a mg", "0.0011 mL", "44 times too much", WRONG, "no"))
    for k, (head, want, ml, drop, ink, end) in enumerate(rows):
        x = 4.2 + 3.45 * k
        card(c, x - 1.62, 0.1, x + 1.62, 6.85, colour=ink)
        words(c, (x, 6.45), r"\textbf{" + head + "}")
        if k == 0:
            tablet(c, x, 5.3, w=1.4)
        elif k == 1:
            bottle(c, x, 4.45, w=1.0, h=1.55, fill="#F9C774", full=0.8)
        else:
            c.rounded_rect(x - 0.17, 4.5, x + 0.17, 5.95, 0.16, fill="white", color="#7C97A6", width=1.0)
            c.rounded_rect(x - 0.14, 4.53, x + 0.14, 5.0, 0.13, fill="#F0D98A", color=None)
        for y, t in ((3.75, want), (2.85, ml), (1.95, drop)):
            words(c, (x, y), t)
        if k == 2:
            cross(c, x - 0.5, 0.85, 0.2)
            words(c, (x - 0.1, 0.85), end, pos="right", colour=ink)
        elif k == 0:
            hook(c, x - 0.55, 0.85, 0.25)
            words(c, (x - 0.1, 0.85), end, pos="right", colour=ink)
        else:
            words(c, (x, 0.85), end, colour=ink)
    for y, t in ((3.75, "is wanted"), (2.85, "iodine"), (1.95, "one drop is"), (0.85, "fit for it?")):
        words(c, (2.35, y), t, pos="left", colour="mutedtext")
        if y > 1:
            c.segment((0.3, y - 0.45), (13.2, y - 0.45), color="light", width=0.6)
