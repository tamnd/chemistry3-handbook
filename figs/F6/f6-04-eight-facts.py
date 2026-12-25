"""F6, Chapter 4, fig:phg-eight-facts. The eight facts of the lecture, what phlogiston does in each, and where it is afterwards."""

from _f6_04 import FULL, SOURCE, W, figure, grid, page

FACTS = (("log", "a log leaves little ash", "It goes up the chimney.", "gone with the smoke"),
         ("charcoal", "charcoal leaves almost nothing", "It is nearly the whole of it.", "all gone"),
         ("candle", "a candle under a glass goes out", "The air can take no more of it.", "no room left"),
         ("mouse", "a mouse under a glass dies", "Breath brings it into the air.", "no room left"),
         ("mint", "mint mends the air", "The plant takes it out.", "room again"),
         ("calx", "a metal becomes a calx", "The metal gives it away.", "gone into the air"),
         ("ore", "charcoal makes metal again", "The charcoal gives it back.", "back in the metal"),
         ("sulfur", "sulfur burns and comes back", "It goes out, and it comes in.", "out and in"))
assert len(FACTS) == 8


@figure("f6-04-eight-facts", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A table with eight rows and three columns: the fact, what phlogiston does, and the short answer. A log leaves little "
            "ash: gone with the smoke. Charcoal: all gone. A candle and a mouse under a glass: no room left. Mint: room again. A "
            "metal: gone into the air. Charcoal with a calx: back in the metal. Sulfur: out and in.")
def eight_facts(c):
    page(c, FULL, 3.35)
    grid(c, (0.1, 0.8, 5.75, 10.05, W - 0.1), [8.35 - 0.9 * k for k in range(10)],
         [(str(k), fact, does, short) for k, (_, fact, does, short) in enumerate(FACTS, 1)],
         head=("", "The fact", "What phlogiston does", "In short"), colours={0: SOURCE, 3: SOURCE})
