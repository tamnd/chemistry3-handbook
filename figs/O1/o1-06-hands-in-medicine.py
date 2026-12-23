"""O1, Chapter 6, fig:mir-medicine. Four medicines that are sold as a pair and as one hand, with the four neighbours of the centre."""

from _o1_06 import CENTRE, ONE, broad, grey, named, page, star, tint, words

from chb.figlib import FULL, figure

CARDS = [("omeprazole", "esomeprazole", "S", "S", ("O", "two rings", ":", r"$\mathrm{CH_2}$ and ring")),
         ("citalopram", "escitalopram", "S", "C", ("ring, F", "chain with N", "O", "second ring")),
         ("cetirizine", "levocetirizine", "R", "C", ("ring", "ring, Cl", "H", "N")),
         ("albuterol", "levalbuterol", "R", "C", ("OH", "ring", "H", r"$\mathrm{CH_2}$ and N"))]


@figure("o1-06-hands-in-medicine", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four cards. Omeprazole and esomeprazole, S, with a sulfur atom as the centre and an electron pair at the fourth place. Citalopram and "
            "escitalopram, S. Cetirizine and levocetirizine, R. Albuterol and levalbuterol, R. In the last three the centre is a carbon atom.")
def cards(c):
    page(c, FULL, 2.6)
    for k, (pair, one, hand, atom, (up, left, down, right)) in enumerate(CARDS):
        x, y = 1.69 + 3.36 * k, 1.65
        c.rounded_rect(x - 1.6, 0.1, x + 1.6, 6.5, 0.12, fill=tint(ONE, 0.93), color="light", width=0.8, layer=0)
        words(c, x, 6.1, pair)
        grey(c, x, 5.65, "both hands")
        broad(c, (x, 5.3), (x, 4.6), 0.24)
        words(c, x, 4.25, one, ONE)
        words(c, x, 3.78, "only " + named(hand), ONE)
        for dx, dy in ((0, 0.62), (0, -0.62), (-0.5, 0), (0.5, 0)):
            if down == ":" and dy < 0:
                for s in (-0.07, 0.07):
                    c.circle((x + s, y - 0.34), 0.04, n=16, fill="ink", color=None)
                continue
            c.segment((x + 0.33 * dx, y + 0.33 * dy), (x + dx, y + dy), color="ink", width=1.2)
        c.text((x, y), atom, color=CENTRE)
        star(c, (x, y), 0.24)
        words(c, x, y + 0.9, up)
        words(c, x, y - 0.92, "electron pair" if down == ":" else down)
        for text, s in ((left, -1), (right, 1)):
            parts = text.split(" and ") if " and " in text else text.split(", ") if ", " in text else text.split(" ", 1)
            for j, t in enumerate(parts):
                words(c, x + s * (0.7 if text == "N" else 1.02), y + (0.2 * (len(parts) - 1) - 0.4 * j), r"\small " + t)
