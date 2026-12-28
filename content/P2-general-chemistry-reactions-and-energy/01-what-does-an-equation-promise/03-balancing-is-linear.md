---
title: Balancing is linear
---

A camping stove burns ethanol. The flame takes oxygen from the air and gives carbon dioxide and water. How many molecules of each? You could try numbers until all atoms fit. Let us do something else, and give the four unknown numbers names:

$$ a\,\ce{C2H5OH} + b\,\ce{O2} \longrightarrow c\,\ce{CO2} + d\,\ce{H2O} $$

Now count one element at a time. Each ethanol brings 2 carbon atoms, and each $\ce{CO2}$ carries one away. So $2a = c$. Each ethanol brings 6 hydrogen atoms, and each water carries away two. So $6a = 2d$. The oxygen comes in with both and goes out with both: $a + 2b = 2c + d$.

These are three small equations, and you can solve them in your head. The first gives $c = 2a$. The second gives $d = 3a$. Put both into the third: $a + 2b = 4a + 3a$, so $2b = 6a$ and $b = 3a$. Look at what happened. Everything hangs on $a$. Choose $a = 1$ and the rest is fixed:

::: reaction rxn:eqp-ethanol (The flame of ethanol)
$$
\ce{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}
$$
:::

If you choose $a = 2$, all four numbers double, and you have the same reaction twice. No choice of $a$ can give another ratio. That answers the question from the end of the last section. When you try numbers and find an answer, you do not know whether there is a second one. When you solve the equations, you know.

::: example ex:eqp-ethanol (Ten grams of ethanol)
A stove burns \qty{10.0}{g} of ethanol, with $M = \qty{46.069}{g/mol}$. How much $\ce{CO2}$ forms, and how much oxygen does the flame take?

The amount of ethanol is
$$ \frac{\qty{10.0}{g}}{\qty{46.069}{g/mol}} = \qty{0.2171}{mol}. $$
Each molecule gives two of $\ce{CO2}$ with 44.009 g/mol:
$$ 2 \times \qty{0.2171}{mol} \times \qty{44.009}{g/mol} = \qty{19.1}{g}. $$
Each molecule takes three of $\ce{O2}$ with 31.998 g/mol:
$$ 3 \times \qty{0.2171}{mol} \times \qty{31.998}{g/mol} = \qty{20.8}{g}. $$
The flame takes twice as many grams from the air as from the bottle (@fig:eqp-ten-grams).
:::

::: figure fig:eqp-ten-grams {fig=p2-01-ten-grams width=1}
Ten grams of ethanol and what goes with them. Both bars have the same length, 30.8 g. You pay for the first piece only.
:::

## One table for the whole reaction {#sec:eqp-composition-matrix}

The three small equations have a left side and a right side. We can get rid of this. Count what goes in with a minus and what comes out with a plus. For the ethanol flame you write $-1$, $-3$, $+2$ and $+3$. Such a number with its sign is called a [stoichiometric number]{.idx} and has the symbol $\nu$, the Greek letter nu. Now "as many in as out" becomes "the sum is zero", and all that you know fits into the table of @fig:eqp-composition-matrix.

::: figure fig:eqp-composition-matrix {fig=p2-01-composition-matrix width=1}
The atoms of the ethanol flame. A column is a molecule: go down the grey one and you have an ethanol. A row is an element: go along the framed one and you have all places where hydrogen can be. Each row gives one equation.
:::

Read it in both directions. Down a column you see chemistry, because the numbers are the subscripts of one formula. Along a row you see bookkeeping. The unknown numbers $\nu_1$ to $\nu_4$ stand under the columns.

