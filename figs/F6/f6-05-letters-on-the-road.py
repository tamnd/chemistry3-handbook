"""F6, Chapter 5, fig:tpo-letters. What went between the desks from 1771 to 1777. The twelve months from July 1774 are drawn wider than the other years."""

from _f6_05 import FULL, GREY, LAVOISIER, PRIESTLEY, SCHEELE, SOURCE, W, box, dot, figure, page, say, sheet, span, tint


@figure("f6-05-letters-on-the-road", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three rows for Uppsala, England and Paris. In Uppsala a dashed bar of notes from 1771 to 1773. In 1774 a book goes "
            "from Paris to Uppsala. On 30 September 1774 a letter goes from Uppsala to Paris. In October 1774 Priestley goes from "
            "England to Paris and tells of the gas. In March 1775 letters go to London. In 1777 the book of Scheele is printed.")
def letters_on_the_road(c):
    page(c, FULL, 3.0)
    rows = {"Uppsala": 5.9, "England": 4.0, "Paris": 2.1}
    colour = {"Uppsala": SCHEELE, "England": PRIESTLEY, "Paris": LAVOISIER}
    x0, step = 4.15, 0.6                                          # July 1774, and the width of one month
    month = lambda m: x0 + step * m                               # m months after 1 July 1774
    box(c, x0, 0.95, month(12), 6.75, tint(SOURCE, 0.95))
    for name, y in rows.items():
        say(c, 0.1, y, rf"\textbf{{{name}}}", pos="right", color=colour[name])
        c.segment((1.55, y), (W - 0.1, y), color=colour[name], width=1.0)
    y = rows["Uppsala"]
    span(c, 1.8, 3.35, y, GREY, h=0.3, known=False)
    say(c, 2.57, y + 0.45, "notes", color=GREY)
    say(c, 2.57, 0.6, "1771 to 1773", color=GREY)
    for x in (3.72, 11.68):
        for d in (-0.07, 0.07):
            c.segment((x + d - 0.07, 0.42), (x + d + 0.07, 0.78), color=GREY, width=0.9)
    for m, word in ((0, "July 1774"), (3, "Oct."), (6, "Jan. 1775"), (9, "April"), (12, "")):
        c.segment((month(m), 0.86), (month(m), 1.04), color=GREY, width=1.0)
        if word:
            say(c, month(m) + (0.45 if m == 0 else 0), 0.6, word, color=GREY)
    c.segment((x0, 0.95), (month(12), 0.95), color=GREY, width=1.0)
    ends = lambda m, a, b, n=0.7: ((month(m), rows[a] + (0.12 if rows[b] > rows[a] else -0.12)), (month(m + n), rows[b] + (-0.14 if rows[b] > rows[a] else 0.14)))
    a, b = ends(0.35, "Paris", "Uppsala")
    c.path([a, b], color=LAVOISIER, width=1.2, arrow="->", dash="dashed")
    say(c, month(0.2), 1.68, "his book, 1774", pos="right", color=LAVOISIER)
    a, b = ends(3.0, "Uppsala", "Paris", 0.9)
    dot(c, month(3.0), rows["Uppsala"], r=0.11)
    c.arrow(a, b, color=SCHEELE, width=1.6)
    say(c, month(3.0), 6.35, "letter, 30 September 1774", color=SCHEELE)
    a, b = ends(3.35, "England", "Paris", 1.2)
    dot(c, month(4.55), rows["Paris"], r=0.11)
    c.arrow((a[0] + 0.55, a[1]), (b[0] + 0.05, b[1]), color=PRIESTLEY, width=1.6)
    say(c, month(4.55) + 0.2, 1.68, "visit, October 1774", pos="right", color=PRIESTLEY)
    dot(c, month(8.5), rows["England"], r=0.11)
    sheet(c, month(8.5) - 0.28, 4.25, 0.56, 0.6, lines=3)
    say(c, month(8.5), 5.15, "letters, March 1775", color=PRIESTLEY)
    dot(c, month(9.9), rows["Paris"], r=0.11)
    say(c, month(9.9), 2.5, "paper, 27 April", color=LAVOISIER)
    y = rows["Uppsala"]
    c.circle((12.5, y), 0.11, n=24, color=SOURCE, fill="white", width=1.4)
    say(c, 12.55, y + 0.45, "book", color=SCHEELE)
    say(c, 12.5, 0.6, "1777", color=GREY)
