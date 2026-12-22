"""P2, Chapter 9, fig:buf-before-after. The books of the two beakers before and after 1.0 mmol of strong acid."""

from _p2_09 import ACID, BASE, PROTON, ethanoate

from chb.figlib import FULL, figure, tint

W = 3.3                                                # the room of one bar
PLACE = (0.0, 4.1, 7.6)                                # where the bars of a group begin
SPAN = {1: W, 3: 10.6}                                # how wide a group is
AFTER = 10 ** -ethanoate(10, 10, -1, 101) * 101        # mmol of H3O+ that are free at the end
assert round(AFTER, 4) == 0.0021
WATER = ((("\\mathrm{H_3O^+}", 0.0, PROTON),), (("\\mathrm{H_3O^+}", 1.0, PROTON),))
MIXTURE = tuple((("\\mathrm{CH_3COOH}", a, ACID), ("\\mathrm{CH_3COO^-}", b, BASE), ("\\mathrm{H_3O^+}", 0.0, PROTON))
                for a, b in ((10.0, 10.0), (11.0, 9.0)))
assert all(sum(v for _, v, _ in s[:2]) == 20 for s in MIXTURE)


def bars(c, x0, species, title, ph):
    """One group of bars; the height is the amount in mmol."""
    wide = SPAN[len(species)]
    c.segment((x0 - 0.1, 0), (x0 + wide - 0.1, 0), width=0.9)
    for k, (name, v, col) in enumerate(species):
        x = x0 + PLACE[k] + (W - 1.2) / 2 - 0.1
        if v:
            c.path([(x, 0), (x + 1.2, 0), (x + 1.2, v), (x, v)], closed=True, fill=tint(col, 0.45), color="ink", width=0.7)
        c.label((x + 0.6, v), f"{v:.1f}" if v else "\\approx 0", pos="above", gap=2, tick=True)
        c.label((x + 0.6, -0.35), name, pos="below", gap=0, tick=True)
    mid = x0 + (wide - 0.2) / 2
    c.text((mid, 14.6), title)
    c.label((mid, 13.2), ph, pos="center")


@figure("p2-09-before-after", size=(FULL, 2.6), kind="graph", aspect="auto",
        alt="Four groups of bars with amounts in millimoles. Water before: no free H3O+; water after 1.0 mmol of acid: 1.0 "
            "of H3O+, and the pH goes from 7.00 to 2.00. Mixture before: 10.0 of ethanoic acid and 10.0 of ethanoate; "
            "after: 11.0 and 9.0, with hardly any H3O+, and the pH goes from 4.76 to 4.67.")
def before_after(c):
    x = 0.0
    for name, states, phs in (("water", WATER, ("7.00", "2.00")), ("mixture", MIXTURE, ("4.76", "4.67"))):
        for when, species, ph in zip(("before", "after"), states, phs, strict=True):
            bars(c, x, species, when, f"\\mathrm{{pH}}\\ {ph}")
            x += SPAN[len(species)] + 1.0
        if name == "water":
            c.segment((x - 0.2, -1.6), (x - 0.2, 16.6), color="light", width=0.8)
            c.text(((x - 1.2) / 2, 16.4), "in water")
            left = x + 0.6
            x = left
    c.text(((left + x - 1.2) / 2, 16.4), "in the mixture")
    c.text((-0.5, 5.5), "mmol", pos="left", gap=0, tick=True)
    c.view(-1.9, x - 0.9, -1.9, 17.2)
