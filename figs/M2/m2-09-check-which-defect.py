"""Check question: potassium chloride with calcium, two lines of density and one invented point."""

from _m2_vac import *

KCL = (628.79, 39.098, 35.453)


@figure("m2-09-check-which-defect", size=(3.96, 2.4), aspect="auto", kind="graph",
        alt="Density of potassium chloride against the share of calcium from 0 to 2 percent. Line A rises from 1.992 to 2.011 gram for each cubic centimetre, line B falls to 1.971. An open ring lies at 1 percent and 1.982, on line B.")
def which(c):
    page(c, 3.96, 2.4)
    at = plot(c, 1.6, 1.25, 7.4, 3.9, (0, 2), (1.965, 2.015), [0, 0.5, 1, 1.5, 2], [1.97, 1.98, 1.99, 2.00, 2.01], "calcium on potassium places, percent", "density in g/cm³",
              ywords=["1.97", "1.98", "1.99", "2.00", "2.01"], below=0.85)
    for model, ink, t in (("between", BLUE, "A"), ("empty", ROSE, "B")):
        curve(c, at, lambda x, m=model: density(*KCL, x / 100, 40.078, m), 0, 2, ink, 2.2, 2)
        p = at(2, density(*KCL, 0.02, 40.078, model))
        words(c, p[0] + 0.28, p[1], t, colour=ink)
    c.circle(at(1, 1.982), 0.12, fill="white", color="ink", width=1.8)
