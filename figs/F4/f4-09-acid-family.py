"""F4, Chapter 9, fig:grp-acid-family. Acid, ion, ester and amide on one frame."""

from _f4_groups import KINDS, bent, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

ROW = ((bent(has(molecules.structure("structures/acetic-acid.yaml"), "acid"), 30, 90, -30), "acid", "acid", "ethanoic acid", "oic acid", "acetic acid"),
       (bent(has(molecules.structure("structures/ethanoate.yaml"), "salt"), 30, 90, -30), "salt", "ion", "ethanoate", "oate", "acetate"),
       # atoms of the ester: 1 and 2 the chain, 3 the O between, 4 the C of the C=O, 5 its CH3, 6 its O
       (bent(has(molecules.structure("structures/ethyl-acetate.yaml"), "ester"), 210, 150, 210, 150, 90), "ester", "ester", "ethyl ethanoate", "oate", "ethyl acetate"),
       (bent(has(molecules.structure("structures/acetamide.yaml"), "amide"), 30, -30, 90), "amide", "amide", "ethanamide", "amide", "acetamide"))


@figure("f4-09-acid-family", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four skeletons with the same CH3 and C=O. Ethanoic acid has OH, the ethanoate ion has O with a minus sign, ethyl "
            "ethanoate has O with a chain of two carbons, and ethanamide has NH2. Under each stands its old name: acetic "
            "acid, acetate, ethyl acetate, acetamide.")
def acid_family(c):
    page(c, FULL, 1.75)
    for k, (mol, kind, word, name, tail, old) in enumerate(ROW):
        x = 1.75 + 3.33 * k
        c.text((x, 4.1), rf"\strut {word}", color=KINDS[kind].colour)
        marked(c, mol, (x + 0.1, 2.55), bond=0.78, r=0.23)
        ending(c, (x, 1.0), name, tail, kind)
        c.text((x, 0.45), rf"\strut {old}", color="mutedtext")
