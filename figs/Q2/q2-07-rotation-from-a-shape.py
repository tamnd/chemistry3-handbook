"""Q2, Chapter 7, fig:cnf-rotation. The rotational constants of two shapes: measured (blanco2004), by the study (barone2023), and from our places by GFN2-xTB."""
from _q2_07 import FULL, GREY, HYBRID, INK, XTB, alanine, constants, figure, page, rect, words

MEASURED_OF = {"I": (5066.1455, 3100.9507, 2264.0131), "IIa": (4973.0546, 3228.3375, 2307.8090)}
STUDY_OF = {"I": (5061.61, 3070.85, 2273.39), "IIa": (4972.03, 3192.26, 2326.00)}


@figure("q2-07-rotation-from-a-shape", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table of three rotational constants in MHz for shape I and shape IIa. For each shape there are three rows: measured, study of 2023, and computed here. The last column has the largest error in percent. For the study it is −1.0 and −1.1 percent. For GFN2-xTB, computed here, it is 1.5 percent for shape I and 3.6 for shape IIa.")
def rotation(c):
    page(c, FULL, 2.6)
    for i, w in enumerate(("first", "second", "third", "largest error")):
        words(c, (4.9, 7.1, 9.3, 11.9)[i], 6.15, w, color=GREY)
    y = 5.35
    for s, n in (("I", 4), ("IIa", 2)):
        words(c, 0.2, y, s, pos="right", gap=0)
        for name, v, col in (("measured", MEASURED_OF[s], INK), ("study", STUDY_OF[s], HYBRID), ("here", constants(alanine(n)), XTB)):
            rect(c, 0.95, y - 0.32, 13.2, y + 0.32, color=col, fill=col, k=0.93, width=0.7)
            words(c, 1.15, y, name, pos="right", gap=0, color=col)
            for i in range(3):
                words(c, (4.9, 7.1, 9.3)[i], y, f"{v[i]:.0f}")
            if name != "measured":
                e = max((100 * (a / b - 1) for a, b in zip(v, MEASURED_OF[s])), key=abs)
                words(c, 11.9, y, f"{e:+.1f} \\%".replace("-", "−"))
            y -= 0.74
        y -= 0.35
