"""A2, Chapter 7, fig:shi-error-reversed. The wrong picture on the blackboard: the thick cloud at the large shift."""

from _a2_07 import FULL, STRUT, Sheet, cross, figure, page, proton_in_cloud


@figure("a2-07-error-shielding-reversed", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A blackboard frame with an axis from 10 to 0 ppm. A thick dark cloud with a proton stands over the large shifts on the left, and a "
            "thin pale cloud over the small shifts on the right. A red cross lies over the picture.")
def reversed_picture(c):
    page(c, FULL, 2.3)
    c.rounded_rect(1.3, 0.1, 12.16, 5.75, 0.15, color="#92400E", width=3.0, fill="white")
    Sheet(c, (2.0, 11.46, 1.5, 5.5), 10, 0, "proton", (10, 8, 6, 4, 2, 0), "shift in ppm", mark=False)
    proton_in_cloud(c, 3.6, 3.35, 1.1, 1.0)
    proton_in_cloud(c, 9.85, 3.35, 1.1, 0.25)
    c.text((3.6, 5.05), STRUT + "thick cloud")
    c.text((9.85, 5.05), STRUT + "thin cloud")
    cross(c, 6.73, 3.45, 0.75, width=4.0)
