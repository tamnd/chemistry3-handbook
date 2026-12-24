"""F6, Chapter 9, fig:crd-indium. Indium at 75.6 and at 113.4 in the rows of its neighbours. The weights are those of 1869."""

from _f6_09 import FULL, GREY, SLIP, SOURCE, W, card, empty, figure, page, say, tint

UPPER = (("Zn", None), ("", "68"), ("", "70"), ("As", None), ("Se", None), ("Br", None))
LOWER = (("Cd", None), ("", "free"), ("Sn", None), ("Sb", None), ("Te", None), ("I", None))
FAMILY = ("Mg", "Al", "Si", "P", "S", "Cl")


@figure("f6-09-indium-two-ways", size=(FULL, 2.5), aspect="auto", kind="periodic-table",
        alt="Two rows of cards under the families of Mg, Al, Si, P, S and Cl. Upper row: Zn 65.2, two empty places, As 75, Se 79.4, Br 80. Lower row: Cd 112, a free place under aluminium, Sn 118, Sb 122, Te 128, I 127. "
            "Indium with InO has 75.6 and points at arsenic, where the place is taken. Indium with In2O3 has 113.4 and points at the free place.")
def two(c):
    page(c, FULL, 2.5)
    x = lambda k: 4.5 + 1.65 * k
    for k, name in enumerate(FAMILY):
        say(c, x(k), 6.0, f"family of {name}" if k == 0 else name, color=GREY)
    for y, row in ((4.35, UPPER), (1.95, LOWER)):
        for k, (s, words) in enumerate(row):
            if s:
                card(c, x(k), y, s)
            else:
                empty(c, x(k), y, words, color=SOURCE if words == "free" else GREY, fill=tint(SOURCE, 0.9) if words == "free" else "white")
    for y, formula, weight, colour in ((4.35, "InO", "75.6", SLIP), (1.95, "In$_2$O$_3$", "113.4", SOURCE)):
        card(c, 1.0, y, "In", weight, color=colour, ink=colour, width=1.4)
        say(c, 1.0, y - 0.8, f"as {formula}", color=colour)
    c.path([(1.0, 4.95), (1.0, 5.5), (x(3), 5.5), (x(3), 4.92)], color=SLIP, width=1.4, arrow="->")
    say(c, x(3) + 0.15, 5.42, "taken", pos="right", color=SLIP)
    c.path([(1.75, 2.1), (2.6, 2.1), (2.6, 2.95), (x(1), 2.95), (x(1), 2.52)], color=SOURCE, width=1.4, arrow="->")
    say(c, W / 2, 0.55, r"37.8 parts of metal for 8 parts of oxygen: 2 $\times$ 37.8 = 75.6, but 3 $\times$ 37.8 = 113.4")
