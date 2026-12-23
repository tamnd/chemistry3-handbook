"""P4, Chapter 4, fig:ste-laws-kill. Three sieves: the sum, the law, the hidden substance."""

from _p4_04 import BACK, FORWARD, FULL, HIDDEN, page, tint

from chb.figlib import figure

START = ("a", "b", "c", "d", "e", "f", "g")
STOPS = ({"b", "f"}, {"a", "e"}, {"d"})                # which list stays on which sieve, an example
assert set(START) - set().union(*STOPS) == {"c", "g"}


@figure("p4-04-laws-kill", size=(FULL, 2.75), kind="story",
        alt="Seven cards with the letters a to g fall on three sieves. The first sieve, does it add up, holds back b and f. The second, does it give the measured law, holds back a and e. The third, is the hidden substance found, holds back d. The cards c and g "
            "come out under the last sieve: alive, not certain.")
def sieves(c):
    page(c, FULL, 2.75)
    alive = list(START)

    def tile(n, y, dead=False):
        x = 0.75 + 0.95 * START.index(n)
        c.rounded_rect(x - 0.32, y - 0.24, x + 0.32, y + 0.24, 0.07, color=BACK if dead else FORWARD, width=0.8, fill=tint(BACK if dead else FORWARD, 0.88))
        c.text((x, y), n, pos="center", tick=True)
        if dead:
            c.segment((x - 0.3, y - 0.22), (x + 0.3, y + 0.22), color=BACK, width=1.0)
    c.text((7.5, 6.55), "seven lists that somebody thought of", pos="right", gap=0, color="muted")
    for n in alive:
        tile(n, 6.55)
    for k, (stop, words, more) in enumerate(zip(STOPS, ("Do the steps add up?", "Do they give the measured law?", "Is the hidden substance there?"),
                                                ("paper", "experiment 1", "experiment 2"), strict=True)):
        y = 5.0 - 1.65 * k
        for n in alive:
            x = 0.75 + 0.95 * START.index(n)
            c.arrow((x, y + 1.25), (x, y + 0.62), color="muted", width=0.7)
        for n in sorted(stop):
            tile(n, y + 0.33, True)
        alive = [n for n in alive if n not in stop]
        for i in range(24):
            c.segment((0.15 + 0.29 * i, y), (0.32 + 0.29 * i, y), color=HIDDEN if k == 2 else "ink", width=2.0)
        c.text((7.5, y + 0.2), words, pos="right", gap=0, color=HIDDEN if k == 2 else "ink")
        c.text((7.5, y - 0.25), more, pos="right", gap=0, color="muted")
    for n in alive:
        x = 0.75 + 0.95 * START.index(n)
        c.arrow((x, 1.55), (x, 0.8), color=FORWARD, width=1.0)
        tile(n, 0.45)
    c.text((7.5, 0.45), "alive, and not certain", pos="right", gap=0, color=FORWARD)
