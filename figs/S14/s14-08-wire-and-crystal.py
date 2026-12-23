"""S14, Chapter 8, fig:met-wire-and-crystal. A bent copper wire and a split block of rock salt."""

from chb.figlib import FULL, figure, photo


@figure("s14-08-wire-and-crystal", size=(FULL, 2.95), kind="photograph",
        alt="Two photographs. On the left a red-brown copper wire with one tight turn and a soft bend; it has no break. On the right a grey block of rock salt "
            "with flat faces and steps that meet at right angles.")
def wire_and_crystal(c):
    photo.show(c, photo.read("photos/copper-wire-bent"), width=6.0, credit=False)
    photo.show(c, photo.read("photos/halite-wieliczka"), width=6.62, at=(6.4, 0.0), credit=False)
    wire, salt = (photo.read(f"photos/{name}").credit for name in ("copper-wire-bent", "halite-wieliczka"))
    first, second = wire.split(" (", 1)                            # the line of the first author is too long for the page
    for y, words in ((-6.32, first), (-6.76, "(" + second), (-7.2, salt)):
        c.text((0.0, y), words, pos="right", gap=0, size="footnotesize")
