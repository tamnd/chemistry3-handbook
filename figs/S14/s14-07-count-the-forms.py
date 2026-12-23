"""S14, Chapter 7, fig:rng-count-the-forms. All five places for the second of two equal marks."""

from _s14 import page
from _s14_07 import FORM, ring, same

from chb.figlib import FULL, figure, tint

WORDS = {2: ("ortho", "neighbours"), 3: ("meta", "one between"), 4: ("para", "across"), 5: ("meta", "one between"), 6: ("ortho", "neighbours")}
for a in WORDS:
    for b in WORDS:
        assert same({1: 0, a: 0}, {1: 0, b: 0}) == (WORDS[a] == WORDS[b])


@figure("s14-07-count-the-forms", size=(FULL, 1.55), kind="drawing",
        alt="Five rings of six with the first mark at the top. The second mark stands at place 2, 3, 4, 5 and 6. The frames of 2 and 6 have one colour "
            "and the word neighbours, those of 3 and 5 have a second colour and the words one between, and the frame of 4 has a third colour "
            "and the word across.")
def forms(c):
    page(c, FULL, 1.55)
    for k, (place, (form, word)) in enumerate(WORDS.items()):
        x = 1.38 + 2.675 * k
        c.rounded_rect(x - 1.25, 0.1, x + 1.25, 3.85, 0.15, color=FORM[form], width=2.0, fill=tint(FORM[form], 0.94))
        ring(c, (x, 2.3), 0.8, marks={1: "dark", place: "dark"}, numbers=True)
        c.text((x, 0.5), word, size="small", color=FORM[form])
