"""F5, Chapter 10: an hour in steps of one minute, and the same molecule from event to event."""

from _f5_10 import CHOSEN, FINE, LN2, LOST, MINUTE, STRUT, Dice, decay, page, says, steps

from chb.figlib import FULL, figure


@figure("f5-10-no-empty-steps", size=(FULL, 2.3), kind="drawing",
        alt="Two time lines of one hour. The upper one has a tick for each minute. Over most of the early ticks stand filled dots, one for each copy that went, and "
            "from minute 20 on nearly all ticks are open rings. The lower line has no ticks, only marks at the times of the events, thick at the "
            "beginning, and the last one within the hour at 34 minutes. An arrow points to the right with the words last one at 93 minutes.")
def two(c):
    page(c, FULL, 2.3)

    def at(t):
        return 0.35 + 12.6 * t / 60

    run = steps(30, 60, MINUTE, Dice(10))
    empty = 0
    c.segment((at(0), 3.7), (at(60), 3.7), color="ink", width=0.8)
    for t in range(1, 61):
        gone = run[t - 1] - run[t]
        for j in range(gone):
            c.circle((at(t), 3.87 + 0.2 * j), 0.075, n=16, color=CHOSEN, width=0.5, fill=CHOSEN)
        if not gone:
            empty += 1
            c.circle((at(t), 3.7), 0.07, n=16, color=LOST, width=0.8, fill="white")
    says(c, 0.25, 5.35, f"step by step: 60 questions, {empty} of them for nothing")
    times = decay(30, LN2 / 10, Dice(10))
    c.segment((at(0), 1.45), (at(60), 1.45), color="ink", width=0.8)
    for t in times:
        if t < 60:
            c.segment((at(t), 1.45), (at(t), 1.95), color=CHOSEN, width=1.2)
    assert sum(t < 60 for t in times) == 29 and round(times[-1], 1) == 93.1
    says(c, 0.25, 2.5, "from event to event: 30 waits, none for nothing")
    c.arrow((at(52), 1.72), (at(60.5), 1.72), color=CHOSEN, width=1.2)
    says(c, at(40.5), 1.72, "last one: 93 min", color=CHOSEN)
    for t in range(0, 61, 10):
        c.segment((at(t), 1.45), (at(t), 1.33), color="ink", width=0.6)
        c.text((at(t), 1.03), str(t), size=FINE)
    c.text((at(30), 0.45), STRUT + "minutes", size=FINE)
