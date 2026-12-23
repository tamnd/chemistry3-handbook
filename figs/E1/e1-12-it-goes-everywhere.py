"""E1, Chapter 12, fig:pil-everywhere. The substance is in all parts of the body, and it fits at a few places only."""

from _e1 import page
from _e1_12 import ACTIVE, person, tint, words

from chb.figlib import WIDE, figure


@figure("e1-12-it-goes-everywhere", size=(WIDE, 3.0), kind="drawing",
        alt="Left: a person drawn with an even red tint from the head to the toes, with the words: the substance is in every part. Right: the same person with small marks "
            "at the head, the stomach and in the blood, with the words: it does something where it fits.")
def everywhere(c):
    page(c, WIDE, 3.0)
    w = WIDE * 2.54
    for k, x in enumerate((0.25 * w, 0.72 * w)):
        at = person(c, (x, 0.85), 0.82, fill=tint(ACTIVE, 0.62))
        words(c, x, 0.32, ("it is in every part of you", "it acts where it fits")[k])
        if k:
            for p, t in ((at["head"], "in a sore head"), (at["stomach"], "in the wall of the stomach"), ((at["heart"][0] - 0.1, at["heart"][1] + 0.1), "in the blood")):
                for r in (0.17, 0.08):
                    c.circle(p, r, color="white" if r > 0.1 else ACTIVE, width=1.4, fill=ACTIVE if r < 0.1 else tint(ACTIVE, 0.2))
                c.segment((p[0] + 0.2, p[1]), (x + 1.3, p[1] + (0.25 if t == "in the blood" else 0)), color="ink", width=0.6)
                words(c, x + 1.4, p[1] + (0.25 if t == "in the blood" else 0), t, pos="right")
        else:
            for part in ("head", "stomach", "knee", "toe"):
                q = at[part]
                c.segment((q[0], q[1]), (x - 1.35, q[1] + (0.15 if part == "toe" else 0)), color="ink", width=0.6)
                words(c, x - 1.45, q[1] + (0.15 if part == "toe" else 0), part, pos="left")
