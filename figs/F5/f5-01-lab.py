"""F5, Chapter 1, the lab on paper: a strip, a sheet with a slit, saucers for the lists, and a table that is filled in."""

from _f5_01 import CHOSEN, FINE, PAPER, RAW, STRUT, card, lines, page, steps, strip, tint, words_of

from chb.figlib import FILL, FULL, figure, table


def saucer(c, x, y, words, r=1.25, color=RAW):
    """A saucer from above with a slip of paper in it."""
    c.circle((x, y), r, color=color, width=1.3, fill=tint(color, 0.9), layer=FILL)
    c.circle((x, y), 0.72 * r, color=color, width=0.7)
    c.polygon([(x - 0.62, y - 0.27), (x + 0.62, y - 0.27), (x + 0.62, y + 0.27), (x - 0.62, y + 0.27)], fill="white", color="ink", width=0.8)
    c.label((x, y), words, pos="center", size=FINE)


@figure("f5-01-lab-cards", size=(FULL, 2.35), kind="drawing",
        alt="Things for the lab on a table. Left a paper strip with the characters of a formula, pulled through a slit in a sheet, so that one character is seen, an H. In the middle two saucers with slips of paper: Al 1 in the lower one, O 1 in the upper "
            "one. Right a card with the word rules and six lines, and a pencil.")
def cards(c):
    page(c, FULL, 2.35)
    c.polygon([(0.05, 3.3), (5.2, 3.3), (5.2, 4.2), (0.05, 4.2)], fill="#FFFDF5", color="ink", width=0.8)
    card(c, 0.75, 2.4, 4.5, 5.1, fill="#DDE3EA", width=1.0)
    c.polygon([(2.15, 3.2), (3.1, 3.2), (3.1, 4.3), (2.15, 4.3)], fill="#FFFDF5", color=CHOSEN, width=1.8)
    strip(c, 2.27, 3.38, "H", w=0.72, h=0.74)
    c.text((2.62, 1.75), STRUT + "sheet with a slit,")
    c.text((2.62, 1.25), STRUT + "and the strip under it")
    saucer(c, 6.55, 3.55, words_of({"Al": 1}))
    saucer(c, 8.2, 4.1, words_of({"O": 1}), color=CHOSEN)
    c.text((7.35, 1.75), STRUT + "saucers, one for")
    c.text((7.35, 1.25), STRUT + "each open list")
    card(c, 10.0, 2.3, 12.6, 5.4, fill="white", color="ink", r=0.08)
    c.text((11.3, 5.0), STRUT + r"\textbf{rules}")
    for k in range(6):
        y = 4.55 - 0.38 * k
        c.text((10.3, y), STRUT + str(k + 1), size=FINE)
        c.segment((10.55, y - 0.02), (12.35 - 0.25 * (k % 3), y - 0.02), color="muted", width=1.6)
    c.polygon([(12.85, 2.6), (13.1, 2.6), (13.1, 4.8), (12.85, 4.8)], fill="#F5C518", color="ink", width=0.8)
    c.polygon([(12.85, 2.6), (13.1, 2.6), (12.975, 2.15)], fill=PAPER, color="ink", width=0.8)
    c.text((11.45, 1.5), STRUT + "six rules, a pencil")
    lines(c, 6.73, 0.4, ["No screen, no substance: paper, saucers and two people."], pos="center", color=RAW)


@figure("f5-01-lab-parser-table", size=(FULL, 2.15), kind="drawing",
        alt="A filled table for Al(OH)3. Step 1, Al: rules 2, 3 and 4, the lower list has Al 1. Step 2, opening bracket: rule 5, a new empty list. Step 3, O: rules 2, 3 and 4, top list O 1. Step 4, H: rules 2, 3 and 4, top list O 1 H 1. Step 5, closing bracket with 3: rules 3 and 6, one "
            "list with Al 1, O 3, H 3.")
def filled(c):
    page(c, FULL, 2.15)
    got = steps("Al(OH)3")
    assert got[-1][1] == [{"Al": 1, "O": 3, "H": 3}]
    rule = {"Al": "2, 3, 4", "(": "5", "O": "2, 3, 4", "H": "2, 3, 4", ")3": "3, 6"}
    rows = [[str(k), rf"\texttt{{{read}}}", rule[read], f"${words_of(lists[0])}$", (f"${words_of(lists[1])}$" if lists[1] else "empty") if len(lists) > 1 else ""]
            for k, (read, lists) in enumerate(got) if k]
    t = table.Table(c, rows, head=["step", "read", "rule", "list below", "list on top"], widths=[1.3, 1.6, 1.3, 4.3, 4.0], height=0.76, at=(0.45, 5.0))
    t.tint(row=4, col=3)
