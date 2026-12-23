"""S13, Chapter 5, fig:fla-ladder-of-hydrogen. The steps of the hydrogen atom, to scale, and its upper part four times as high
with the four drops to step 2 that make the lines an eye can see. Steps from the energies in kramida2024."""

from _s13 import page
from _s13_05 import HYDROGEN, SEEN, step
from _s13_lines import colour

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-ladder-of-hydrogen", size=(FULL, 3.3), kind="energy-profile",
        alt="On the left the ladder of hydrogen to scale: step 1 at minus 13.6 electronvolts, step 2 at minus 3.40, and the steps 3 to 6 crowded near zero. On the right the upper part four times as high, "
            "with steps 2 to 6 and four arrows that all end on step 2: 656, 486, 434 and 410 nanometres.")
def ladder(c):
    page(c, FULL, 3.3)
    top, k = 7.35, 0.455
    left = lambda e: top + k * e
    for n, e in enumerate(HYDROGEN, 1):
        c.segment((1.9, left(e)), (3.9, left(e)), color="ink", width=1.5 if n < 3 else 0.9)
    c.segment((1.9, top), (3.9, top), color="muted", width=0.8, dash="dashed")
    for e, words in ((HYDROGEN[0], "step 1"), (HYDROGEN[1], "step 2")):
        c.text((1.78, left(e)), words, pos="left", gap=0, size="small")
    c.text((1.78, left(-0.95)), "steps 3 to 6", pos="left", gap=0, size="small")
    c.text((4.02, left(HYDROGEN[0])), "$-13.6$ eV", pos="right", gap=0, size="small")
    c.text((4.02, top), "0", pos="right", gap=0, size="small")
    # the upper part, four times as high
    z = 4 * 0.455
    right = lambda e: top + z * e * 0.98
    for y in (left(HYDROGEN[1]), top):
        c.segment((4.45, y), (6.2, right(HYDROGEN[1]) if y < top else top), color="muted", width=0.6, dash="dashed")
    c.segment((6.3, top), (11.0, top), color="muted", width=0.8, dash="dashed")
    names = {6: 0.14, 5: 0.0, 4: 0.0, 3: 0.0, 2: 0.0}
    for n in range(2, 7):
        e = HYDROGEN[n - 1]
        c.segment((6.3, right(e)), (11.0, right(e)), color="ink", width=1.5)
        c.text((11.1, right(e) + names[n]), rf"{n}: \enspace $-{abs(e):.2f}$ eV", pos="right", gap=0, size="small")
    for j, n in enumerate((3, 4, 5, 6)):
        x = 6.95 + 1.13 * j
        c.arrow((x, right(HYDROGEN[n - 1])), (x, right(HYDROGEN[1]) + 0.04), color=colour(SEEN[n]), width=2.2)
        c.text((x, right(HYDROGEN[1]) - 0.28), f"{SEEN[n]} nm", gap=0, size="small")
    c.text((2.9, 0.5), "to scale", gap=0)
    c.text((8.65, 0.5 if right(-3.4) > 1.6 else 0.3), "the upper part, larger", gap=0)
