"""O2, Chapter 5, fig:acy-fruit. Photographs: two pears on the tree, and pineapples for sale."""
from _o2_05 import page, words

from chb.figlib import FULL, figure, photo

H = 2.85


@figure("o2-05-pear-and-pineapple", size=(FULL, H), aspect="auto", kind="photograph",
        alt="Two photographs side by side. Left: two yellow and red pears with drops of water on a tree. Right: "
            "pineapples with grey green leaves for sale.")
def pear_and_pineapple(c):
    page(c, FULL, H)
    w, gap, top = 6.5, 0.4, H * 2.54 - 0.05
    p = photo.show(c, photo.read("photos/pears-usda"), w, at=(0.03, top), bar=False, credit=False)
    photo.show(c, photo.read("photos/pineapple-2024"), w, at=(0.03 + w + gap, top), bar=False, credit=False)
    low = top - p.photo.height * p.k
    for i, t in enumerate(("pears: ethyl acetate, 3-methylbutyl acetate", "pineapples: ethyl butanoate")):
        words(c, 0.03 + i * (w + gap) + w / 2, low - 0.4, t)
