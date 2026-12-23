"""P4, Chapter 15, fig:clo-steps. The steps of the clock in two rows of frames."""

from _p4_15 import FORMED, FULL, GREY, HIDDEN, HOI, IOD, IOD2, NEW, OLD, PER, USED, card, page, pill

from chb.figlib import figure


@figure("p4-15-hidden-hoi",
        size=(FULL, 2.75),
        aspect="auto",
        kind="mechanism",
        alt="Two rows of three frames. Upper row: an iodide ion and a peroxide molecule meet; HOI and a hydroxide ion are left; a "
        "second iodide ion comes, and iodine and hydroxide are made. Lower row: the same start; then a second peroxide molecule"
        " comes, and iodide, oxygen and water with a hydrogen ion are made.")
def hidden_hoi(c):
    page(c, FULL, 2.75)

    def fr(x, y, col):
        card(c, x, y, x + 3.45, y + 2.0, col, "white")

    for y, col, name, partner, pc, ends in (
        (3.95, NEW, "forward", IOD, FORMED, ((IOD2, FORMED), ("\\mathrm{OH^-}", GREY))),
        (0.55, OLD, "back", PER, USED, ((IOD, FORMED), ("\\mathrm{O_2}", GREY), ("\\mathrm{H_2O + H^+}", GREY))),
    ):
        for x in (0.1, 5.0, 9.9):
            fr(x, y, "muted" if x < 9 else col)
        pill(c, 1.0, y + 1.3, IOD, FORMED, 0.9)
        pill(c, 2.5, y + 0.7, PER, USED, 1.4)
        pill(c, 6.05, y + 1.3, HOI, HIDDEN, 1.4)
        if name == "forward":
            pill(c, 7.6, y + 1.3, "\\mathrm{OH^-}", GREY, 1.2)
        pill(c, 7.55, y + 0.55, partner, pc, 1.4 if partner == PER else 0.9)
        c.text((6.6, y + 0.55), "next:", pos="left", gap=2, color="muted")
        if name == "forward":
            pill(c, 10.9, y + 1.0, ends[0][0], ends[0][1], 1.0)
            pill(c, 12.4, y + 1.0, ends[1][0], ends[1][1], 1.2)
        else:
            pill(c, 10.75, y + 1.4, ends[0][0], ends[0][1], 0.9)
            pill(c, 12.3, y + 1.4, ends[1][0], ends[1][1], 1.0)
            pill(c, 11.62, y + 0.55, ends[2][0], ends[2][1], 2.2)
        for x in (3.65, 8.55):
            c.path([(x, y + 1.0), (x + 1.25, y + 1.0)], color="muted" if x < 5 else col, width=1.3, arrow="->")
        c.text((9.12, y + 1.35), name, pos="center", color=col)
    for x, w in ((1.82, "they meet"), (6.72, "the hidden one is there"), (11.62, "what is left")):
        c.text((x, 6.4), w, pos="center", color="muted")
    c.text((0.1, 3.05), "the same start, another second partner", pos="right", gap=0, color="muted")
