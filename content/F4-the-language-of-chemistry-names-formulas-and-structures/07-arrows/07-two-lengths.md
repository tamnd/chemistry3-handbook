---
title: Two Lengths in an Acid and an Ion
---

**A lab on paper.** You need the tables below and a calculator with a square root, or a spreadsheet. The numbers come from three crystals that were measured with X-rays [@cod2008187; @cod7229207; @cod7229205]. A program checked the arithmetic, and no person has done the lab yet.

## The question

In @sec:arr-two-drawings we wrote $\leftrightarrow$ between two drawings of the acetate ion, and the reason was one crystal in which both bonds are equal. But in that crystal the two oxygen atoms are twins by symmetry, so they had no other choice. A fair test needs a crystal in which they could be different. And the acid belongs in the same test.

Write a guess first. By how many picometres will the two bonds from carbon to oxygen differ in the acid? And in the ion?

::: lab lab:arr-two-lengths (Which one needs two drawings?) {kind=data data=acetate-bonds}

**The crystals.** An X-ray crystal structure is a box that repeats, with a list of places in it. The place of an atom is given by three fractions $x$, $y$ and $z$: how far to go along each edge of the box. All edges here are in picometres.

*Crystal 1, acetic acid* at 40 K. The edges are $a = 1315.1$, $b = 392.3$ and $c = 576.2$, and all angles of the box are 90°.

*Crystal 2, ethylammonium acetate*, a salt, at 100 K. The edges are $a = b = 693.35$ and $c = 1073.67$. The angle between $a$ and $b$ is 120°, and the other two are 90°.

| Crystal | Atom | $x$ | $y$ | $z$ |
| --- | --- | --- | --- | --- |
| 1, the acid | C | 0.33529 | 0.7020 | 0.1697 |
| 1 | first O | 0.37352 | 0.8885 | 0.0000 |
| 1 | second O | 0.24694 | 0.6109 | 0.1702 |
| 2, the ion | C | 0.3148 | 0.3135 | 0.0266 |
| 2 | first O | 0.3044 | 0.4693 | −0.0289 |
| 2 | second O | 0.3205 | 0.1592 | −0.0309 |

**Your work.**

1. **The box with right angles.** Take the first oxygen atom of the acid. Subtract the fractions of carbon from those of oxygen, and multiply each difference by its edge. You get three lengths $p$, $q$ and $r$ along the edges. The bond is $\sqrt{p^2 + q^2 + r^2}$.
2. **The other bond.** Do the same for the second oxygen atom of the acid.
3. **The slanted box.** In crystal 2 the edges $a$ and $b$ make an angle of 120°, and the rule becomes $\sqrt{p^2 + q^2 - p\,q + r^2}$. Mind the signs of $p$ and $q$. Compute both bonds of the ion.
4. **Two differences.** By how much do the two bonds differ in the acid, and by how much in the ion?
5. **The honest error.** The authors give each length with an uncertainty of about 0.2 pm. A difference of two such lengths is uncertain by about 0.3 pm. Which of your two differences is larger than this error?
6. **Decide.** For which of the two do you need $\leftrightarrow$, and which one is told well by a single drawing? Which oxygen atom of the acid has the hydrogen atom?
7. **A salt that disagrees.** In a third crystal, hydroxylammonium acetate, the authors found 124.62 and 128.12 pm for the acetate ion. The uncertainty is 0.11 pm for each. Does this ion still need two drawings? What could have made its bonds unequal?

:::

## Compare

Finish your own work first. @fig:arr-lengths has all the results.

::: figure fig:arr-lengths {fig=f4-07-lengths-in-four-crystals width=1}
The two bonds from carbon to oxygen in four crystals. The uncertainty is smaller than the dots. The lithium salt is the one of Section 7.2 [@cod4500141].
:::

- **The acid.** For the first oxygen atom $p = 50.3$, $q = 73.2$ and $r = -97.8$, and the bond is 132.1 pm. For the second one $p = -116.2$, $q = -35.7$ and $r = 0.3$, and the bond is 121.6 pm.
- **The ion.** For the first oxygen atom $p = -7.2$, $q = 108.0$ and $r = -59.6$, and the bond is 126.7 pm. For the second one $p = 4.0$, $q = -107.0$ and $r = -61.7$, and the bond is 125.3 pm. With all the digits of the file it is 125.35 pm.
- **The differences.** 10.5 pm in the acid and 1.4 pm in the ion. Both are larger than the error of 0.3 pm. So the bonds of this ion are not exactly equal, and nobody should tell you that they are.
- **The decision.** The acid has a long and a short bond, and one drawing shows this well. The hydrogen atom sits at the oxygen atom with the long bond. In the ion both bonds lie near 126 pm, about 4 pm away from the short bond of the acid and more than 5 pm from the long one. Neither drawing fits, and you need both of them with $\leftrightarrow$.
- **The salt that disagrees.** Its bonds differ by 3.5 pm, and that is more than 20 times the uncertainty. Still, it is only a third of the difference in the acid. In this crystal the O-H group of a neighbour points at one of the two oxygen atoms, and its hydrogen atom is only about 156 pm away. This oxygen atom has the longer bond. The ion is a little on the way to being an acid.

This is a good lesson about the sign. The arrow $\leftrightarrow$ promises that no single drawing is enough. It does not promise that the two drawings count for the same amount. In a free ion they do, because nothing tells the two oxygen atoms apart. In a crystal the neighbours can.

## Change one thing

- Suppose the ion did jump between the two drawings, and suppose the X-rays saw the mean. Which mean would you expect from the two bonds of the acid? How far is it from the mean of the ion? Why can this one number not settle the question?
- In the acid the carbon atom of the $\ce{CH3}$ group is at $x = 0.41068$, $y = 0.6160$ and $z = 0.3537$. Compute the length of the C-C bond, and compare it with the two others.
- Look for another acetate in the open database of crystals, and write down its two lengths. Which neighbours do the oxygen atoms have?
