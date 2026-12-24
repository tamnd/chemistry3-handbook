"""F6, Chapter 5, fig:tpo-plate-six. Plate VI of the Traite of 1789, volume 2: the ice machine, from the scan of the Countway Library."""

from _f6_05 import FULL, W, figure, page, photo

COLOURS = "real"


@figure("f6-05-plate-six", size=(FULL, 3.51), aspect="auto", kind="photograph",
        alt="A folded plate of an old book. At the right stands a tall round machine on three legs with a lid and two taps. At the "
            "left the same machine is cut open and shows three spaces, one inside the other. In the middle are the lids and the "
            "machine from the top. At the lower edge there is a scale in feet, and at the lower right a name in small letters.")
def plate_six(c):
    page(c, FULL, 3.51)
    photo.show(c, photo.read("photos/traite-1789-plate-vi"), W - 0.02, (0.01, 8.905), credit=False)
