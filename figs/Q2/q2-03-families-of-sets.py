"""Q2, Chapter 3, fig:bas-families. Three families of sets."""
from _q2_03 import FULL, HYBRID, INK, SLOPE, figure, page, printed


@figure("q2-03-families-of-sets", size=(FULL, 1.7), kind="drawing",
        alt="A table of three families. Pople: 6-31G*, 6-311++G**; made for HF; you count digits after the hyphen, 2 or 3. Dunning: cc-pVDZ, cc-pVTZ, cc-pVQZ; made for correlation and for going to the limit; read D, T, Q, 5. "
            "Weigend and Ahlrichs: def2-SVP, def2-TZVP, def2-QZVP; made for nearly all elements; read SV, TZ, QZ.")
def families(c):
    page(c, FULL, 1.7)
    body = [("Pople", "6-31G*, 6-311++G**", "a small price by HF", "31: two, 311: three"), ("Dunning", "cc-pVTZ, cc-pVQZ", "the way to the limit", "D, T, Q, 5"),
            ("Weigend, Ahlrichs", "def2-SVP, def2-TZVP", "nearly all elements", "SV: two, TZ, QZ")]
    printed(c, 0.05, 4.15, (3.0, 3.75, 3.4, 3.2), ("family", "examples", "made for", "how to read the size"), body, step=0.95, colours=(INK, HYBRID, SLOPE), left=(0, 1, 2, 3))
