"""S14, Chapter 9, fig:gec-three-names. A map of the names for the forces between molecules."""

from _s14 import MARK, page
from _s14_09 import HOT

from chb.figlib import FULL, figure, tint

BLUE = "#1D4ED8"


@figure("s14-09-three-names", size=(FULL, 2.6), kind="drawing",
        alt="A map. A large frame holds all forces between molecules; some books call all of this van der Waals force. In it are two boxes: the dispersion force, with London "
            "force as a second name, and the dipole-dipole force. Other books say van der Waals force only for the dispersion box.")
def names(c):
    page(c, FULL, 2.6)
    c.rounded_rect(0.3, 0.3, 13.15, 6.3, 0.2, color=HOT, width=1.2, dash="dashed", fill=tint(HOT, 0.96))
    c.text((6.73, 5.85), "all forces between molecules")
    c.text((6.73, 5.35), "some books: ``van der Waals force'' for all of this", color=HOT, size="small")
    c.rounded_rect(0.7, 0.65, 6.85, 4.85, 0.2, color=BLUE, width=1.2, dash="dashed", fill=tint(BLUE, 0.95))
    c.text((3.78, 4.45), "other books: ``van der Waals force''", color=BLUE, size="small")
    c.text((3.78, 4.05), "only for this", color=BLUE, size="small")
    c.rounded_rect(1.1, 1.0, 6.45, 3.6, 0.15, color=MARK, width=1.6, fill="white")
    c.text((3.78, 3.1), "dispersion force", color=MARK)
    c.text((3.78, 2.55), "also: London force", size="small")
    c.text((3.78, 1.95), "ends for a moment", size="small")
    c.text((3.78, 1.5), "all atoms and molecules", size="small")
    c.rounded_rect(7.4, 1.0, 12.75, 3.6, 0.15, color=MARK, width=1.6, fill="white")
    c.text((10.08, 3.1), "dipole-dipole force", color=MARK)
    c.text((10.08, 1.95), "ends that stay", size="small")
    c.text((10.08, 1.5), "only polar molecules", size="small")
