"""P5, Chapter 11, fig:pes-job. What an electron did for the bond, and which row of lines it leaves."""

from _p5 import GREY, LOST, STRUT, page, tint
from _p5_11 import share

from chb.figlib import FULL, figure

X = (0.05, 3.35, 6.5, 9.95, 13.4)
HEAD = ("The electron", "Without it", "You see", "In nitrogen")
ROWS = ((("held the atoms", "together"), ("the bond", "gets longer"), (1.32, 0.36), ("second band", "109.8 to 117.5 pm", "steps 289 to 232 meV")),
        (("did little", "for the length"), ("little", "happens"), (0.08, 0.45), ("first band", "109.8 to 111.6 pm", "steps 289 to 270 meV")),
        (("worked against", "the bond"), ("the bond", "gets shorter"), (0.14, 0.5), ("third band", "109.8 to 107.4 pm", "steps 289 to 294 meV")))


@figure("p5-11-row-tells-the-job", size=(FULL, 2.7), kind="drawing",
        alt="A table with three rows. An electron that held the atoms together: the bond gets longer, and a long row of lines appears. One that did little for the "
            "length: little happens, and one line is tall. One that worked against the bond: the bond gets shorter, a short row with wider steps.")
def job(c):
    page(c, FULL, 2.7)
    c.rounded_rect(X[0], 6.05, X[4], 6.75, 0.08, color=GREY, width=0.5, fill=tint(GREY, 0.85))
    for a, b, words in zip(X, X[1:], HEAD, strict=False):
        c.text(((a + b) / 2, 6.4), STRUT + words)
    for k, (did, happens, (mean, step), numbers) in enumerate(ROWS):
        y = 5.05 - 1.98 * k
        c.segment((X[0], y - 0.98), (X[4], y - 0.98), color=GREY, width=0.6)
        for i, words in enumerate((did, happens)):
            for n, t in enumerate(words):
                c.text(((X[i] + X[i + 1]) / 2, y + 0.24 - 0.48 * n), STRUT + t)
        x0 = 7.0 if k == 0 else 7.6
        c.segment((X[2] + 0.2, y - 0.75), (X[3] - 0.2, y - 0.75), width=0.9)
        s = [share(mean, v) for v in range(6)]
        for v, h in enumerate(s):
            if h > 0.02:
                c.segment((x0 + step * 1.15 * v, y - 0.75), (x0 + step * 1.15 * v, y - 0.75 + 1.4 * h / max(s)), color=LOST, width=2.0)
        for n, t in enumerate(numbers):
            c.text(((X[3] + X[4]) / 2, y + 0.5 - 0.5 * n), STRUT + t, color="ink" if n == 0 else "mutedtext")
