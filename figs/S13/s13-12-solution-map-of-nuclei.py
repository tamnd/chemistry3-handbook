"""S13, Chapter 12, fig:dec-solution-map-of-nuclei. The way from uranium-238 to radon-222 on the map of nuclei."""

from _s13 import page
from _s13_12 import nuclei_map

from chb.figlib import FULL, figure


@figure("s13-12-solution-map-of-nuclei", size=(FULL, 3.3), kind="graph",
        alt="The same grid with six arrows and seven named nuclei: uranium-238, thorium-234, protactinium-234, uranium-234, "
            "thorium-230, radium-226 and radon-222. The alpha arrows go two down and two to the left. The beta arrows go one up and "
            "one to the left.")
def grid(c):
    page(c, FULL, 3.3)
    nuclei_map(c, 6, named=True)
