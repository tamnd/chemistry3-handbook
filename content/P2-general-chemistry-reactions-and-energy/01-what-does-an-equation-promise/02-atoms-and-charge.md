---
title: Atoms and charge
---

Take a smaller equation than the one of the glass. Hydrogen burns in air. It takes oxygen and makes water, and nothing else forms. Write the formulas down in this order, and you get a line that is not an equation yet:
<!-- chb:allow Q002 the text shows an equation that is not balanced -->
$$ \ce{H2 + O2 -> H2O} $$

Count the oxygen: two atoms go in and one comes out. Where is the other one? No atom vanishes, so the line is wrong. You can repair it in two ways, and @fig:eqp-subscript-or-coefficient shows both. You take two molecules of water, and then two of hydrogen for them. Or you leave everything as it is and write a small 2 after the O.

::: figure fig:eqp-subscript-or-coefficient {fig=p2-01-subscript-or-coefficient width=1}
Two lines in which all the atoms fit. The first one has two molecules of water. The second one has one molecule of another substance. The molecules are models and not to scale.
:::

Both lines are balanced now. Count them. But the second one no longer speaks about water. $\ce{H2O2}$ is hydrogen peroxide, the liquid that a pharmacy sells to clean a wound, three parts in a hundred parts of water. You came to describe a flame that makes water, and you wrote about something else.

So an equation has two sorts of numbers, and they do different work. The small number inside a formula, the [subscript]{.idx}, says what one molecule is made of. It belongs to the substance, and an experiment has found it. You may not touch it. The large number in front, the [coefficient]{.idx}, says how many of these molecules take part. This is the only number that you may choose.

## What the small numbers count {#sec:eqp-small-numbers}

A molecule is a thing with a shape, and you can count its atoms. @fig:eqp-ethanol-3d is ethanol, the alcohol in wine and in some camping stoves. Its formula is often written $\ce{C2H5OH}$, with the H of the OH group apart from the other five. To count, you put them together again: 2 C, 6 H and 1 O.

::: figure fig:eqp-ethanol-3d {fig=p2-01-ethanol-3d width=0.8 interactive=ethanol-count}
One molecule of ethanol, $\ce{C2H5OH}$, and its atoms sorted. With two molecules you have 4 C, 12 H and 2 O, and it is still ethanol. The shape is calculated.
:::

Two ethanol molecules are $\ce{2C2H5OH}$. The 2 in front multiplies all that follows it, up to the next plus sign or the arrow. It stands for two whole molecules side by side, each with its nine atoms. A molecule with 18 atoms in one piece would be another substance.

In the glass there is a larger molecule, and it answers a question from the first section. Why do three units of soda go with one citric acid? @fig:eqp-citric-acid-3d shows it. At three places the molecule has a group $\ce{COOH}$, and the H of each such group can leave as $\ce{H+}$. One molecule of the acid serves three hydrogencarbonate ions, and three molecules of $\ce{CO2}$ come from it.

::: figure fig:eqp-citric-acid-3d {fig=p2-01-citric-acid-3d width=0.8}
One molecule of citric acid, $\ce{C6H8O7}$. The rings mark the three hydrogen atoms that it gives away in the glass. The other five stay where they are. The shape is calculated.
:::

The three rings are the reason, and the coefficient is only the record of it. But you will see in the next section that you could have found the 3 without knowing any of this. The count of the atoms is enough.

## What is left over stays out {#sec:eqp-left-over}

Real mixtures are seldom in the right ratio. Air around a flame has far more oxygen than the flame takes. Does the extra oxygen go into the equation?

Look at @fig:eqp-unreacted-left-over. The left box has four molecules of hydrogen and four of oxygen. After the reaction there are four of water, and two of oxygen that found no partner. The first line under the boxes says all of this, and it is balanced. But it describes *this box*. Another box with another start would have another line.

::: figure fig:eqp-unreacted-left-over {fig=p2-01-unreacted-left-over width=1}
Hydrogen burns with too much oxygen. The rings mark the oxygen that did nothing. Take it away on both sides, and divide by the largest number that goes into all the coefficients. What is left is the same for each box.
:::

The equation is for the reaction, and not for the box. So first take away what stands on both sides unchanged. Then make the numbers as small as they can be while they stay whole. The result, $\ce{2H2 + O2 -> 2H2O}$, is the same for each box and each flame.

