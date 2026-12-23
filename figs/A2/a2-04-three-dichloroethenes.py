"""A2, Chapter 4, fig:frg-dichloroethenes. Three isomers, three measured spectra, the same peaks."""

from _a2_04 import FULL, figure, mass, page, put, record, words

THREE = (("1,1-dichloroethene", "1-1-dichloroethene", "1_1_DICHLOROETHENE"),
         ("($Z$)-1,2-dichloroethene", "z-1-2-dichloroethene", "1_2_DICHLOROETHENEZ"),
         ("($E$)-1,2-dichloroethene", "e-1-2-dichloroethene", "1_2_DICHLOROETHENEE"))


@figure("a2-04-three-dichloroethenes", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Three mass spectra, one under another, of 1,1-dichloroethene, (Z)-1,2-dichloroethene and (E)-1,2-dichloroethene. Each has its "
            "tallest bar at 61 with a third of it at 63, a group at 96, 98 and 100 and a small bar at 26. Only the heights at 96 and 98 "
            "differ a little: 60, 80 and 70 at 96.")
def three(c):
    page(c, FULL, 3.5)
    for k, (name, file, data) in enumerate(THREE):
        y = 6.55 - 2.6 * k
        peaks = [(m, h) for m, h in record(data, 5)]
        s = mass(c, (0.3, 13.1, y, y + 1.6), peaks, 20, 104, range(20, 101, 10), axis="$m/z$" if k == 2 else "", mark=False)
        for m, h in peaks:
            if round(m) in (26, 61, 63, 96, 98):
                s.name(m, h / 100, f"{round(m)}", dx=0.1 if round(m) in (63, 98) else -0.05)
        words(c, s.x(43), y + 1.65, name)
        put(c, file, s.x(43), y + 0.8, 0.52)
