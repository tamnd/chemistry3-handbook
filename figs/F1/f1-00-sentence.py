"""F1, Preface, fig:f1-sentence. The equation of a first-order reaction, read piece by piece as a sentence."""

from chb.figlib import FULL, figure

BLUE, GREEN, RED, BROWN = "#4C7391", "#0F6868", "#B3471B", "#8A5A12"
PIECES = [(r"\dfrac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t}", BLUE, 1.0, 1.35, ["how fast the", "concentration", "of A changes"]),
          ("=", "ink", 2.75, 2.75, ["is"]),
          ("-", RED, 3.75, 4.3, ["a loss:", "it falls"]),
          ("k", GREEN, 4.6, 6.35, ["the same", "share in", "each second"]),
          (r"[\mathrm{A}]", BROWN, 5.6, 8.75, ["of all the A that", "is still there"])]

ALT = ("The rate equation of a first-order reaction in large symbols. A thin line goes from each symbol down to its meaning in "
       "words: how fast the concentration of A changes, is, a loss, the same share in each second, of all the A that is still "
       "there. Read from left to right, the words are one sentence.")


@figure("f1-00-sentence", size=(FULL, 1.75), aspect="auto", kind="drawing", alt=ALT)
def sentence(c):
    for symbol, color, x, below, words in PIECES:
        x = x + 1.6
        c.label((x, 3.0), symbol, pos="center", color=color, size="LARGE", gap=0)
        c.segment((x, 2.25 if len(symbol) > 20 else 2.6), (below, 1.55), color="muted", width=0.5)
        for k, line in enumerate(words):
            c.text((below, 1.2 - 0.5 * k), line, color=color)
    c.view(-0.1, 10.3, -0.2, 3.75)
