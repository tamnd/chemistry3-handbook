"""O2, Chapter 4, fig:gri-deck. Twelve cards: five givers and seven partners.

The deck is closed. Left out: 2-methylbutan-2-ol, 3-methylpentan-3-ol, 3-ethylpentan-3-ol. Ask the safety reader before you add a giver or a partner.
"""

from _o2 import IN, OUT, page, tint
from _o2_04 import field, giver, say, sk

from chb.figlib import FULL, figure

H = 3.3
GIVERS = (("methylmagnesium-bromide", "1 carbon"), ("propylmagnesium-bromide", "3 carbons"), ("pentylmagnesium-bromide", "5 carbons"), ("mild hydride", "mild hydride"),
          ("2-hydroxyethylmagnesium-bromide", "?"))
PARTNERS = (("formaldehyde", "methanal"), ("ethanal", "ethanal"), ("butanal", "butanal"), ("hexanal", "hexanal"), ("acetone", "acetone"), ("nonan-4-one", "nonan-4-one"),
            ("4-hydroxybutan-2-one", "?"))


@figure("o2-04-deck-of-halves", size=(FULL, H), kind="drawing",
        alt="Twelve cards. Five givers in the upper row: the reagents with a methyl, a propyl and a pentyl group, a mild hydride, and a reagent with its own OH group and a question mark. Seven partners "
            "below: methanal, ethanal, butanal, hexanal, acetone, nonan-4-one, and 4-hydroxybutan-2-one with a question mark.")
def deck(c):
    page(c, FULL, H)
    say(c, 0.05, 8.15, "Givers", IN, "right")
    say(c, 0.05, 5.4, "Partners", OUT, "right")
    x = 0.05
    for (name, words), wide in zip(GIVERS, (2.2, 2.5, 3.2, 2.05, 2.9), strict=True):
        field(c, x, 5.75, x + wide, 7.8, IN, tint(IN, 0.94))
        giver(c, name, x + wide / 2, 6.95, 0.44)
        say(c, x + wide / 2, 6.08, words, IN if words != "?" else "ink")
        x += wide + 0.12
    for k, (name, words) in enumerate(PARTNERS):
        n = 4 if k < 4 else 3
        wide = 3.25 if n == 4 else 4.37
        x = 0.05 + (wide + 0.12) * (k if k < 4 else k - 4)
        y = 2.95 if k < 4 else 0.7
        field(c, x, y, x + wide, y + 2.1, OUT, tint(OUT, 0.94))
        sk(c, name, x + wide / 2, y + 1.25, 0.46)
        say(c, x + wide / 2, y + 0.3, words, OUT if words != "?" else "ink")
    say(c, 6.73, 0.3, "water comes in a second step", "mutedtext")
