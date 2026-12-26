"""O3, Chapter 6: summary what each number asks."""

from _o3_06 import GREY, IN, PASS, RULED_OUT, frame, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-summary-what-each-number-asks", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table with three rows. You change the temperature, read the slope and the height of the line of Eyring, get enthalpy and entropy, and the two errors go together. You change the pressure, read the slope of ln k, get the volume "
            "of activation, and the solvent counts too. You change one group, read which bond is ahead, get the place of the pass, and across the road the rule turns round.")
def summary_what_each_number_asks(c):
    page(c, FULL, 2.7)
    x = [0.2, 2.95, 6.25, 9.55, 13.4]
    heads = ["you change", "you read", "it says", "people forget"]
    rows = [(["the", "temperature"], ["slope and height of", "$\\ln(k/T)$ against $1/T$"], ["$\\Delta H^\\ddagger$ and $\\Delta S^\\ddagger$:", "wall and freedom"], ["the two errors", "go together"], RULED_OUT),
            (["the pressure"], ["slope of $\\ln k$", "against $p$"], ["$\\Delta V^\\ddagger$:", "smaller or larger"], ["the solvent has", "a volume too"], IN),
            (["one group in", "the molecule"], ["which bond", "is ahead"], ["the place of the pass", "on the map"], ["along and across", "are opposite"], PASS)]
    for i, h in enumerate(heads):
        words(c, (x[i] + x[i + 1]) / 2, 6.35, h, "mutedtext" if i < 3 else "ink")
    c.segment((0.2, 6.0), (13.4, 6.0), color="ink", width=0.9)
    for k, (*cells, colour) in enumerate(rows):
        y = 5.0 - 1.95 * k
        frame(c, x[0], y - 0.75, x[1] - 0.25, y + 0.75, colour, 0.9)
        frame(c, x[3] + 0.1, y - 0.75, x[4], y + 0.75, GREY, 0.93, dash="dashed")
        for i, cell in enumerate(cells):
            lines(c, (x[i] + x[i + 1]) / 2 - (0.12 if i == 0 else 0), y, cell)
        if k < 2:
            c.segment((0.2, y - 0.97), (13.4, y - 0.97), color=tint(GREY, 0.6), width=0.5)
