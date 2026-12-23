"""S13, Chapter 12, fig:dec-problem-map-of-nuclei. A map of nuclei with three arrows from uranium-238."""

from _s13 import page
from _s13_12 import nuclei_map

from chb.figlib import FULL, figure


@figure("s13-12-problem-map-of-nuclei", size=(FULL, 3.3), kind="graph",
        alt="A grid with the number of neutrons from 136 to 146 to the right and the number of protons from 86 to 92 upwards. Uranium-238 "
            "stands at 146 and 92. The first arrow goes two to the left and two down, to 144 and 90. The second goes one to the left and one up, to "
            "143 and 91. The third goes one to the left and one up, to 142 and 92.")
def grid(c):
    page(c, FULL, 3.3)
    nuclei_map(c, 3, named=False)
