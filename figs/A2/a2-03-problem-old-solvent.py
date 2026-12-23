"""A2, Chapter 3, fig:twp-old-solvent. The sum of two measured spectra, without their names, for a problem."""

from _a2_03 import FULL, STRUT, figure, mass, page, record


@figure("a2-03-problem-old-solvent", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="Three groups of bars. From 47 to 51: 25.6, 6.8, 81.8, 2.7 and 25.5. From 82 to 88: 19.5, 3.6, 100, 2.9, 57.8, "
            "0.8 and 8.9. At 117, 119, 121 and 123: 87.7, 88.0, 27.9 and 2.7.")
def problem_old_solvent(c):
    page(c, FULL, 2.75)
    both = {}
    for name in ("CH2CL2", "CCL4"):
        for m, h in record(name):
            both[round(m)] = both.get(round(m), 0) + h
    most = max(both.values())
    x0 = 0.2
    for nums, wide in ((range(47, 52), 3.9), (range(82, 89), 5.1), ((117, 119, 121, 123), 3.7)):
        peaks = [(m, 100 * both[m] / most) for m in nums]
        s = mass(c, (x0, x0 + wide, 1.35, 5.9), peaks, nums[0] - 0.8, nums[-1] + 0.8, nums if len(nums) < 5 else nums[::2], width=5, mark=False, axis="")
        for m, h in peaks:
            c.text((s.x(m), s.y(h / 100) + 0.24), STRUT + (f"{h:.1f}" if h < 99.9 else "100"), size="footnotesize")
        x0 += wide + 0.18
    c.text((6.73, 0.35), STRUT + "$m/z$")
