"""S14, Chapter 3, fig:brg-father-and-son. The two Braggs in the year of their Nobel Prize."""

from _s14_03 import STRUT

from chb.figlib import figure, photo


@figure("s14-03-father-and-son", size=(4.0, 2.75), kind="photograph",
        alt="Two old portraits in black and white. On the left a man of about fifty with a moustache, the father. On the right a young man with dark hair, the son.")
def father_and_son(c):
    for x, name, words in ((0.0, "bragg-william-1915", "the father"), (5.2, "bragg-lawrence-1915", "the son")):
        photo.show(c, photo.read(f"photos/{name}"), width=3.9, at=(x, 0.0), bar=False, credit=False)
        c.text((x + 1.95, 0.35), STRUT + words)
