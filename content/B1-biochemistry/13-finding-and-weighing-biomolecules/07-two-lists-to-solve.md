---
title: Two Lists to Solve
---

These two labs need a pencil and a calculator. The numbers in the first columns look like measurements. They are not: a program computed them from real sequences and added a small error to each, the same size as that of a good instrument. We say so because you should know it of each number that you get. No person has done these labs yet.

::: lab lab:wgh-lysozyme-peaks (Are the four bridges closed?) {kind=data data=B1/lysozyme-peaks}

**The question.** The chain of lysozyme from hen's egg has eight cysteines [@uniprotlysozyme2026]. If each keeps its hydrogen atom, the mean mass of the protein is 14,313.18. Each bridge that closes takes two hydrogen atoms away, 2.016 together. How many bridges has the protein in the tube?

Here are six peaks of one family. The heights have no unit. They only show which peaks are strong.

| Peak | $m/z$ | Height |
| --- | --- | --- |
| a | 1789.12 | 8 |
| b | 1590.45 | 42 |
| c | 1431.44 | 93 |
| d | 1301.51 | 85 |
| e | 1193.09 | 32 |
| f | 1101.35 | 5 |

1. *Guess first.* Four bridges change the mass by about 8 in 14,000. Do you think that you can see this with these numbers? Write down yes or no.
2. *Find one charge.* Take the peaks b and c and use @eq:wgh-charge.
3. *Give each peak its charge.* Neighbours differ by one.
4. *Compute the mass from each peak* with @eq:wgh-mz, with two digits after the point.
5. *Take the mean,* and look how far the six values lie from it.
6. *Decide.* Compute the mass with no, one, two, three and four bridges. Which one fits?

| Peak | Charge | Mass |
| --- | --- | --- |
| a | | |
| b | | |
| c | | |
| d | | |
| e | | |
| f | | |

:::

## Compare: the bridges {#sec:wgh-compare-bridges}

*The charge.* $z_b = (1431.44 - 1.0073)/(1590.45 - 1431.44) = 1430.43/159.01 = 9.00$. So b has 9 protons, c has 10, a has 8, and f has 13.

*The masses* are 14,304.90, 14,304.98, 14,304.33, 14,305.53, 14,304.99 and 14,304.46. The mean is 14,304.87, and the values lie about 0.4 around it.

*The candidates* are 14,313.18 with no bridge, 14,311.16 with one, 14,309.15 with two, 14,307.13 with three and 14,305.12 with four. The mean lies 0.25 from the last one and 2.3 from the one before. All four are closed.

*What you have done.* You have seen eight hydrogen atoms missing in a molecule with nearly two thousand atoms. No single peak was needed to be better than one part in ten thousand. And you did not see *which* cysteine holds which. The mass counts the bridges, and it says nothing on their places.

## Change one thing: the bridges {#sec:wgh-change-bridges}

Somebody opens all bridges before the measurement, and then an oxygen atom sits on one methionine of each molecule. That adds 15.995. Where does peak c stand now? Can you tell this protein from one with closed bridges and *no* oxygen by peak c without the others, if your instrument is sure to 0.1?

::: lab lab:wgh-ubiquitin-pieces (Whose ubiquitin?) {kind=data data=B1/ubiquitin-pieces}

**The question.** Ubiquitin is one of the most even proteins that we know. Between you and a yeast cell, only three of its 76 residues differ. Can a list of twelve masses tell the two apart? A third candidate is a small plant, thale cress.

The protein was cut with trypsin. Each piece carries one proton, and the masses are those of the lightest isotopes.

| | | | |
| --- | --- | --- | --- |
| 133.055 | 234.153 | 288.205 | 503.280 |
| 519.314 | 648.412 | 717.351 | 781.425 |
| 1039.516 | 1067.617 | 1081.554 | 1763.889 |

These pieces are the same in all three organisms: GG 133.061, LR 288.203, IQDK 503.282, TLTGK 519.314, LIFAGK 648.408, QLEDGR 717.353, MQIFVK 765.433, EGIPPDQQR 1039.517 and ESTLHLVLR 1067.621. Three pieces are different [@uniprotubiquitin2026]:

| Piece | Human | Baker's yeast | Thale cress |
| --- | --- | --- | --- |
| short | AK 218.150 | SK 234.145 | AK 218.150 |
| middle | TLSDYNIQK 1081.552 | TLSDYNIQK 1081.552 | TLADYNIQK 1065.558 |
| long | TITLEVEPSDTIENVK 1787.927 | TITLEVESSDTIDNVK 1763.891 | TITLEVESSDTIDNVK 1763.891 |

1. *Tick off* every mass of the list that belongs to a piece which all three have. Allow 0.02 to each side.
2. *What is left?* Compare it with the second table.
3. *Name the organism.* How many of your masses decide the matter? How many say nothing?
4. *One mass is still without a piece.* Which one? Look for a piece that is lighter by 15.995, the mass of one oxygen atom.

:::

## Compare: the twelve pieces {#sec:wgh-compare-pieces}

*Common to all* are eight masses: 133.055, 288.205, 503.280, 519.314, 648.412, 717.351, 1039.516 and 1067.617. They say that it is a ubiquitin, and they do not say whose.

*What decides.* 1763.889 is TITLEVESSDTIDNVK, so it is not human. 1081.554 is TLSDYNIQK, so it is not the cress. Two pieces are enough, and one more says it at a single blow: 234.153 is SK, and among these three only yeast has it. The tube had ubiquitin of baker's yeast.

*The one without a piece* is 781.425. It is $765.433 + 15.995 = 781.428$, so the piece MQIFVK with one oxygen atom more. The sulfur of methionine takes up oxygen in the air with ease, and this happens often to the first residue of a chain.

*What you have done.* You have named an organism by three masses out of twelve. Turn it round as well: if these three pieces had been lost, you would have said "ubiquitin" and nothing else, and you would have been right.

## Change one thing: the twelve pieces {#sec:wgh-change-pieces}

Suppose that your instrument is sure only to 1 and not to 0.02. Can you still choose among the three candidates? And what would you lose, if nobody had told you beforehand that the protein is a ubiquitin?
