---
title: Summary
---

A friend on the phone drew caffeine from 28 words, and you know now how that works. A line is a walk through the list of atoms and bonds. Three more codes stand beside it, and @fig:smi-summary sorts the four by what they do.

::: figure fig:smi-summary {fig=f4-12-summary-describe-or-point width=1}
Codes that describe and codes that point, for one substance. The arrows say who can make which from which.
:::

- *The list.* Atoms with numbers and bonds between them are enough to draw a molecule. Lengths, angles and turns of a chain are not in it, and neither are the hands.
- *Walk and write.* Neighbours in a SMILES are neighbours in the molecule. `=` and `#` are the double and the triple bond, and a round bracket is a side trip.
- *Hydrogens.* A bare letter is filled up with them. In square brackets nothing is added.
- *Rings.* Cut one bond, and give both ends the same digit. A molecule with $n$ atoms and $m$ bonds needs $m - n + 1$ cuts. Small letters stand for a ring like benzene.
- *Hands.* Look from the neighbour that comes first. With `@` the others go round against the clock, with `@@` they go with it. Each exchange of two neighbours changes the sign. The strokes `/` and `\` give the two sides of a double bond.
- *Many lines.* Ethanol has four, aspirin has 304. A canonical line is unique for one program only.
- *InChI.* A program numbers the atoms by fixed rules and writes the formula, the bonds, the hydrogens and the hands in layers. Whoever starts it gets the same line.
- *InChIKey.* 14 letters for formula and bonds, 8 for hands and isotopes, 2 for the kind and the version, 1 for $\ce{H+}$. It cannot be read back.
- *CAS number.* A number from a register. Multiply each digit by its place, counted from the right without the last one. The sum ends in the check digit.

## What each code cannot do

| Code | It fails when | What helps |
| -------- | ------------------------ | ------------------------ |
| SMILES | two people compare letters | compare drawings, or lines from one program |
| InChI | the substance is a complex, a plastic or a mixture | the name, and a description in words |
| InChIKey | two forms differ at a metal, or somebody drew ions and the other bonds | the CAS number, and a look at both drawings |
| CAS number | the right number stands on the wrong page | the formula and the key |

The rules of a line are agreements, and another community could agree on others. The count of cuts is not an agreement. It holds for each molecule, and so does the count in @der:smi-check-digit for each number.

## Five questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. Write three different lines for propan-2-ol. (@sec:smi-branch)
2. What does the 1 in `C1CCCCC1` say, and what does it not say? (@sec:smi-ring)
3. You exchange two neighbours of a centre in the line and want to keep the molecule. What must you do? (@sec:smi-exchange)
4. The middle part of a key is UHFFFAOYSA. What do you know about the source? (@sec:smi-key)
5. Is 50-78-2 a possible CAS number? Which slips would its last digit not find? (@sec:smi-cas)
