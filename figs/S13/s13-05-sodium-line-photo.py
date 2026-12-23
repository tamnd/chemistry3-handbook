"""S13, Chapter 5, fig:fla-sodium-line-photo. The answer to the question of the opening, as a photograph."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-05-sodium-line-photo", size=(FULL, 1.75), kind="photograph",
        alt="A photograph, almost all black. White marks and numbers form a scale from 400 to 700 nanometres. One thin line, bright yellow and orange, stands from top to bottom a little to the left of the mark 600.")
def line(c):
    page(c, FULL, 1.75)
    photo.show(c, photo.read("photos/sodium-line"), 2.54 * FULL - 0.1, at=(0.05, 4.42), credit=False)
    c.text((1.27 * FULL, 0.3), "Photograph: Tfaub, public domain", gap=0, size="small", color="mutedtext")
