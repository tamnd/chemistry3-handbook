"""F6, Chapter 6, fig:atw-volumes. Five results of the paper of 1809; each square is 100 parts by volume."""

from _f6_06 import ATOM, FULL, GREY, INK, STONE, W, box, figure, page, say, tint


A, B = "#6D3FA0", "#0B7285"
LINES = ((1, "muriatic acid", A, 1, "ammonia", B, 0, "a solid salt"), (1, "nitrogen", ATOM["N"], 1, "oxygen", ATOM["O"], 2, "nitrous gas"),
         (2, "hydrogen", ATOM["H"], 1, "oxygen", ATOM["O"], 2, "steam"), (2, "carbonic oxide", ATOM["C"], 1, "oxygen", ATOM["O"], 2, "carbonic acid"),
         (1, "nitrogen", ATOM["N"], 3, "hydrogen", ATOM["H"], 2, "ammonia"))


def squares(c, x, y, n, colour, words):
    for k in range(n):
        box(c, x + 0.78 * k, y - 0.34, x + 0.78 * k + 0.7, y + 0.36, tint(colour, 0.6), colour, 1.0)
    say(c, x, y - 0.6, words, pos="right", color=INK)


@figure("f6-06-volumes-of-gay-lussac", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Five lines with squares of 100 parts by volume. Muriatic acid 1 and ammonia 1 give a solid salt. Nitrogen 1 and oxygen "
            "1 give nitrous gas 2. Hydrogen 2 and oxygen 1 give steam 2. Carbonic oxide 2 and oxygen 1 give carbonic acid 2. "
            "Nitrogen 1 and hydrogen 3 give ammonia 2.")
def volumes_of_gay_lussac(c):
    page(c, FULL, 3.3)
    for k, (n, name, ink, m, other, ink2, p, product) in enumerate(LINES):
        y = 7.8 - 1.62 * k
        squares(c, 0.3, y, n, ink, name)
        say(c, 3.45, y, "+", size="large")
        squares(c, 4.4, y, m, ink2, other)
        c.arrow((7.6, y), (8.5, y), color=INK, width=1.7)
        if p:
            squares(c, 9.4, y, p, B if product == "ammonia" else "#8A5A00", product)
        else:
            c.polygon([(9.4, y - 0.34), (10.9, y - 0.34), (10.5, y + 0.05), (10.1, y + 0.16), (9.7, y)], color=STONE, fill=tint(STONE, 0.5), width=0.9)
            say(c, 9.4, y - 0.6, product, pos="right")
        say(c, W - 0.2, y, f"{n} to {m}", pos="left", color=GREY)
