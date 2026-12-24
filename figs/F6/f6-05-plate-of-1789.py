"""F6, Chapter 5, fig:tpo-plate. Plate IV of the Traite of 1789, volume 2, from the scan of the Countway Library."""

from _f6_05 import FULL, W, figure, page, photo

COLOURS = "real"


@figure("f6-05-plate-of-1789", size=(FULL, 3.47), aspect="auto", kind="photograph",
        alt="A folded plate of an old book with many numbered drawings of apparatus in thin lines. At the upper right, as Fig. 2, a "
            "bulb sits in a round furnace; its long bent neck leads under a glass bell in a dish on a small table. Around it stand "
            "bells, bottles, a furnace with a tall chimney, bowls and tubes.")
def plate_of_1789(c):
    page(c, FULL, 3.47)
    photo.show(c, photo.read("photos/traite-1789-plate-iv"), W - 0.02, (0.01, 8.8), credit=False)
