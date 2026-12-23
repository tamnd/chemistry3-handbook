"""S14, Chapter 4, fig:shr-density-of-three. Dots of N2, O2 and CO2, and under them their computed clouds at one scale."""

from _s14_04 import CO2, N2, O2, cloud, draw, page, words
from chb.figlib import FULL, figure

K = 0.0078                                         # cm in the drawing for 1 pm
THREE = [(N2, "data/S14/clouds-of-three/extract/n2-cloud.csv", (-54.9, 54.9), 1.95, r"$\mathrm{N_2}$"),
         (O2, "data/S14/clouds-of-three/extract/o2-cloud.csv", (-60.4, 60.4), 5.9, r"$\mathrm{O_2}$"),
         (CO2, "data/S14/clouds-of-three/extract/co2-cloud.csv", (-116.2, 0.0, 116.2), 10.75, r"$\mathrm{CO_2}$")]


@figure("s14-04-density-of-three", size=(FULL, 2.45), kind="orbital",
        alt="Above, nitrogen with three lines, oxygen with two lines and carbon dioxide with two double lines. Below each its cloud, as "
            "lines of equal density at one scale. The inner lines go round each nucleus, and the outer lines go round the whole molecule.")
def density(c):
    page(c, FULL, 2.45)
    for d, path, nuclei, x, name in THREE:
        n = len(d.atoms)
        draw(c, d, (x - 0.5 * (n - 1) * 1.05, 5.35))
        cloud(c, path, nuclei, (x, 2.75), K)
        words(c, (x, 0.75), name)
    c.segment((0.3, 0.4), (0.3 + 100 * K, 0.4), color="ink", width=1.4)
    words(c, (0.45 + 100 * K, 0.4), "100 pm", size="footnotesize", pos="right")
