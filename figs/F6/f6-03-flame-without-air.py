"""F6, Chapter 3, fig:scp-flame. Three states of a flame under a glass, with the words of 1672. No fuel and no lamp is drawn."""

from _f6_03 import FULL, GLASS, GREY, W, arrow, canvas, figure, flames, say, smooth

STATES = (("air taken away", ["The flame", "goes out."], 0), ("a little air let in", [r"``divers little", r"flashes''"], 2), ("air taken away again", ["The flashes", "are gone."], 0))


@figure("f6-03-flame-without-air", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Three glass bells in a row. In the first the air is taken away and the flame goes out. In the second a little air is let in, and divers little flashes are seen. In the third the air is taken away again and the flashes are gone.")
def bells(c):
    canvas(c, FULL, 2.15)
    for k, (title, words, n) in enumerate(STATES):
        x = 2.25 + 4.48 * k
        dome = smooth([(x - 1.25, 1.75), (x - 1.25, 3.2), (x - 0.85, 4.2), (x, 4.55), (x + 0.85, 4.2), (x + 1.25, 3.2), (x + 1.25, 1.75)])
        c.path(dome, color=GLASS, width=1.6)
        c.segment((x - 1.5, 1.75), (x + 1.5, 1.75), color=GLASS, width=2.2)
        say(c, x, 5.05, r"\textbf{" + title + "}")
        for j in range(n):
            flames(c, x - 0.6 + 0.7 * j, x - 0.15 + 0.7 * j, 2.6 + 0.5 * (j % 2), 0.55, 1)
        if n == 0:
            c.path(smooth([(x, 2.3), (x + 0.15, 2.6), (x - 0.12, 2.95), (x + 0.1, 3.3)]), color=GREY, width=1.0)
        say(c, x, 1.15, words)
        if k:
            arrow(c, (x - 2.75, 3.0), (x - 1.75, 3.0))
    say(c, W / 2, 0.2, "after the report of Boyle, 1672", color=GREY)
