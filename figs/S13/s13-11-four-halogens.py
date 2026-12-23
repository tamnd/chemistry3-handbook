"""S13, Chapter 11, fig:fam-four-halogens. Four halogens in closed glass at room temperature: one drawing and three photographs."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-11-four-halogens", size=(FULL, 1.75), kind="photograph",
        alt="Four halogens in a row. A drawing shows a closed box with a pale yellow gas for fluorine. A photograph shows a closed glass tube with a pale yellow-green gas, chlorine. In the "
            "next one a dark liquid stands under an orange gas in a closed tube, bromine. The last one shows shining grey flakes, iodine.")
def four(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.4, 0.7, 2.6, 2.7, 0.1, color="ink", width=1.2, fill="#FEFCE8")
    for x, y in ((0.9, 1.2), (1.5, 2.2), (2.1, 1.4), (1.3, 1.6), (2.2, 2.3)):
        c.circle((x, y), 0.045, color="#A16207", fill="#A16207", width=0.3)
    photo.show(c, photo.read("photos/chlorine-ampoule"), 3.6, at=(3.2, 2.4), credit=False)
    photo.show(c, photo.read("photos/bromine-sample"), 2.5, at=(7.2, 3.1), credit=False)
    photo.show(c, photo.read("photos/iodine-sample"), 3.3, at=(10.1, 2.55), credit=False)
    for x, a, b in ((1.5, "fluorine", "a gas (a drawing)"), (5.0, "chlorine", "a gas"), (8.45, "bromine", "a liquid"), (11.75, "iodine", "a solid")):
        c.text((x, 4.05), a, pos="center")
        c.text((x, 3.6), b, pos="center", size="footnotesize", color="mutedtext")
