"""S13, Chapter 11, fig:fam-middle-of-the-table. A salt of sodium is white, and three salts from the middle of the table have colours."""

from _s13 import page

from chb.figlib import FULL, figure, photo

FOUR = (("sodium-chloride", "sodium chloride", "group 1"), ("cobalt-chloride", "cobalt chloride", "group 9"), ("nickel-sulfate", "nickel sulfate", "group 10"), ("copper-sulfate-blue", "copper sulfate", "group 11"))


@figure("s13-11-middle-of-the-table", size=(FULL, 1.75), kind="photograph",
        alt="Four photographs of salts: white sodium chloride, dark red cobalt chloride, green nickel sulfate and blue copper sulfate.")
def salts(c):
    page(c, FULL, 1.75)
    for k, (name, words, group) in enumerate(FOUR):
        p = photo.read(f"photos/{name}")
        photo.show(c, p, 3.2, at=(0.25 + 3.45 * k, 3.35), credit=False)
        c.text((1.85 + 3.45 * k, 4.1), words, pos="center")
        c.text((1.85 + 3.45 * k, 3.65), group, pos="center", size="footnotesize", color="mutedtext")
