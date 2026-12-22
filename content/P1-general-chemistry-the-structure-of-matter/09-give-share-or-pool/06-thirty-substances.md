---
title: Thirty substances and two scales
---

**A lab on paper.** You need graph paper, a ruler and a calculator, or a spreadsheet. All the numbers come from the three sources that the page names.

## The question

@sec:bon-triangle gave you a map with two borders, and you had to believe them. Now draw the borders yourself. Can two numbers for each element tell a metal from the rest? How sure is the line, and does it survive when you change the scale?

You also get a new number, a measured one. To let a current flow through a solid, some electrons must be free to move. In a metal they are free. In other solids you must first pay a price for each electron, and its smallest value is the [band gap]{.idx}. We give it in electronvolts for one electron. A solid with a gap of up to 3 or 4 eV counts as a semiconductor, and one with a larger gap as an insulator [@strehlow1973]. A metal has no gap.

::: lab lab:bon-triangle (Draw the border yourself) {kind=data data=triangle-30}

**The elements.** B is the scale of Batsanov, the one of our map [@batsanov2022, Table 1]. T is the scale of Tantardini and Oganov, the one of @fig:bon-ionic-share [@tantardini2021, Figure 1]. At the head of a column B is the scale, and in a row it is boron.

| Element | B | T | Element | B | T | Element | B | T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cs | 0.77 | 1.97 | Al | 1.64 | 2.52 | C | 2.37 | 3.15 |
| K | 0.81 | 2.07 | Zn | 1.64 | 2.26 | S | 2.65 | 3.44 |
| Na | 0.89 | 2.15 | Au | 1.78 | 2.81 | I | 2.68 | 3.20 |
| Li | 0.90 | 2.17 | Ga | 1.83 | 2.43 | N | 2.85 | 3.56 |
| Ca | 1.17 | 2.20 | B | 1.90 | 3.04 | Br | 2.88 | 3.45 |
| Mg | 1.31 | 2.39 | Si | 1.98 | 2.82 | Cl | 2.98 | 3.50 |
| Fe | 1.35 | 2.32 | As | 2.27 | 3.15 | O | 3.32 | 3.78 |
| Cu | 1.48 | 2.86 | P | 2.32 | 3.16 | F | 3.78 | 4.00 |

Batsanov gives iron, copper, gold and arsenic two values each, one for a lower and one for a higher charge of the atom. For the three metals the table has the value of the lower charge. For arsenic it has the one with all outer electrons, as for the other nonmetals.

**The substances.** The number is the band gap in eV [@strehlow1973].

| Group | Substances |
| --- | --- |
| Metals, no gap | Cs, Na, Mg, Al, Fe, Cu |
| A metal with F, Cl, Br or O | CsF 10; LiF 13.6; CaF₂ 10; NaCl 8.97; KBr 7.6; MgO 7.77; Al₂O₃ 9.5 |
| Other solids with a known gap | Mg₂Si 0.6; Si 1.12; I₂ 1.3; GaAs 1.42; SiC 2.2; S₈ 3.82; ZnS 3.87; C (diamond) 5.47; BN 8 (calculated); SiO₂ 11 |
| No value in this source | CsAu (it has a gap); P₄, F₂, Cl₂, CO₂, CF₄, CCl₄ (small molecules, and none of them conducts) |

**Your work.**

1. **The map.** Compute the mean and the difference of the two values on scale B for all 30 substances, and plot them. For an element with itself the difference is zero. Fill the points of the six metals. Write the gap beside each point that has one.
2. **Your border.** All substances with the same *higher* value lie on one straight line. Show this: if the higher value is $m$, the difference is $2(m - \text{mean})$. @fig:bon-lab-one-line has one such line as a pattern. Now choose the $m$ that parts the metals best from the rest. In which range may it lie?
3. **The border of the book.** Draw the line for 2.10 too. Which points does it put on the wrong side? Why would somebody choose this line?
4. **The gap.** Plot the gap against the mean, then against the difference, then against the higher value. Which plot has the least scatter?
5. **Ions or shared pairs.** Chemists call the second group ionic, and ZnS, GaAs, SiC, SiO₂, BN and all the molecules covalent. Look for a border on the *lower* value that parts the two groups. Leave out the metals, $\ce{Mg2Si}$ and CsAu, which belong to neither group. How many stay on the wrong side at best?
6. **The other scale.** Do steps 1, 2 and 5 again with scale T. Which substances changed their place in the order?

