"""S14, Chapter 1, fig:tie-flame. An engine that burns hydrogen with oxygen, in a photograph of NASA."""

from _s14_01 import page

from chb.figlib import HALF, figure, photo


@figure("s14-01-flame-of-hydrogen", size=(HALF, 3.45), kind="photograph",
        alt="A rocket engine hangs in a test hall, with its wide bell down. White mist lies on its cold pipes. Under the bell the gas that streams out is "
            "nearly clear, with a pale blue edge, and farther down it is bright white.")
def flame(c):
    page(c, HALF, 3.45)
    photo.show(c, photo.read("photos/shuttle-engine-hydrogen"), 6.5, at=(0.05, 8.75), credit=False)
    c.text((0.05, 0.25), "Photograph: NASA, public domain", pos="right", gap=0, size="small", color="mutedtext")
