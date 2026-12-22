"""F2, Chapter 11, fig:air-ladder. The five steps of Chapter 3 beside what the public record says about one fire."""

from _f2_11 import GOOD, HOT, tint

from chb.figlib import FULL, figure

ROWS = [("1  leave it out", ("The report does not say that", "somebody asked for another way."), None), ("2  another, or less", ("The batch was larger than the one", "before. No written plan asked about it."), False),
        ("3  close it in", ("The work was in a hood. It was so full", "that the work was done at its front edge."), None),
        ("4  make a rule", ("A coat was the rule, and nobody saw to it.", "No written plan, no training on record."), False), ("5  wear something", ("No coat, and a sweatshirt of synthetic", "cloth."), False)]


@figure("f2-11-ladder-for-the-case", size=(FULL, 2.75), kind="drawing",
        alt="Five steps of a stair, the highest at the top, each with what the record says. 1, leave it out: the report does not say that somebody asked for another way. 2, another, or less: the batch was larger than the "
            "one before, and no written plan asked about it. 3, close it in: the work was in a hood, so full that the work was done at its front edge. 4, make a rule: a coat was the rule, and nobody saw to it; no "
            "written plan, no training on record. 5, wear something: no coat, and a sweatshirt of synthetic cloth.")
def ladder(c):
    c.view(0, 13.4, 0, 6.95)
    h = 1.36
    for i, (name, lines, sign) in enumerate(ROWS):
        y = 6.9 - h * i
        x1 = 3.3 + 0.42 * i
        c.polygon([(0.03, y - h + 0.04), (x1, y - h + 0.04), (x1, y - 0.03), (0.03, y - 0.03)], fill=tint(GOOD, 0.45 + 0.1 * i), color=GOOD, width=0.9)
        c.text((0.25, y - h / 2), r"\strut " + name, pos="right", gap=0)
        m = (x1 + 0.42, y - h / 2)
        if sign is False:
            for s in (-1, 1):
                c.segment((m[0] - 0.15, m[1] - 0.15 * s), (m[0] + 0.15, m[1] + 0.15 * s), color=HOT, width=2.2)
        else:
            c.text(m, "?", color="mutedtext", gap=0) if i == 0 else c.path([(m[0] - 0.17, m[1]), (m[0] + 0.17, m[1])], color="mutedtext", width=2.2)
        for k, words in enumerate(lines):
            c.text((5.75, y - h / 2 + 0.24 * (len(lines) - 1) - 0.48 * k), r"\strut " + words, pos="right", gap=0)
        if i:
            c.segment((x1 + 0.1, y), (13.4, y), color="light", width=0.6)
