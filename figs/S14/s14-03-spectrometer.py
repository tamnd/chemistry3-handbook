"""S14, Chapter 3, fig:brg-spectrometer. The instrument of William Henry Bragg."""

from chb.figlib import figure, photo


@figure("s14-03-spectrometer", size=(3.3, 3.6), kind="photograph",
        alt="An old instrument of brass on a wooden board. In the middle is a round table with a scale of degrees. On the right a thick brass tube points at the table. It stands on an arm that can turn around the middle.")
def spectrometer(c):
    photo.show(c, photo.read("photos/bragg-spectrometer"), width=5.7, credit=False)
