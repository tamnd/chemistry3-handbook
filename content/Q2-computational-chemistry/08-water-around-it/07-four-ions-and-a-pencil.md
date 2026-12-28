---
title: Four ions and a pencil
---

**An activity on paper.** It takes about 40 minutes, for one person or for two. No person has tried it for us yet.

## The question

In @sec:sur-radius the ball of Born came out well for negative ions and badly for positive ones, and the reason seemed to lie in the radius. Is this a rule that you can *use*? You make a rule from five ions, and then you test it on four others that had no part in it.

::: lab lab:sur-ball-with-a-calculator (A rule for the radius, and its test) {kind=activity materials=none}

You need a pencil, squared paper and a calculator. You handle numbers only.

For a ball with one charge in $\ce{H2O}$, @eq:sur-born becomes one short line:
$$ \Delta G = -\frac{68\,580}{r}\ \text{kJ/mol}, \qquad r\ \text{in pm}. $$

**Guess.** Will your rule bring the four new ions within 5, 20 or 50 kJ/mol of the published values? Write it down.

**Make the rule.**

1. Take the five ions of @sec:sur-radius. For each one, subtract the radius of the crystal from the last column of the printed table. You get the *extra* that the ball needs.
2. *Draw* the five extras against the radius of the crystal. Use one mark for positive ions and another for negative ones.
3. Write a rule in words for each kind. It may be one number, or a line that climbs.

**Use it.** The sheet of @fig:sur-lab-sheet has four new ions with their radii in a crystal.

4. For each new ion, compute the gain with the plain radius of the crystal.
5. Compute it again with your rule.
6. *Fold your sheet* so that the numbers of step 4 and step 5 stay as they are. Now turn to the comparison below.

**Think.**

7. Compute the mean size of your four errors, once without your rule and once with it.
8. Your rule was made from ions between 76 and 181 pm. Which of the four new ions lie outside its range? Would you trust it for a much larger ion?
9. What would you do with an ion that has two charges?

:::

::: figure fig:sur-lab-sheet {fig=q2-08-lab-ball-with-a-calculator width=1}
The sheet. The radii are those of ions with six neighbours in a crystal [@shannon1976; @shannonpymatgen2023]. The two empty columns are yours.
:::

## Compare

Do your own work first. These are our numbers, in kJ/mol.

| Ion | Plain radius | Rule A | Rule B | Published, two collections |
| --- | ---: | ---: | ---: | ---: |
| $\ce{Rb+}$, 152 pm | −451 | −293 | −272 | −276 and −275 |
| $\ce{Cs+}$, 167 pm | −411 | −275 | −251 | −253 and −250 |
| $\ce{Br-}$, 196 pm | −350 | −333 | −333 | −346 and −315 |
| $\ce{I-}$, 220 pm | −312 | −298 | −298 | −311 and −275 |

*Rule A* takes one number for each kind: 82 pm more for a positive ion, and 10 pm more for a negative one. *Rule B* sees that the extra of the positive ions climbs, 68, 84 and 93 pm, and puts a line through these three points. It gives 100 pm for rubidium and 106 pm for caesium, and the 10 pm for the negative ions stay. The published values are from the same two collections as before [@joung2008].

*The errors*, against the mean of the two collections: 93 kJ/mol in the mean with the plain radius, 12 with Rule A, and 3 with Rule B. So a rule with two numbers takes away most of the error, and the four ions had no part in making it. For the negative ions the two collections lie 31 and 36 apart. Both rules hit the gap between them, and nobody can ask for more.

*The range.* Bromide and iodide are larger than all five ions of the rule. Rubidium and caesium lie between 76 and 181 pm, but they are larger than potassium, the largest *positive* ion of the five. If your rule treats the two kinds apart, all four new ions lie outside its range.

*Is Rule B good physics?* Be careful. It has a line through three points and goes beyond the last one. Here it worked. The reason behind the 82 pm is real: the oxygen atom of the solvent cannot come closer than its own size. That the extra should climb with the ion follows from nothing in this chapter.

*Two charges.* The formula says four times the gain. But a double charge pulls the first layer in more strongly, so the extra will be smaller. None of your ions can tell you by how much. A rule from ions with one charge is a rule for ions with one charge.

You have now done by hand what the makers of a solvent model do with a computer. They turned a small number of radii until many measured values came out right. And they had to ask your question of step 8 as well.
