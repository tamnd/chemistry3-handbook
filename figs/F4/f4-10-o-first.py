"""F4, Chapter 10, fig:rin-o-first. Which atom of a ring is number 1 when there are two different ones."""

from chb.figlib import FULL, figure, molecules

from _f4_hetero import inside, places, tip, way
from _f4_ring import COUNT, MARK, MINUS, molecule, page
from _f4_tags import tag

SHOWN = (("1-4-oxathiane", "1,4-oxathiane", "O before S", 5.35), ("thiazole", "1,3-thiazole", "S before N", 8.35), ("morpholine", "1,4-oxazinane", "O before N", 11.6))
MOLS = [molecules.structure(f"structures/{n}.yaml") for n, *_ in SHOWN]
WAYS = [way(m) for m in MOLS]
assert [places(m, w) for m, w in zip(MOLS, WAYS, strict=True)] == [[1, 4], [1, 3], [1, 4]]
assert [[m.atoms[w[k - 1] - 1].symbol for k in places(m, w)] for m, w in zip(MOLS, WAYS, strict=True)] == [["O", "S"], ["S", "N"], ["O", "N"]]


@figure("f4-10-o-first", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="On the left the order from top to bottom: oxygen, oxa; sulfur, thia; nitrogen, aza. Beside it three rings. In 1,4-oxathiane oxygen is 1 "
            "and sulfur is 4. In 1,3-thiazole sulfur is 1 and nitrogen is 3. In 1,4-oxazinane, which is morpholine, oxygen is 1 and nitrogen is 4.")
def o_first(c):
    page(c, FULL, 1.95)
    for k, (atom, part) in enumerate((("O", "oxa"), ("S", "thia"), ("N", "aza"))):
        y = 3.6 - 1.05 * k
        tag(c, 0.75, y, rf"\textbf{{{atom}}}", 0.75, COUNT)
        tag(c, 1.5, y, rf"\textit{{{part}}}", 1.0)
    c.arrow((0.4, 4.2), (0.4, 1.5), color="muted", width=1.0)
    c.text((1.6, 0.75), r"\strut first to last", color="mutedtext")
    for mol, w, (_, name, note, x) in zip(MOLS, WAYS, SHOWN, strict=True):
        d = molecule(c, tip(mol, w[0], w), (x, 2.9), bond=0.9, around=w)
        inside(c, d, {n: str(k) for k, n in enumerate(w, 1)}, w, {n: MINUS if k in places(mol, w) else "mutedtext" for k, n in enumerate(w, 1)})
        c.text((x, 1.0), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {note}", color="mutedtext")
