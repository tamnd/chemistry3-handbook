"""B3, Chapter 9, fig:rbs-start. How the small half finds the first word: by a pair of short pieces in a bacterium, by walking from the 5' end in an animal."""

from _b3 import EDGE, GREY, PROTEIN, RNA, note, page, tint
from _b3_01 import lines, words
from _b3_09 import ONE, SMALL, STEP, message, ribosome, trna
from _b3_strand import FILL, SIGN, end, partner
from chb.figlib import FULL, figure

BACTERIUM = "CUAAGGAGGUAACGCUAUGGCACUG"                     # invented; the first word is AUG, 7 letters after AGGAGG
ANIMAL = "CUUCUGCCAUGGCCCUG"                              # letters 52 to 68 of the insulin message INS-202


@figure("b3-09-start-in-the-right-frame", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Above, a bacterium: a piece of the RNA of the small half pairs with the letters A G G A G G of the message, and then the word A U G stands in place P under the first transfer RNA. Below, an animal: the small half sits at the 5 prime end and walks along the message to the first A U G.")
def start(c):
    page(c, FULL, 3.55)
    words(c, 0.1, 8.65, "in a bacterium", "right", SMALL)
    note(c, 13.3, 8.65)
    y, x = 5.25, 8.9
    c.rounded_rect(1.5, y - 1.15, 11.6, y + 1.25, 0.4, fill=tint(SMALL, 0.88), color=tint(SMALL, 0.4), width=1.1)
    at = message(c, x, y, BACTERIUM, 16, frames=False, faded=[k for k in range(len(BACTERIUM)) if k < 4 or 9 < k < 16 or k > 18])
    end(c, at[0] - 0.4, y - 0.2, "5", "left")
    end(c, at[-1] + 0.4, y - 0.2, "3", "right")
    a = BACTERIUM.index("AGGAGG")
    for k, q in enumerate(partner("AGGAGG", rna=True)):
        u = at[a + k]
        c.polygon([(u - 0.18, y + 0.3), (u + 0.18, y + 0.3), (u + 0.18, y + 0.74), (u - 0.18, y + 0.74)], fill=FILL[q], color="white", width=0.6)
        words(c, u, y + 0.52, q, colour=SIGN[q])
    c.path([(at[a] - 0.45, y + 0.8), (at[a + 5] + 0.25, y + 0.8), (at[a + 5] + 0.75, y + 0.95), (at[a + 5] + 1.1, y + 1.6), (at[a + 5] + 0.4, y + 1.95)], color=SMALL, width=2.4, smooth=True)
    lines(c, 2.6, 7.65, ["the end of the long RNA", "of the small half"], colour=SMALL)
    p = trna(c, x, y, "P", "AUG", 0.78, ONE)
    c.circle((p[0], p[1] + 0.2), 0.27, fill=tint(PROTEIN, 0.6), color=PROTEIN, width=1.0)
    words(c, p[0] + 0.45, p[1] + 0.25, "Met", "right")
    words(c, x, y - 0.75, "place P")
    words(c, 0.1, 3.3, "in an animal", "right", SMALL)
    y, x = 1.05, 9.0
    ribosome(c, 2.5, y, 0.62, upper=False)
    c.segment((0.75, y - 0.24), (6.3, y - 0.24), color=RNA, width=2.2)
    c.circle((0.75, y - 0.24), 0.17, fill=RNA, color="white", width=0.7)
    at = message(c, x, y, ANIMAL, 8, frames=False, faded=[k for k in range(len(ANIMAL)) if not 8 <= k <= 10])
    end(c, at[-1] + 0.4, y - 0.2, "3", "right")
    c.arrow((3.6, y + 1.05), (7.7, y + 1.05), color=SMALL, width=2.0)
    words(c, 5.4, y + 1.4, "walks to the first AUG", colour=SMALL)
    words(c, 0.75, y - 0.75, "cap")
    words(c, at[9], y - 0.65, "letters 60 to 62")
    _ = EDGE, GREY, STEP
