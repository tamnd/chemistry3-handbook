"""F2, Chapter 5, fig:mak-can-be-weighed. Dry sodium chloride on a balance, and sodium hydroxide that takes up water and carbon dioxide while it stands there."""

from _f2_05 import GOOD, PUSH, SALT, WATER, scale, tint

from chb.figlib import FULL, figure


def pan(c, words, colour, name):
    top = scale(c, 0, 0, words, w=6.4, h=1.7, colour=colour)
    c.path([(-1.9, top + 0.75), (-1.4, top), (1.4, top), (1.9, top + 0.75)], width=1.0)
    c.text((0, -0.3), name, pos="below")
    return top


@figure("f2-05-can-be-weighed", size=(FULL, 2.6), panels=2, kind="drawing",
        alt="Two balances. On the left a heap of sodium chloride, the display shows 1.6484 grams and it stays. On the right pellets of sodium hydroxide with a wet skin; arrows for water "
            "and for carbon dioxide go into them from the air, and the display climbs from 4.00 to 4.03 and 4.07 grams.")
def weighed(a, b):
    for c, cap in ((a, "a number that stays"), (b, "a number that climbs")):
        c.view(-7.0, 7.0, -1.6, 7.6)
        c.caption = cap
    top = pan(a, "1.6484 g", GOOD, "sodium chloride, dry")
    a.path([(-1.15, top + 0.05), (-0.7, top + 0.5), (-0.2, top + 0.72), (0.25, top + 0.7), (0.75, top + 0.45), (1.15, top + 0.05)], closed=True, fill=tint(SALT, 0.5), color=SALT, width=0.6)
    a.path([(4.3, 1.0), (4.8, 0.35), (5.8, 2.2)], color=GOOD, width=2.0)
    top = pan(b, "4.07 g", PUSH, "sodium hydroxide")
    b.text((4.0, 1.75), "4.00", pos="right", color="muted", size="footnotesize")
    b.text((4.0, 1.05), "4.03", pos="right", color="muted", size="footnotesize")
    b.text((4.0, 0.35), "4.07", pos="right", color=PUSH, size="footnotesize")
    for x, z in ((-0.8, 0.25), (-0.1, 0.25), (0.6, 0.25), (-0.45, 0.78), (0.28, 0.78)):
        b.circle((x, top + z), 0.36, fill=tint(WATER, 0.7), color=WATER, width=0.7)
        b.circle((x, top + z), 0.25, fill="white", color="ink", width=0.6)
    b.path([(-4.0, 6.4), (-1.0, top + 1.3)], color=WATER, width=1.3, arrow="->")
    b.text((-4.1, 6.5), "water", pos="above", color=WATER, gap=0)
    b.path([(4.0, 6.4), (0.9, top + 1.3)], color=PUSH, width=1.3, arrow="->")
    b.text((4.1, 6.5), "carbon dioxide", pos="above", color=PUSH, gap=0)
