"""P4, Chapter 14, fig:osc-five-runs. The period of each round in five runs of one mixture."""

from _p4_14 import FORMED, FULL, GREY, MEDIAN, PEAKS, PERIODS, dots, frame, page

from chb.figlib import figure


@figure("p4-14-five-runs", size=(FULL, 2.6), kind="graph",
        alt="Five narrow graphs side by side, one for each run, with the period of each round against the time from 0 to 900 seconds. In each run the "
            "dots start high, near 6 to 7.5 seconds, and come down to 5 to 6 seconds. The dots of run 5 lie highest and those of run 4 lowest. A line "
            "marks each median: 5.51, 5.46, 5.73, 5.33 and 6.25 seconds.")
def five(c):
    page(c, FULL, 2.6)
    for i in range(1, 6):
        x = 1.0 + 2.5 * (i - 1)
        f = frame(c, (0, 900), (4, 8.5), (x, 1.0, x + 2.25, 5.3))
        f.axes("t" if i == 5 else "", "\\text{period}" if i == 1 else "", "s" if i == 5 else "", "s" if i == 1 else "", xticks=(0, 450, 900) if i == 1 else (450, 900),
               yticks=(4, 5, 6, 7, 8), yticklabels=None if i == 1 else [""] * 5, over=0.12)
        keep = [(t, p) for t, p in zip(PEAKS[i], PERIODS[i], strict=True) if 4 <= p <= 8.5]
        assert len(keep) >= len(PERIODS[i]) - 2
        dots(c, f, [t for t, _ in keep], [p for _, p in keep], GREY, r=0.7)
        c.segment(f(0, MEDIAN[i]), f(900, MEDIAN[i]), color=FORMED, width=1.8)
        c.text((x + 1.12, 6.2), f"run {i}", pos="center")
        c.label((x + 1.12, 1.35), f"{MEDIAN[i]:.2f}" + "\\,\\mathrm{s}", pos="center", color=FORMED)
