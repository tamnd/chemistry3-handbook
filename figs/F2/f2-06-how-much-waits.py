"""F2, Chapter 6, fig:bat-how-much-waits. The share of the whole reagent that waits in the flask, for three half-lives, from the model of ex:bat-how-much-waits."""

from _f2_06 import COLD, HOT, WARM, frame, waiting

from chb.figlib import FULL, figure


@figure("f2-06-how-much-waits", size=(FULL * 0.92, 2.8), kind="graph",
        alt="Percent of the whole reagent that waits in the flask, against time for 60 minutes. The addition ends at 30 minutes. With a half-life of 1 minute the line stays near 5 percent and drops at once. "
            "With 10 minutes it reaches 42 percent and falls slowly. With one hour it reaches 85 percent and is still at 60 percent half an hour later.")
def waits(c):
    assert [round(100 * waiting(30, 30, h)) for h in (1, 10, 60)] == [5, 42, 85] and round(100 * waiting(60, 30, 60)) == 60
    q = frame(c, (0, 60), (0, 100), (0, 15, 30, 45, 60), (0, 50, 100), "minutes", "percent that waits", size=(14.8, 7.4), at=(1.4, 1.4))
    c.segment(q(30, 0), q(30, 100), width=0.8, dash="dashed", color="muted")
    c.text(q(30.6, 96), "addition ends", pos="right", gap=0, size="small", color="muted")
    for h, colour, words, at in ((60, "#1D4ED8", "still colder: half-life 1 hour", (36.5, 85)), (10, COLD, "cold: 10 minutes", (39, 33)), (1, HOT, "warm: 1 minute", (33, 7))):
        c.path([q(t / 2, 100 * waiting(t / 2, 30, h)) for t in range(121)], width=2.0, color=colour)
        c.text(q(*at), words, pos="right", gap=0, size="small", color=colour)
    for h, colour in ((60, "#1D4ED8"), (10, COLD), (1, HOT)):
        w = 100 * waiting(30, 30, h)
        c.circle(q(30, w), 0.12, fill=colour, color=None)
        c.text((q(30, w)[0] - 0.25, q(30, w)[1] + 0.3), f"{w:.0f}", pos="left", gap=0, size="small", color=colour)
