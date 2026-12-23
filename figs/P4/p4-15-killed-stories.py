"""P4, Chapter 15, fig:clo-killed. Six stories of the volume and the number that ended each."""

from _p4_15 import FULL, OLD, card, page, tint

from chb.figlib import figure


@figure("p4-15-killed-stories",
        size=(FULL, 3.0),
        aspect="auto",
        kind="drawing",
        alt="A table with six rows: the story, and the number that ended it. N2O5 falls apart in one step: 1300 times as fast with "
        "nitric oxide. Hydrogen and bromine meet, and it is done: order one half. Warm is fast because of more meetings: they "
        "grow by 1.7 percent for ten degrees. Each meeting counts: two in a billion do. A molecule reacts all by itself: its "
        "constant falls with the pressure. No mixture can go back and forth: 160 rounds.")
def killed_stories(c):
    page(c, FULL, 3.0)
    rows = (
        ("$\\mathrm{N_2O_5}$ falls apart in one step", "1300 times", "faster with $\\mathrm{NO}$"),
        ("Hydrogen and bromine meet: done", "order 1/2", "in bromine"),
        ("Warm is fast: more meetings", "1.7 percent", "more, for 10 °C"),
        ("Each meeting counts", "2 in a billion", "do, at 50 kJ/mol"),
        ("Order one: all by itself", "$k$ falls", "in a thin gas"),
        ("No mixture goes back and forth", "160 rounds", "in 15 minutes"),
    )
    c.text((0.35, 7.25), "the story", pos="right", gap=0, color="muted")
    c.text((7.3, 7.25), "what ended it", pos="right", gap=0, color="muted")
    for i, (story, number, rest) in enumerate(rows):
        y = 6.35 - 1.12 * i
        card(c, 0.1, y - 0.45, 6.6, y + 0.5, "muted", tint("ink", 0.96))
        c.text((0.35, y), story, pos="right", gap=0)
        c.segment((0.3, y - 0.24), (6.4, y + 0.27), color=OLD, width=0.7)
        c.text((7.3, y), number, pos="right", gap=0, color=OLD)
        c.text((9.9, y), rest, pos="right", gap=0)
