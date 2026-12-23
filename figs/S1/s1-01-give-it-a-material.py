"""S1, Chapter 1, fig:cho-give-it-a-material. Six pots after hot tea. The moving figure shows one of them at a time."""

from _s1 import card, page
from _s1_01 import after_tea

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = ("chocolate", "paper", "wool", "ice", "pottery", "metal")


@figure("s1-01-give-it-a-material", size=(FULL, 3.0), kind="drawing",
        alt="Six teapots after hot tea was poured in. The chocolate pot is a flat heap. The paper pot has a hole. The wool pot drips. The ice pot is "
            "small and stands in a light brown puddle. The pottery pot and the metal pot, which has "
            "a wooden handle, look as they did before, and steam comes out.")
def give_it_a_material(c):
    page(c, FULL, 3.0)
    for k, m in enumerate(SIX):
        x, y = 0.1 + 4.48 * (k % 3), 3.85 - 3.78 * (k // 3)
        a = card(c, x, y, x + 4.3, y + 3.65, m, fill="#FFF6E3")
        after_tea(a.sub((0, 0.28 / a.s), 0.72 / a.s), m)