::: misconception mis:eqp-left-over (What is in the box is in the equation)
*"There are 4 $\ce{O2}$ in the picture, so I write 4 $\ce{O2}$."* In a study 156 students got a picture of a box like this one and wrote the equation for it. The two most common mistakes were to include the molecules that did not react, and to mix up subscripts and coefficients. Students who made the second one also did worse when they had to compute an amount [@sanger2005]. The way out is in @sec:eqp-left-over: ask for each molecule in the box whether it changed. If it did not, it stays out.
:::

## The charge must fit too {#sec:eqp-charge}

Now a reaction that you may have seen in school. The teacher hangs a clean copper wire into a clear solution of silver nitrate. Within minutes the wire grows a grey fur of silver, and in the next hour the liquid turns blue. Silver ions become silver metal, and copper metal becomes copper ions. Write that down:
<!-- chb:allow Q003 the text shows an equation whose charge is not balanced -->
$$ \ce{Cu + Ag+ -> Cu^2+ + Ag} $$

Count the atoms. One copper and one silver on the left, one copper and one silver on the right. Is it balanced? Look at @fig:eqp-charge-ledger before you answer.

::: figure fig:eqp-charge-ledger {fig=p2-01-charge-ledger width=1}
The charge on each side of three equations. In the first one the atoms fit and the charge does not. The third one is the glass of this chapter, without the sodium ions.
:::

The left side has one plus charge and the right side has two. Charge does not come from nowhere, and neither do atoms. What went wrong? One copper atom loses two electrons when it becomes $\ce{Cu^2+}$, and one silver ion can take only one. So a second silver ion must come in:

::: reaction rxn:eqp-copper-silver (Silver on a copper wire)
$$
\ce{Cu(s) + 2Ag+(aq) -> Cu^2+(aq) + 2Ag(s)}
$$
:::

Do you doubt that nature is so strict about it? Suppose the first line of the figure were true, and that it made a tenth of a gram of silver. That is \qty{0.000927}{mol}. For each silver atom the glass would keep one plus charge too many. One mole of such charges is $\const[4]{F}$, so that is 89 C in the glass. On a ball of the size of the glass, 10 cm across, 89 C means a voltage of more than $10^{13}$ V. A wall socket has 230 V or less. You would notice.

The two sides of an equation must have the *same* charge. It does not have to be zero. In the third line of the figure each side has three minus charges. Where are the plus charges? They are the sodium ions of the soda. They are in the water before and after, and nothing happens to them. An ion like that is called a [spectator ion]{.idx}. By the rule of the last subsection it stays out. When you put three $\ce{Na+}$ on both sides, you get back the long equation of the first section, in which everything is neutral.

Now we can say what the word "balanced" means, and it has two halves:

::: definition def:eqp-balanced (A balanced equation)
An equation is **balanced** when each element has the same number of atoms on both sides, and the charge is the same on both sides.
:::

You now have a full test for any equation, and it asks three things:

1. Are the formulas right for the substances that are there?
2. Is there the same number of atoms of each element on both sides?
3. Is there the same charge on both sides?

The first question needs chemistry, and no counting can answer it. The other two need only a pencil.

::: check chk:atoms-and-charge
1. How many atoms of each element are in $\ce{3C6H8O7}$?
<!-- chb:allow Q002 the question shows an equation that is not balanced -->
2. A friend sets out to balance $\ce{Na + Cl2 -> NaCl}$ and writes $\ce{Na + Cl2 -> NaCl2}$. What would you tell her? What is right?
3. A box holds 6 molecules of $\ce{CO}$ and 5 of $\ce{O2}$. They react to $\ce{CO2}$ until one of them is used up. What is in the box at the end, and what is the equation?
4. Is $\ce{Al + 3Ag+ -> Al^3+ + 3Ag}$ balanced in atoms and in charge?
<!-- chb:allow Q003 the question shows an equation that is not balanced -->
5. Is $\ce{Fe^3+ + Cu -> Fe^2+ + Cu^2+}$ balanced? Repair it.
:::

So far you have balanced by looking and trying. For hydrogen and oxygen this takes a moment. For citric acid and soda it takes longer, and there is a doubt that trying cannot settle: when you have found one answer, how do you know that there is no other?
