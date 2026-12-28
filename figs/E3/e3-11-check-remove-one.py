"""E3, Chapter 11, fig:hur-check-remove. The hurdles of an invented product before and after a change."""

from _e3_11 import ACID, COLD, FULL, INK, SMOKE, SUGAR, figure, hurdle, lines, page, words


@figure("e3-11-check-remove-one", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two rows with four hurdles each. Before: water activity 0.91, pH 4.8, a preservative, 5 degrees Celsius. After: water activity "
            "0.96, drawn as a broken grey hurdle, and the other three as before. An invented product.")
def remove(c):
    page(c, FULL, 2.95)
    for y, name, wet in ((4.75, "before", "0.91"), (1.2, "after", "0.96")):
        c.segment((1.9, y), (13.2, y), color=INK, width=1.6)
        words(c, 0.3, y + 0.7, rf"\textbf{{{name}}}", pos="right")
        for k, (a, b, h, color) in enumerate((("water activity", wet, 1.6, SUGAR), ("pH", "4.8", 1.3, ACID), ("a preservative", "same amount", 1.0, SMOKE), ("cold", "5 °C", 1.3, COLD))):
            x = 3.2 + 2.95 * k
            hurdle(c, x, y, h, 1.2, color, gone=(name == "after" and k == 0))
            lines(c, x, y - 0.6, [a, b])
    words(c, 13.3, 7.2, "invented", pos="left", color="mutedtext")
