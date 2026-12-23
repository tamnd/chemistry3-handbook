"""E1, Chapter 8, fig:lau-two-lists. The short list of the pack beside the long list of the same invented powder."""

from _e1 import page
from _e1_label import pack, report

from chb.figlib import FULL, figure

SHORT = ("15 to 30 \\%: zeolites", "5 to 15 \\%: anionic surfactants,", "oxygen-based bleaching agents", "less than 5 \\%: non-ionic", "surfactants, polycarboxylates,",
         "soap", "Enzymes (protease, amylase,", "lipase, cellulase), optical", "brighteners, perfume")
LONG = ("washing soda", "zeolite A", "sodium percarbonate", "sodium alkylbenzene sulfonate", "sodium citrate", "helper of the bleach (TAED)", "alcohol ethoxylate",
        "filling salt (sodium sulfate)", "polycarboxylate", "soap", "perfume", "protease", "cellulase", "optical brightener", "amylase", "lipase")
MISSING = ("washing soda", "sodium citrate", "helper of the bleach (TAED)", "filling salt (sodium sulfate)")
assert LONG.index("perfume") < LONG.index("protease")


@figure("e1-08-list-on-the-net", size=(FULL, 3.35), kind="drawing",
        alt="Left: the pack with ranges and nine names. Right: a page from the net with sixteen ingredients of the same powder in the order of their "
            "mass. Washing soda, sodium citrate, the helper of the bleach and the filling salt are marked: they are not on the pack.")
def lists(c):
    page(c, FULL, 3.35)
    pack(c, 0.1, 1.2, 5.4, 6.2, "POWDER FOR WHITE", SHORT)
    report(c, 6.0, 8.42, 7.35, "The same powder on the net, by mass", [(n, "not on the pack" if n in MISSING else "") for n in LONG],
           marks=[LONG.index(m) for m in MISSING], value=0.67, colour="#B45309")
