"""F3, Chapter 11, fig:man-twenty-laboratories. The cadmium in one chocolate, one column for each laboratory."""

from _f3_11 import IN, KNOWN, OUT, TWENTY, mean, ordered, tint

from chb.figlib import FULL, figure


@figure("f3-11-twenty-laboratories-cadmium", size=(FULL, 2.7), kind="graph",
        alt="Twenty columns of two or three dots, in the order of their means, which rise slowly from 0.062 to 0.083 milligrams per kilogram. "
            "Most columns lie in the band of the certified value, from 0.066 to 0.081.")
def twenty(c):
    def y(v):
        return 2.3 * (v - 0.055) / 0.04
    right = 6.3
    c.polygon([(0, y(0.0657)), (right, y(0.0657)), (right, y(0.0811)), (0, y(0.0811))], fill=tint(KNOWN, 0.82), color=tint(KNOWN, 0.82), width=0.2)
    c.segment((0, y(0.0734)), (right, y(0.0734)), color=KNOWN, width=0.8)
    c.text((right, y(0.0734)), "certified", pos="right", gap=3, size="footnotesize", color=KNOWN)
    c.segment((0, y(0.055)), (0, y(0.092)), width=0.6)
    for t in (0.06, 0.07, 0.08, 0.09):
        c.tick((0, y(t)), direction=(1, 0))
        c.label((0, y(t)), f"{t:.2f}", pos="left", size="footnotesize", tick=True, gap=3)
    c.text((0, y(0.0925)), "cadmium, mg in 1 kg", pos="above right", gap=0)
    for k, (name, v) in enumerate(ordered(TWENTY)):
        x = 0.24 + 0.31 * k
        c.segment((x - 0.11, y(mean(v))), (x + 0.11, y(mean(v))), color=OUT, width=1.2)
        for r in v:
            c.point((x, y(r)), color=IN, r=2.1)
        c.text((x, y(0.055) - 0.08 - 0.2 * (k % 2)), name[1:], pos="center", size="footnotesize")
    c.text((right / 2, y(0.055) - 0.56), "laboratory (its number in the report)", pos="center")
