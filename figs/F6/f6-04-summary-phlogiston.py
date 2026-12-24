"""F6, Chapter 4, fig:phg-summary. One nail in two languages, and the balance that sees the direction of the arrow."""

from _f6_04 import FULL, GREY, INK, METAL, OXYGEN, SOURCE, balance, box, figure, gain, page, say, tint


def nail(c, x, y, colour, s=1.0):
    """A nail that lies, with its head at x."""
    c.polygon([(x, y - 0.22 * s), (x + 0.12 * s, y - 0.22 * s), (x + 0.12 * s, y + 0.22 * s), (x, y + 0.22 * s)], color=colour, fill=tint(colour, 0.35), width=1.0)
    c.polygon([(x + 0.12 * s, y - 0.09 * s), (x + 1.75 * s, y - 0.09 * s), (x + 2.05 * s, y), (x + 1.75 * s, y + 0.09 * s), (x + 0.12 * s, y + 0.09 * s)], color=colour, fill=tint(colour, 0.35), width=1.0)


@figure("f6-04-summary-phlogiston", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two rows with a nail at the left and a rusty nail at the right. In the upper row, the language of phlogiston, an arrow "
            "leaves the nail to the air, and the words are: it should become lighter. In the lower row, the language of oxygen, an "
            "arrow comes from the air to the nail, and the words are: it should become heavier. At the right a balance with the "
            "rusty nail on the lower pan: plus 0.43 g for each gram of iron.")
def summary_phlogiston(c):
    page(c, FULL, 2.7)
    for y, name, thing, away, words, colour in ((5.0, "phlogiston", "phlogiston", True, "should be lighter", GREY), (1.7, "oxygen", "oxygen", False, "should be heavier", OXYGEN)):
        box(c, 0.1, y - 1.5, 8.7, y + 1.65, tint(colour, 0.94), None)
        nail(c, 0.7, y - 0.3, METAL)
        c.arrow((2.9, y - 0.25), (4.7, y - 0.25), color=INK, width=1.8)
        nail(c, 5.1, y - 0.3, "#9A4B1E")
        a, b = (3.8, y), (3.8, y + 0.95)
        c.arrow(*((a, b) if away else (b, a)), color=colour, width=2.0)
        say(c, 4.05, y + 0.75, f"{thing} {'goes to' if away else 'comes from'} the air", pos="right", color=colour)
        say(c, 6.1, y - 1.05, words, color=colour)
        say(c, 1.7, y - 1.05, "iron")
    a, b = balance(c, 11.1, 1.35, 1.45, tip=-0.2, h=3.5)
    nail(c, a[0] - 0.42, a[1] + 0.1, METAL, 0.4)
    nail(c, b[0] - 0.42, b[1] + 0.1, "#9A4B1E", 0.4)
    say(c, 11.1, 6.05, r"\textbf{the witness}", size="normalsize")
    say(c, 11.1, 0.75, ["1.00 g of iron becomes", f"{1 + gain('Fe', 2, 3) / 100:.2f} g of red oxide"], color=SOURCE)
