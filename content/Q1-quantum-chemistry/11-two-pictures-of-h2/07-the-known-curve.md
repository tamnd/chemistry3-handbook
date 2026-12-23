---
title: The known curve
---

**A lab on paper.** You need the table, a calculator and squared paper. The five functions are our own calculation, and a program compared their lowest places with published values. The known curve is copied from a paper [@pachucki2010]. No person has done the lab yet.

## The question

You are asked to judge five approximations. One number for each would be handy, and it would be unfair. How do you judge a *curve*?

::: lab lab:pic-the-known-curve (Five functions before a judge) {kind=data data=h2-five-functions}

**The table.** Distances are in bohr and energies in hartree. Two free atoms have −1.

| $R$ | Known | One orbital, unchanged | One at each atom, unchanged | One orbital, best size | One at each atom, best size | Mixture, best size |
| --: | --: | --: | --: | --: | --: | --: |
| 1.0 | −1.1245 | −0.9859 | −0.9964 | −1.0799 | −1.0886 | −1.0937 |
| 1.2 | −1.1649 | −1.0594 | −1.0720 | −1.1197 | −1.1290 | −1.1362 |
| 1.4 | −1.1745 | −1.0909 | −1.1055 | −1.1282 | −1.1390 | −1.1478 |
| 1.6 | −1.1686 | −1.0991 | −1.1157 | −1.1209 | −1.1344 | −1.1440 |
| 1.8 | −1.1551 | −1.0938 | −1.1130 | −1.1055 | −1.1227 | −1.1325 |
| 2.0 | −1.1381 | −1.0808 | −1.1036 | −1.0863 | −1.1080 | −1.1177 |
| 3.0 | −1.0573 | −0.9828 | −1.0417 | −0.9847 | −1.0417 | −1.0470 |
| 4.0 | −1.0164 | −0.8954 | −1.0113 | −0.9074 | −1.0114 | −1.0128 |
| 6.0 | −1.0008 | −0.7951 | −1.0005 | −0.8202 | −1.0005 | −1.0005 |
| 10.0 | −1.0000 | −0.7386 | −1.0000 | −0.7639 | −1.0000 | −1.0000 |

**Your work.**

1. **Draw.** Put the known curve on squared paper, and the five others in other colours. @fig:pic-data-lab has a frame with the known points in it.
2. **Rank before you compute.** Look at your drawing and order the five functions from good to bad. Write the order down.
3. **Depth.** Take the lowest number of each column. How far is it below −1, in electronvolts (1 hartree is 27.21 eV)?
4. **Length.** The best distance lies between the rows. Read it from your curves, and give it in picometres (1 bohr is 52.92 pm).
5. **The end.** How far is each curve from −1 at 10 bohr?
6. **The error along the way.** Compute the function minus the known curve at 1.4, 2, 3, 4 and 6 bohr, for the last three columns. Draw the three errors as curves of their own.
7. **One word each.** Make a table with five rows and three columns: depth, length, end. Write *one word* of judgement in each field, and no number. Then compare with your order from step 2.
8. **A trap.** Somebody computes the depth of the third function as "energy at 10 bohr minus energy at the bottom" and gets 9.9 eV. Is this a mistake in the arithmetic?

:::

::: figure fig:pic-data-lab {fig=q1-11-data-lab-five-functions width=1}
The frame for step 1. The points are the known curve. The five others are for you to draw.
:::

## Compare

Do the eight steps first. Then look here.

| Function | Depth, eV | Length, pm | Error at 10 bohr, eV |
| --- | --: | --: | --: |
| one orbital, unchanged atoms | 2.70 | 85 | 7.1 |
| one at each atom, unchanged atoms | 3.15 | 87 | 0.0 |
| one orbital, best size | 3.49 | 73 | 6.4 |
| one at each atom, best size | 3.78 | 75 | 0.0 |
| mixture, best size | 4.02 | 76 | 0.0 |
| known curve | 4.75 | 74 | |

Your lengths may differ from these by 1 or 2 pm, for they are read between the rows. The program finds 4.03 eV for the mixture, because its lowest place is not in the table.

- **The error along the way**, in electronvolts:

| $R$, bohr | One orbital | One at each atom | Mixture |
| --: | --: | --: | --: |
| 1.4 | 1.26 | 0.96 | 0.73 |
| 2 | 1.41 | 0.82 | 0.56 |
| 3 | 1.98 | 0.43 | 0.28 |
| 4 | 2.97 | 0.14 | 0.10 |
| 6 | 4.91 | 0.01 | 0.01 |

- **Read the errors.** Two of them die out when the atoms go apart. Where the electrons are near each other, a function has much to do, and when they are far apart it has little. The error of one orbital *grows*. This is no missing detail. It is something in the function that is wrong.
- **One word each.** Ours are: shallow, long, wrong; shallow, long, right; fair, right, wrong; fair, right, right; better, right, right. Yours may be other words. Does any function get "bad" in each column?
- **The trap.** The arithmetic is right: $(-0.7639 + 1.1282) \times 27.21 = 9.9$ eV. But the curve is counted from its own wrong end. A depth of 3.49 eV and a depth of 9.9 eV belong to the same function. So before you believe a bond energy from a program, ask: *counted from where?*

**What have you found?** The function with the best size and one orbital has a length that is right to 1 pm. It also has the worst error in the table but one. A single number can praise a bad curve. If a program shows you one good number, ask it for a second one at another place.
