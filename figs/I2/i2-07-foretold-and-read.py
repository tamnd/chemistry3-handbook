"""I2, Chapter 7, fig:hmp-compare. The humps read from the line beside those foretold from the colours."""

from _i2_07 import FIVE, GREY, HUE, bar, foretold, frame, hump, page, say
from chb.figlib import FULL, figure


@figure("i2-07-foretold-and-read", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five pairs of bars in kJ/mol, foretold from the gap and read from the pencil line: chromium 100 and 111, iron 50 and 62, cobalt 89 and 81, nickel 122 and 126, copper 89 and 92.")
def foretold_and_read(c):
    page(c, FULL, 2.7)
    g = frame(c, (0, 5), (0, 150), (1.5, 1.2, 13.2, 5.9))
    g.axes("", "", xticks=(), yticks=(0, 50, 100, 150), over=0.0, grid=False)
    for k, metal in enumerate(FIVE):
        x = g(k + 0.5, 0)[0]
        for a, value, light in ((x - 0.68, foretold(metal), 0.8), (x + 0.04, hump(metal), 0.0)):
            y = g(0, value)[1]
            bar(c, a, a + 0.64, 1.2, y, HUE[metal], light)
            say(c, a + 0.32, y + 0.27, f"{value:.0f}", bold=not light)
        say(c, x, 0.8, metal, bold=True, hue=HUE[metal])
    bar(c, 5.3, 5.7, 6.2, 6.5, GREY, 0.8)
    say(c, 5.85, 6.35, "foretold from the first band", pos="right")
    bar(c, 10.3, 10.7, 6.2, 6.5, GREY)
    say(c, 10.85, 6.35, "read from the line", pos="right")
    say(c, 0.1, 6.35, "kJ/mol", pos="right", hue="muted")
