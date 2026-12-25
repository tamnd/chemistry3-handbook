"""F6, Chapter 7, fig:krl-summary. From a density to the weight of an atom, in three steps."""

from _f6_07 import FULL, GREY, INK, INKS, SOURCE, TODAY, card, figure, page, say, tint, wall


@figure("f6-07-summary-karlsruhe", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Three cards with arrows. First: density against air, times 28.87, gives the weight of the molecule. Second: the analysis gives the share "
            "of each element. Third: the column of many gases gives the largest brick that fits. Under the third card three bars from "
            "one, two and three bricks. Under the first two cards the words one gas is enough, under the third one many gases are needed.")
def summary_karlsruhe(c):
    page(c, FULL, 2.5)
    heads = (("1  The molecule", ["density against air", "times 28.87"], SOURCE), ("2  The shares", ["the analysis says how much", "of each element is in it"], SOURCE),
             ("3  The atom", ["the largest brick", "that fits all shares"], TODAY))
    for k, (head, words, ink) in enumerate(heads):
        x0 = 0.05 + 4.6 * k
        card(c, x0, 0.95, x0 + 4.1, 6.25, ink)
        say(c, x0 + 2.05, 5.75, rf"\textbf{{{head}}}", size="normalsize", color=ink)
        say(c, x0 + 2.05, 4.9, words, lead=0.5)
        if k < 2:
            c.arrow((x0 + 4.15, 3.6), (x0 + 4.55, 3.6), color=INK, width=1.8)
    say(c, 2.1, 3.3, "0.62", color=SOURCE, size="normalsize")
    c.arrow((2.1, 3.0), (2.1, 2.3), color=GREY, width=1.2)
    say(c, 2.1, 1.95, "18", color=INK, size="Large")
    say(c, 2.1, 1.35, "steam", color=GREY)
    for a, v, e, words in ((4.95, 16, "O", "16 oxygen"), (4.95 + 16 * 0.17, 2, "H", "2")):
        c.polygon([(a, 2.5), (a + v * 0.17, 2.5), (a + v * 0.17, 3.2), (a, 3.2)], color=INKS[e], fill=tint(INKS[e], 0.62), width=1.1)
        say(c, a + v * 0.085, 2.85 if e == "O" else 3.45, words)
    say(c, 6.7, 1.85, "hydrogen and oxygen", color=GREY)
    say(c, 6.7, 1.35, "in one molecule of steam", color=GREY)
    for k, (name, v) in enumerate((("water", 16), ("carbon dioxide", 32), ("acetic anhydride", 48))):
        y = 3.75 - 0.85 * k
        end = wall(c, 9.5, y, 0.062, v, 16, "O", h=0.36)
        say(c, 9.5, y - 0.4, name, pos="right", color=GREY)
        say(c, end + 0.12, y, str(v), pos="right", color=SOURCE)
    assert round(0.62 * 28.87) == 18
    say(c, 4.4, 0.45, "one gas is enough", color=SOURCE)
    say(c, 11.3, 0.45, "many gases are needed", color=TODAY)
