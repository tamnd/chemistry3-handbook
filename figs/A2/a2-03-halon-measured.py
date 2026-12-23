"""A2, Chapter 3, fig:twp-halon. Four groups from the spectrum of bromochlorodifluoromethane, each with its own scale."""

from _a2_03 import FULL, STRUT, figure, group, mass, page, tex


@figure("a2-03-halon-measured", size=(FULL, 2.45), aspect="auto", kind="spectrum",
        alt="Four groups of bars. At 79 and 81 two equal bars, named Br. At 85 and 87 bars of 100 to 32, named CClF2. At 129 "
            "and 131 two nearly equal bars, named CBrF2. At 145, 147 and 149 bars of 77, 100 and 24, named CBrClF.")
def halon_measured(c):
    page(c, FULL, 2.45)
    sets = (("Br", (79, 81), "bromine"), ("CClF2", (85, 87), "chlorine"), ("CBrF2", (129, 131), "bromine"), ("CBrClF", (145, 147, 149), "both"))
    x0 = 0.15
    for name, nums, words in sets:
        wide = 3.05 if len(nums) == 2 else 3.7
        peaks = group("H_1211", *nums)
        most = max(h for _, h in peaks)
        s = mass(c, (x0, x0 + wide, 1.35, 4.3), [(m, 100 * h / most) for m, h in peaks], nums[0] - 2, nums[-1] + 2, nums, width=6, mark=False, axis="")
        for m, h in peaks:
            s.name(m, h / most, f"{100 * h / most:.0f}", dy=0.25)
        c.text((x0 + wide / 2, 5.75), STRUT + tex(name, "+"), size="large")
        c.text((x0 + wide / 2, 5.2), STRUT + words, color="mutedtext")
        x0 += wide + 0.13
    c.text((6.73, 0.35), STRUT + "$m/z$")
