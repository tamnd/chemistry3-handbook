"""S14, Chapter 7, fig:rng-check-what-it-settles. Six sentences and two empty columns."""

from _s14 import page, table

from chb.figlib import FULL, figure

LINES = ("The ring is flat.", "Something goes to and fro too fast to see.", "The six sides are equally long.", "The electrons belong to these atoms, not to those.",
         "The six carbon atoms do not form a prism.", "It takes this much energy to open the ring.")


@figure("s14-07-check-what-it-settles", size=(FULL, 2.0), kind="drawing",
        alt="A table with six sentences and two empty columns, settled and open. The ring is flat. Something goes to and fro too fast to see. The six sides "
            "are equally long. The electrons belong to these atoms, not to those. The six carbon atoms do not form a prism. It takes this much "
            "energy to open the ring.")
def settles(c):
    page(c, FULL, 2.0)

    def left(words):
        return lambda c, x, y: c.text((x - 4.2, y), r"\strut " + words, pos="right", gap=0, size="small")

    low = table(c, 0.15, 4.95, (8.75, 2.2, 2.2), [(left(w), None, None) for w in LINES], heads=("Sentence", "settled", "open"), high=0.68)
    for x in (8.9, 11.1):
        c.segment((x, 4.95), (x, low), color="muted", width=0.5)