::: derivation der:eqp-kernel (Balancing as $A\nu = 0$)
Let $a_{\mathrm{EJ}}$ be the number of atoms of the element E in one particle of the substance J. When the reaction runs once, the number of particles of J changes by $\nu_\mathrm{J}$. This changes the number of atoms of E by $a_{\mathrm{EJ}}\,\nu_\mathrm{J}$. Add this up over all substances. No atom is made or lost, so the sum is zero:
$$ \sum_\mathrm{J} a_{\mathrm{EJ}}\,\nu_\mathrm{J} = 0 \quad \text{for each element E.} $$ {#eq:eqp-kernel}
The charge must not change either. It gives one more equation of the same form, with the charge of the particle in place of its atoms. Write the numbers $a_{\mathrm{EJ}}$ as a table $A$ with one row for each element and one for the charge. Then all these equations together are written $A\nu = 0$.

For the ethanol flame, the rows for C, H and O are
$$ 2\nu_1 + \nu_3 = 0, \qquad 6\nu_1 + 2\nu_4 = 0, \qquad \nu_1 + 2\nu_2 + 2\nu_3 + \nu_4 = 0. $$
The first two give $\nu_3 = -2\nu_1$ and $\nu_4 = -3\nu_1$. With these the third is $\nu_1 + 2\nu_2 - 4\nu_1 - 3\nu_1 = 0$, so $\nu_2 = 3\nu_1$. One number stays free. Call it $t$ and put $\nu_1 = -t$. Then every solution is
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = t\,(-1, -3, 2, 3). $$
:::

Equations of this kind, where the unknowns are only multiplied by numbers and added, are called linear. All their solutions together are the [kernel]{.idx} of the table $A$.

::: lean der:eqp-kernel
**A computer checked this.** Lean is a program that checks a proof, step by step. It checked three things here. Four whole numbers balance the ethanol flame exactly when they are a whole multiple of $(-1, -3, 2, 3)$. And for any set of substances, an equation keeps its atoms and its charge exactly when its numbers solve $A\nu = 0$. The third is @prop:eqp-smallest, which comes next. The table $A$ goes in as it is. Lean did not check that ethanol burns to carbon dioxide and water, and not to soot.
:::

## A line in space {#sec:eqp-kernel-line}

You can see the kernel. Let water always take all the hydrogen, so that $d = 3a$. Three numbers are left, and three numbers are a point in space: so many steps along the ethanol axis, so many along the oxygen axis, and so many up for the $\ce{CO2}$. Each equation that somebody could write down is now a point. @fig:eqp-kernel-line shows some of them. Which are balanced?

::: figure fig:eqp-kernel-line {fig=p2-01-kernel-line width=1 interactive=kernel-line}
Each point is an attempt to balance the ethanol flame, written as (ethanol, oxygen, carbon dioxide). Only the points on the line are balanced. The cross at (2, 3, 1) has the right oxygen, 8 atoms in and 8 out. But 4 carbon atoms go in and one comes out.
:::

The balanced points stand on one straight line through the corner. The first point with whole numbers on it is the equation that chemists write. The next ones are the same reaction two times and three times. Is that all, or can another equation in whole numbers hide between them?

::: proposition prop:eqp-smallest (The smallest whole numbers)
Suppose that one number is free, so that the solutions of $A\nu = 0$ form a line. Let $\nu$ be the first point after the corner at which all numbers are whole. Then each solution in whole numbers is $\nu$, taken a whole number of times.

To see it, go along the line to any other solution in whole numbers. Take $\nu$ away from it as often as you can without passing the corner. What is left still lies on the line, its numbers are still whole, and it is nearer to the corner than $\nu$. But $\nu$ is the first such point. So what is left is the corner itself, and nothing remains. On the other side of the corner stands $-\nu$, the same equation read from right to left. No other point has this property.
:::

So nothing hides there. The points between the whole ones mean something too. At (½, 1½, 1) half a mole of ethanol burns, and nobody minds half a mole. Half a molecule would be nonsense, and this is why we choose whole numbers.

## How a program does it {#sec:eqp-row-reduction}

With seven substances the head gives up, and a program does not. It uses the same idea with a fixed order of steps. Three moves change the table and leave its solutions as they are. You may swap two rows. You may multiply a row by a number that is not zero. And you may add to a row a multiple of another one, because zero plus zero is zero. In this way you make zeros, one column after another, until each row has only two numbers left (or a few more, if more than one number is free). @fig:eqp-row-reduction-steps does it for the flame.

::: figure fig:eqp-row-reduction-steps {fig=p2-01-row-reduction-steps width=1}
The table of the ethanol flame on its way to the answer. $R_2$ is the second row, and the arrow says what becomes of a row. The zeros are shaded. All numbers stay whole at each step.
:::

Read table (d) row by row. It says $3\nu_1 + \nu_4 = 0$, then $\nu_2 + \nu_4 = 0$, then $3\nu_3 - 2\nu_4 = 0$. The last column has no zero, so $\nu_4$ is the free number. The smallest one that makes all the others whole is 3. Then $\nu_1 = -1$, $\nu_2 = -3$ and $\nu_3 = 2$. We are back at the same flame.

::: simulation sim:eqp-balance (Balance with whole numbers) {sim=balance}
You give the program a list of formulas, with their charges, and it gives back each solution of $A\nu = 0$. It never uses a decimal number, so nothing is rounded. We tried it on 20 equations with one free number, the glass of this chapter among them. In each of them every atom and every charge came out at exactly zero. One is a line that few people balance by trying:
$$ \ce{K4Fe(CN)6 + 6H2SO4 + 6H2O -> 2K2SO4 + FeSO4 + 3(NH4)2SO4 + 6CO} $$

This is an exercise in counting and nothing to try: carbon monoxide, CO, is a poisonous gas.
:::

## No answer, or too many {#sec:eqp-free-numbers}

The free number decides everything. In the ethanol flame there was one. Can there be none? Forget the water, and ask the program for ethanol, oxygen and carbon dioxide only. The row of hydrogen now says $6\nu_1 = 0$, so there is no ethanol, and then nothing else either. The only solution is that nothing happens. Take this as a message: a substance is missing in your list, or a formula is wrong.

And can there be two? When charcoal burns with too little air, two gases form: carbon dioxide, and carbon monoxide, the poisonous gas of a bad stove. (It has no smell and it kills, so charcoal never burns inside a house or a tent.) There are four substances and only two elements, so there are two rows for four unknown numbers. Two of the numbers are free, and in @fig:eqp-two-free-numbers they are the two directions of the page.

So here is the rule. Count the substances, and take away the rows that say something new. What is left is how many numbers are free. Why "something new"? In a lime kiln $\ce{CaCO3}$ gives $\ce{CaO}$ and $\ce{CO2}$. There are three substances and three rows, and still one number is free. Each oxygen atom sits beside a calcium atom or, in twos, beside a carbon atom. So the row of oxygen is the row of calcium plus twice the row of carbon, and it tells you nothing that the other two have not said.

::: figure fig:eqp-two-free-numbers {fig=p2-01-two-free-numbers width=1}
Carbon that burns to both gases. You may choose the number of $\ce{CO}$ and the number of $\ce{CO2}$ as you like, and the carbon and oxygen follow. All filled points are balanced with whole numbers. Open points need half a molecule of $\ce{O2}$. The straight line holds all points with two $\ce{CO}$ for each $\ce{CO2}$.
:::

The balanced equations fill a plane, and no point is better than another. This is no failure of the method. Two reactions run in the stove at the same time, and the air supply decides how much of each. A single equation for "charcoal burns to $\ce{CO}$ and $\ce{CO2}$" does not exist. Write two.

Sometimes the second free number hides. In a laboratory, hydrogen peroxide drops into a violet solution of permanganate with some acid. The colour goes, and oxygen bubbles up. There are four rows (Mn, O, H and charge) for six substances, and each row says something new, so two numbers are free. Here are two equations. Count them:
$$ \ce{2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O} $$
$$ \ce{2MnO4- + H2O2 + 6H+ -> 2Mn^2+ + 3O2 + 4H2O} $$

Both are balanced, and there is no end of others [@purdue2013]. But only the first is right. The count of atoms cannot tell you this. You need one more fact about the reaction, and here it is where the oxygen gas comes from. Each $\ce{O2}$ is a peroxide molecule that lost its two hydrogens. So there must be as many $\ce{O2}$ as $\ce{H2O2}$, and @fig:eqp-permanganate-peroxide shows that this picks one point from the row. In the second equation two of the three $\ce{O2}$ would have to come from somewhere else.

::: figure fig:eqp-permanganate-peroxide {fig=p2-01-permanganate-peroxide width=1}
Molecules of $\ce{O2}$ that form against molecules of $\ce{H2O2}$ used, for two permanganate ions. Each dot is a balanced equation. The dashed line is the extra fact. They meet at five and five.
:::

So the algebra gives you all that the count of atoms and charge can know, and it tells you when that is not enough. The rest must come from the vessel.

::: check chk:balancing-is-linear
1. Balance the burning of propane, $\ce{C3H8}$, with four letters.
2. A solution of $A\nu = 0$ for hydrogen, oxygen and water is $(-6, -3, 6)$. Which equation do you write?
3. You look for an equation with $\ce{Fe2O3}$, $\ce{CO}$ and $\ce{Fe}$ only. The program finds nothing. Why, and what is missing?
4. How many rows does the table have for $\ce{Cu}$, $\ce{Ag+}$, $\ce{Cu^2+}$ and $\ce{Ag}$? Find the free number.
5. Take the first permanganate equation away from the second. What is left, and is it a reaction that you know?
:::

The free number $t$ looked like a nuisance, something to get rid of by choosing 1. In the next section it becomes the most useful number of the chapter. When a real glass stands on the table, $t$ says how far the reaction has come.
