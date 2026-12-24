"""F6, Chapter 5, fig:tpo-made-told. Who was first to make, to tell and to understand, from 1771 to 1779."""

from _f6_05 import FULL, GREY, LAVOISIER, PRIESTLEY, SCHEELE, SOURCE, W, box, dot, figure, page, say, span, tint, when


@figure("f6-05-made-told-understood", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three rows with the years 1771 to 1779. Made: a dashed bar for the notes of Scheele before 1773, then Priestley on 1 "
            "August 1774, then Lavoisier in April 1775. Told: Priestley in March 1775, Lavoisier in April 1775, the book of Scheele "
            "in 1777. Understood: only Lavoisier, in the volume of 1778.")
def made_told_understood(c):
    page(c, FULL, 2.75)
    at = when(c, 2.75, 12.7, 0.75, 1771, 1779, ticks=range(1771, 1780))
    rows = {"made": 5.6, "told": 3.75, "understood": 1.95}
    for word, y in rows.items():
        box(c, 0.1, y - 0.78, W - 0.1, y + 0.78, tint(GREY, 0.95))
        say(c, 0.3, y, rf"\textbf{{{word}}}", pos="right")
    y = rows["made"]
    span(c, at(1771), at(1773), y, GREY, h=0.3, known=False)
    say(c, (at(1771) + at(1773)) / 2, y + 0.42, "Scheele, notes", color=SCHEELE)
    dot(c, at(1774 + 7 / 12), y, r=0.09)
    say(c, at(1774.58), y + 0.42, "Priestley, 1 August 1774", color=PRIESTLEY)
    dot(c, at(1775 + 116 / 365), y, r=0.09)
    say(c, at(1775.32) + 0.05, y - 0.42, "Lavoisier, April 1775", color=LAVOISIER)
    y = rows["told"]
    dot(c, at(1775 + 2.5 / 12), y, r=0.09)
    say(c, at(1774.75), y + 0.42, "Priestley, letters, March 1775", color=PRIESTLEY)
    dot(c, at(1775 + 116 / 365), y, r=0.09)
    say(c, at(1775.32) + 0.05, y - 0.42, "Lavoisier, paper, 27 April 1775", color=LAVOISIER)
    span(c, at(1777), at(1778), y, SOURCE, h=0.22)
    say(c, at(1777.75), y + 0.42, "Scheele, book, 1777", color=SCHEELE)
    y = rows["understood"]
    span(c, at(1778), at(1779), y, SOURCE, h=0.22)
    say(c, at(1778) - 0.15, y, "Lavoisier, the changed paper, 1778", pos="left", color=LAVOISIER)
