"""F6, Chapter 8, fig:smo-check-type. Four substances of the type of water, and one that does not fit."""

from _f6_08 import FULL, GREY, INK, SOURCE, canvas, card, ch, figure, say, tower

FIVE = (("A", "wood spirit", ("CH3", "O", "H")), ("B", "ether", ("C2H5", "O", "C2H5")), ("C", "acetic acid", ("CH3", "CO", "O", "H")),
        ("D", "acetic ether", ("CH3", "CO", "O", "C2H5")), ("E", "ethyl chloride", ("C2H5", "Cl")))


@figure("f6-08-check-type", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="Five cards. A, wood spirit: CH3, O, H. B, ether: C2H5, O, C2H5. C, acetic acid: CH3, CO, O, H. D, acetic ether: CH3, CO, O, C2H5. E, ethyl chloride: C2H5, Cl. At the right stands an empty tower with O and the question: which one does not fit?")
def five(c):
    canvas(c, FULL, 1.35)
    for k, (letter, name, parts) in enumerate(FIVE):
        x = 1.52 + 3.5 * (k % 3)
        y = 2.65 if k < 3 else 0.9
        card(c, x - 1.42, y - 0.72, x + 1.72, y + 0.72, GREY, 0.97)
        say(c, x - 1.27, y + 0.37, rf"\textbf{{{letter}}}", pos="right", color=SOURCE)
        say(c, x + 0.15, y + 0.37, name)
        say(c, x + 0.15, y - 0.25, "$-$".join(ch(p) for p in parts), size="normalsize")
    x = 11.95
    tower(c, x + 0.1, 2.4, "?", "?", (SOURCE, SOURCE), size="normalsize", d=0.36)
    say(c, 9.0, 1.1, ["Which one does not fit?", "For the others, name the", "two pieces of the tower."], pos="right", color=INK)
