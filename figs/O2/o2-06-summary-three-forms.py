"""O2, Chapter 6, fig:alp-summary. Ketone, enol and enolate of ethanal, and the number of each side of the triangle."""

import math

import numpy as np
from _o2 import page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape
from _o2_06 import CENTRE, ENOL, ENOL_INK, ETHANAL, ETHENOL, KETO_INK, PKA, forms

from chb.figlib import FULL, figure

H = 2.75
ION = shape("enolate of ethanal", "C=C([H])[O-]", [(-S, -0.5), (0, 0), (S, -0.5), (0, 1)])
KE = 5.8e-7
KETO_ACID = PKA["ethanal"][0]
ENOL_ACID = KETO_ACID + math.log10(KE)



def balance(c, p, q, e=0.06, head=0.17):
    """The sign of a balance from p to q, at any angle: two arrows with half of a head each."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    for a, b, v, m in ((p, q, u, n), (q, p, -u, -n)):
        c.path([a + e * m, b + e * m, b + e * m - head * v + 0.6 * head * m], color="ink", width=1.0)


@figure("o2-06-summary-three-forms", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A triangle. At the lower left the keto form of ethanal, at the lower right the enol, at the top the enolate. Between keto form and enol stands a constant of 5.8 times ten to the minus seven. "
            "The side from the keto form to the enolate has the acid number 16.7, the side from the enol to the enolate has 10.5. A proton leaves on both ways up.")
def three(c):
    page(c, FULL, H)
    forms(c, ETHANAL, 2.0, 1.6, 0.82, 1)
    forms(c, ETHENOL, 11.4, 1.6, 0.82, 5)
    middle(c, ION, 6.73, 5.55, 0.82)
    say(c, 2.0, 0.35, r"\textbf{keto form}", KETO_INK)
    say(c, 11.4, 0.35, r"\textbf{enol}", ENOL_INK)
    say(c, 6.73, 4.2, r"\textbf{enolate}", CENTRE)
    for p, q in (((3.9, 1.5), (9.6, 1.5)), ((3.0, 2.9), (5.1, 4.7)), ((10.3, 2.9), (8.35, 4.7))):
        balance(c, p, q)
    say(c, 6.73, 1.85, r"\(K_{\mathrm{E}} = 5.8 \times 10^{-7}\)")
    say(c, 6.73, 1.1, "one in 1.7 million", "mutedtext")
    say(c, 3.75, 4.3, f"{KETO_ACID:.1f}", KETO_INK, "left")
    say(c, 9.65, 4.3, f"{ENOL_ACID:.1f}", ENOL_INK, "right")
    say(c, 3.75, 3.85, "a proton leaves", "mutedtext", "left")
    say(c, 9.65, 3.85, "a proton leaves", "mutedtext", "right")
