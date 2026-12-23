"""E1, Chapter 7, fig:bak-bread-cut-in-half. Three photographs: a baguette by Popo le Chien, a sponge cake by Achates, a crispbread by Pseudopanax."""

from _e1_07 import page

from chb.figlib import FULL, figure, photo

H = 1.55


@figure("e1-07-bread-cut-in-half", size=(FULL, H), kind="photograph",
        alt="Three photographs. The cut face of a baguette has large and small round holes. The crumb of a yellow sponge cake is fine and even, with holes that one hardly sees. "
            "The surface of a crispbread is brown and white, with flat holes that all lie in one direction.")
def bread_cut_in_half(c):
    page(c, FULL, H)
    for i, (name, words) in enumerate((("baguette-crumb", "baguette"), ("sponge-cake-crumb", "sponge cake"), ("crispbread-crumb", "crispbread"))):
        photo.show(c, photo.read(f"photos/{name}"), 4.3, at=(0.08 + 4.5 * i, 3.85), credit=False)
        c.text((2.23 + 4.5 * i, 0.4), words)