:::

::: figure fig:bon-lab-one-line {fig=p1-09-lab-one-line width=1}
One line of step 2. In the three substances on it the higher value is that of chlorine, $m = 2.98$. When the mean goes down by 0.5, the difference goes up by 1. Your border is a line with the same slope at another place.
:::

## The formula that you need

The higher value is the mean plus half of the difference:

$$ \chi_\mathrm{high} = \bar\chi + \tfrac{1}{2}\,\Delta\chi $$ {#eq:bon-lab-high}

To judge a scatter by a number, a spreadsheet has the function CORREL. It gives 1 for points on a rising line and 0 when there is no straight trend.

## Compare

Do your own work first.

- **Your border.** Each $m$ between 1.64 and 1.78 parts all 30 without a mistake. Aluminium stands on one side and gold, in CsAu, on the other. With the second values of iron, copper and gold (1.67, 1.66 and 1.93) the range would be 1.67 to 1.93. So the choice of the charge moves the border too.
- **The border of the book.** The line at 2.10 puts silicon, $\ce{Mg2Si}$ and CsAu among the metals. So your line is better, for these 30. But they hold only six metals, each made of one element. Sproul had 36 metallic substances, and their higher values reached up to 1.88 on this kind of scale. And he left out all substances with mixed bonds, such as those of the metalloids [@sproul2020]. So part of the empty strip around 2.10 is empty because nobody was let in. Whoever chooses the sample has a hand in the border.
- **The gap.** It follows the higher value best (@fig:bon-lab-gap). CORREL gives 0.90 for the higher value, 0.83 for the difference and 0.33 for the mean, with 17 substances each time. Take this as a hint: perhaps the atom that holds its electrons most strongly has the most to say about what an electron must pay to get free. It is no more than a hint. We drew 17 substances at random from these 17, with repeats, 5000 times, and in about 12 of 100 draws the difference did better than the higher value. The authors of the list looked at such rules as well. They found none that is general enough to be of use in practice [@strehlow1973, p. 163]. Iodine shows why. Its atoms hold strongly, and still 1.3 eV is enough.
- **Ions or shared pairs.** One mistake is the best that you can do on scale B. $\ce{Al2O3}$ and ZnS have the same lower value, 1.64, so no line can come between them.
- **The other scale.** Copper crosses over (@fig:bon-lab-two-scales). On scale T it stands above silicon and gold, so no line can part the metals without a mistake. Zinc and gallium move the other way, and at the ionic border at least two substances stand wrong. The gap still follows the higher value, again with 0.90.

::: figure fig:bon-lab-gap {fig=p1-09-lab-gap width=1}
The band gap against the higher of the two electronegativities, scale B. Filled points are metals, with no gap. The grey strip holds every border that parts these 30 substances without a mistake, and the dashed line is the border at 2.10. Gaps from [@strehlow1973].
:::

::: figure fig:bon-lab-two-scales {fig=p1-09-lab-two-scales width=1}
Fifteen elements on two scales, each scale stretched from caesium to fluorine. Where two lines cross, the scales do not agree which of the two elements holds its electrons more strongly. Metals have thick lines.
:::

**How good are the numbers?** All gaps but the one of BN were measured, in 1971 or before. The authors of the list say that they are often uncertain by more than 5 percent. Two methods can differ more. For aluminium oxide the same list has values from 7.0 to 9.9 eV. So trust the order of the points, and not the last digit.

**What stays, and what does not?** Both scales set the salts far away from the metals. Both make the gap grow with the higher value. The place of the border, and the side on which copper stands, belong to the scale and not to nature.

## Change one thing

- Put tungsten on the map. It is a metal. Its value is 1.83 on scale B, for the lower charge as with the other metals. What does your own border say, and what does the one at 2.10 say? Now read step 3 again.
- Leave iodine out and compute CORREL again. How much weight does one point have among 17?
- Silicon and copper swap their places when you change the scale. Think of one measurement that would settle for you which of the two is the metal. You need no electronegativity for it.
