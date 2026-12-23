"""A2, Chapter 3, fig:twp-cluster. Four groups from the spectrum of a substance without a name, for a problem."""

from _a2_03 import FULL, STRUT, figure, group, mass, page


@figure("a2-03-problem-cluster", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Four groups of bars with their heights. At 97 and 99: 35.2 and 11.1. At 126, 128 and 130: 13.4, 17.9 and 4.1. At "
            "141 and 143: 3.6 and 3.5. At 176, 177, 178, 179 and 180: 77.2, 1.4, 100, 0.2 and 22.6.")
def problem_cluster(c):
    page(c, FULL, 2.35)
    x0 = 0.15
    for nums, wide, top in (((97, 99), 2.5, 40), ((126, 128, 130), 3.1, 20), ((141, 143), 2.5, 4), ((176, 177, 178, 179, 180), 4.6, 100)):
        peaks = group("CBRCLCF2", *nums)
        s = mass(c, (x0, x0 + wide, 1.35, 4.9), [(m, 100 * h / top) for m, h in peaks], nums[0] - 1.2, nums[-1] + 1.2, nums if len(nums) < 5 else (176, 178, 180), width=6, mark=False, axis="")
        for m, h in peaks:
            s.name(m, h / top, f"{h:.1f}" if h < 99.9 else "100", dy=0.25)
        x0 += wide + 0.17
    c.text((6.73, 0.35), STRUT + "$m/z$")
    c.text((0.15, 5.65), STRUT + "each group with its own scale", pos="right", gap=0, color="mutedtext")
