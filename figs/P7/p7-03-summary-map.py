"""P7, Chapter 3, fig:com-summary-map. From one pull to four things that you can measure."""

from _p7 import page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-03-summary-map", size=(FULL, 3.35), kind="map",
        alt="At the top two boxes, the pull of a charge and the push of the heat. Both lead to the ion cloud with its Debye length. From there one arrow goes to "
            "the lower energy of the ion and one to the brakes. The energy leads to three boxes with thick frames: the voltage of a cell, "
            "the activity coefficient, the solubility. The brakes lead to a fourth: the molar conductivity.")
def summary(c):
    page(c, FULL, 3.35)
    pull = box(c, 3.6, 7.85, 4.4, 0.7, "the pull of a charge")
    push = box(c, 9.9, 7.85, 4.4, 0.7, "the push of the heat")
    cloud = box(c, 6.73, 6.0, 5.6, 1.05, ["the ion cloud: a thin mean surplus", r"$\lambda_\mathrm{D}$ goes with $1/\sqrt{I_m}$"])
    link(c, pull, cloud)
    link(c, push, cloud)
    energy = box(c, 4.4, 3.85, 5.0, 1.05, ["it lowers the energy of the ion", r"$\ln\gamma_\mathrm{B} = -z_\mathrm{B}^2 r_\mathrm{c}/(2\lambda_\mathrm{D})$"])
    brakes = box(c, 11.0, 3.85, 4.2, 1.05, ["it brakes the ion", "wind, and late"])
    link(c, cloud, energy)
    link(c, cloud, brakes)
    for x, w, lines in ((1.55, 2.6, ["voltage", "of a cell"]), (4.6, 2.8, ["activity", "coefficient"]), (7.7, 2.7, ["solubility", "of a salt"])):
        link(c, energy, box(c, x, 1.0, w, 1.05, lines, strong=True))
    link(c, brakes, box(c, 11.4, 1.0, 3.2, 1.05, ["molar", "conductivity"], strong=True))
