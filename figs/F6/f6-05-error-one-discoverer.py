"""F6, Chapter 5, fig:tpo-error. The idea of one name and one day, and under it the three rows with all the marks."""

from _f6_05 import FULL, GREY, LAVOISIER, PRIESTLEY, SCHEELE, SLIP, SOURCE, W, box, card, dot, figure, page, say, span, tint, when


@figure("f6-05-error-one-discoverer", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Above: an orange card with the words: discovered on 1 August 1774 by one person. Under it three rows from 1771 to "
            "1779. Made has a dashed bar and two marks, told has two marks and a bar, understood has one bar. An orange ring stands "
            "around the mark of 1 August 1774 in the first row, and a line leads from the card to it.")
def error_one_discoverer(c):
    page(c, FULL, 2.95)
    at = when(c, 2.75, 12.7, 0.75, 1771, 1779, ticks=range(1771, 1780))
    rows = {"made": 4.3, "told": 3.0, "understood": 1.7}
    for word, y in rows.items():
        box(c, 0.1, y - 0.55, W - 0.1, y + 0.55, tint(GREY, 0.95))
        say(c, 0.3, y, rf"\textbf{{{word}}}", pos="right")
    august, april, march = at(1774 + 7 / 12), at(1775 + 116 / 365), at(1775 + 2.5 / 12)
    card(c, august - 3.2, 6.05, august + 3.2, 7.15, SLIP, k=0.85, width=1.4)
    say(c, august, 6.6, "one name, one day: 1 August 1774", size="normalsize")
    c.segment((august, 6.05), (august, rows["made"] + 0.24), color=SLIP, width=1.4)
    c.circle((august, rows["made"]), 0.24, n=40, color=SLIP, fill=None, width=1.8)
    span(c, at(1771), at(1773), rows["made"], GREY, h=0.52, known=False)
    say(c, at(1772), rows["made"], "Scheele", color=SCHEELE)
    dot(c, august, rows["made"], r=0.1)
    say(c, august - 0.35, rows["made"], "Priestley", pos="left", color=PRIESTLEY)
    dot(c, april, rows["made"], r=0.1)
    say(c, april + 0.25, rows["made"], "Lavoisier", pos="right", color=LAVOISIER)
    dot(c, march, rows["told"], r=0.1)
    say(c, march - 0.25, rows["told"], "Priestley", pos="left", color=PRIESTLEY)
    dot(c, april, rows["told"], r=0.1)
    say(c, april + 0.2, rows["told"], "Lavoisier", pos="right", color=LAVOISIER)
    span(c, at(1777), at(1778), rows["told"], SOURCE, h=0.22)
    say(c, at(1778) + 0.12, rows["told"], "Scheele", pos="right", color=SCHEELE)
    span(c, at(1778), at(1779), rows["understood"], SOURCE, h=0.22)
    say(c, at(1778) - 0.15, rows["understood"], "Lavoisier", pos="left", color=LAVOISIER)
