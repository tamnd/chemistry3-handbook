"""P4, Chapter 13, fig:jum-slide-the-delay. Four moments after the flash, with the three bands."""

from _p4_13 import BETWEEN, END, FORMED, FULL, HIDDEN, PARENT, USED, frame, np, page, spectrum, tint, UNDER

from chb.figlib import figure

MOMENTS = (0, 1, 3, 8)


@figure("p4-13-slide-the-delay", size=(FULL, 2.3), kind="graph",
        alt="Four small spectra, 0, 1, 3 and 8 microseconds after the flash. The band at 420 stays. The band at 530 becomes smaller from picture to picture, and the band at 640 becomes larger.")
def slide(c):
    page(c, FULL, 2.3)
    for i, t in enumerate(MOMENTS):
        x0 = 0.35 + 3.3 * i
        f = frame(c, (360, 710), (0, 0.8), (x0, 1.05, x0 + 2.85, 4.7))
        f.axes("", "", "", "", xticks=(420, 530, 640), yticks=(), over=0.2)
        for centre, colour in ((PARENT, USED), (BETWEEN, HIDDEN), (END, FORMED)):
            ws = np.linspace(centre - 55, centre + 55, 60)
            c.polygon([f(centre - 55, 0), *[f(w, spectrum(w, t)) for w in ws], f(centre + 55, 0)], fill=tint(colour, 0.7), color=None, layer=UNDER)
        f.curve(lambda w, t=t: spectrum(w, t), 360, 710, color="ink", width=1.4, n=250)
        c.text((x0 + 1.42, 5.3), f"{t} µs", pos="center")
    c.text((13.2, 0.25), "wavelength in nm, invented bands", pos="left", gap=0, color="muted")
