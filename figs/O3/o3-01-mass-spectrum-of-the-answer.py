"""O3, Chapter 1: mass spectrum of the answer."""

from _o3_01 import HEAVY, axes, page, tag, words

from chb.figlib import FULL, figure


@figure("o3-01-mass-spectrum-of-the-answer", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Two computed spectra with the peaks of whole molecules. Model A: ethanol at 46 with the height 100, ethanoic acid at "
            "60 and at 62 with the height 50 each. Model B: ethanol at 46 and at 48 with the height 50 each, ethanoic acid at 60 "
            "with the height 100.")
def mass_spectrum_of_the_answer(c):
    page(c, FULL, 2.35)
    for k, (letter, peaks) in enumerate((("A", {46: 100, 60: 50, 62: 50}), ("B", {46: 50, 48: 50, 60: 100}))):
        x0 = 1.15 + 6.75 * k
        at = axes(c, (x0, x0 + 5.35, 1.15, 4.75), (43.5, 64), (0, 132), [46, 48, 60, 62], [0, 50, 100], "mass of the molecule in u", "share in percent")
        for m, high in peaks.items():
            c.segment(at(m, 0), at(m, high), color=HEAVY if m in (48, 62) else "ink", width=3.2)
        tag(c, letter, x0 + 5.0, 5.15)
        words(c, at(47, 0)[0], at(0, (peaks[46]) + 13)[1], "ethanol")
        words(c, at(60, 0)[0], at(0, (peaks[60]) + 13)[1], "ethanoic acid")
