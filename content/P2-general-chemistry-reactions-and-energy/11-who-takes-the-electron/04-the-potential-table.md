---
title: One ladder for every pair
---

Think of three cells from zinc, copper and silver, each metal with 1 mol/L of its own ions. Zinc with copper shows 1.10 V. Copper with silver shows 0.46 V. Zinc with silver shows 1.56 V. Add the first two numbers, and you have the third. You could have saved the work of the third cell.

This is no accident. A voltage tells how far an electron falls. An electron that falls from zinc to copper, and then from copper to silver, has fallen the whole way from zinc to silver, and it does not matter that it stopped on the way. So each half has its own height, and a cell shows the difference between two heights, as @fig:ele-ladder-to-voltage draws it. Twenty halves need twenty heights, and not 190 cells.

::: figure fig:ele-ladder-to-voltage {fig=p2-11-ladder-to-voltage width=0.8}
Voltages are distances, and distances add. Minus stands at the top on purpose, because an electron falls toward plus.
:::

## Where is zero? {#sec:ele-zero}

Mountains are measured from the sea, and somebody had to choose the sea. A cell always gives a difference, so no meter can tell you the height of one half by itself. Chemists agreed on one half and called its height zero. It is the half of hydrogen:

$$ \ce{2H+ + 2e- -> H2} $$

Hydrogen is a gas, and you cannot fix a wire to a gas. The trick is a sheet of platinum. It stands half in acid and half in hydrogen, as in @fig:ele-hydrogen-electrode, and it takes no part itself. It only gives the electrons a place to come and go. With 1 mol/L of $\ce{H+}$ and hydrogen at 1 bar this is the [standard hydrogen electrode]{.idx}.

::: figure fig:ele-hydrogen-electrode {fig=p2-11-hydrogen-electrode width=1}
The zero of the scale, on the left, with copper on the right. The meter shows how far copper is from hydrogen. Hydrogen burns and explodes with air, so this is work for a laboratory with a good hood.
:::

::: definition def:ele-standard-potential (Standard potential) {lean="none: a definition, with nothing to prove"}
The **electrode potential** of a half is the voltage of the cell that has the hydrogen electrode on the left and this half on the right. When each ion has 1 mol/L and each gas 1 bar, it is the standard potential $E^\circ$.
:::

Copper has $E^\circ = +0.339$ V. Zinc has $-0.762$ V, with a minus, because in that cell the electrons go from zinc to hydrogen. "1 mol/L" is a small lie of ours. Ions at this concentration feel each other, and the exact definition corrects for it. The data lab at the end of the chapter shows how.

@fig:ele-potential-ladder has twenty halves. The rungs near the top have electrons to give, and the ones near the bottom pull hard. Sodium metal is a violent giver, and fluorine takes electrons from nearly everything. We did not copy the numbers from a table of voltages. We computed them from the Gibbs energies of the National Bureau of Standards [@wagman1968], and the next section shows how that works.

::: figure fig:ele-potential-ladder {fig=p2-11-potential-ladder width=1 interactive=potential-ladder}
Twenty halves, each at its standard potential at 25 °C. The left side of a rung takes electrons and becomes the right side. The thin lines lead to the names, because many rungs are close together. On the site you choose two of them and read the voltage.
:::

## Reading the ladder {#sec:ele-reading}

By @def:ele-cell-voltage a cell voltage is right minus left, so

$$ E^\circ = E^\circ_\mathrm{right} - E^\circ_\mathrm{left}. $$ {#eq:ele-right-minus-left}

::: example ex:ele-zinc-copper (The most famous cell)
Zinc on the left, copper on the right:
$$ E^\circ = \qty{0.339}{V} - (\qty{-0.762}{V}) = \qty{1.101}{V}. $$
The voltage is positive, so the electrons go from zinc to copper by themselves. Turn the cell around and you get \qty{-1.101}{V}. The electrons still go from zinc to copper. Only our way of looking has changed.
:::

The sign is the answer to the question in the title of this chapter, and @fig:ele-sign-of-the-sum has its three cases.

::: figure fig:ele-sign-of-the-sum {fig=p2-11-sign-of-the-sum width=1}
Three pairs, with the electron on the left at the start. It falls to a lower step by itself. Between equal steps nothing happens. To a higher step it goes only when something pushes it, and Chapter 12 does that.
:::

You can use the ladder without any cell. Think of a strip of one metal in a solution of the ions of another. If the ions stand lower on the ladder than the strip, they take its electrons and settle on it as a coat. Of the sixteen glasses in @fig:ele-metal-displaces six get one. An iron nail that a teacher dips into copper sulfate comes out brown.

::: figure fig:ele-metal-displaces {fig=p2-11-metal-displaces width=0.8}
Four metals, each in four solutions. A coat grows where the ions stand lower on the ladder than the strip. The grid has coats only on one side of its diagonal. A drawing, made from the potentials.
:::

::: pitfall pit:ele-do-not-double (Two electrons do not fall twice as far)
In $\ce{Cu + 2Ag+ -> Cu^2+ + 2Ag}$ the silver half was taken twice. Must its potential be doubled? Then the voltage would be $2 \times 0.799 - 0.339 = 1.259$ V. The meter shows $0.799 - 0.339 = 0.460$ V. A potential is a height. When two people jump from a wall of one metre, the wall is not two metres high. What doubles is the energy, and it has its turn in the next section.
:::

## A molecule on two rungs {#sec:ele-two-rungs}

Hydrogen peroxide is on the ladder twice. It takes electrons in one half and gives them in the other:

$$ \ce{H2O2 + 2H+ + 2e- -> 2H2O} \qquad E^\circ = \qty{1.76}{V} $$
$$ \ce{O2 + 2H+ + 2e- -> H2O2} \qquad E^\circ = \qty{0.69}{V} $$

::: example ex:ele-peroxide (Peroxide against peroxide)
Let the first half take electrons and let the second one run backwards and give them. The sum is
$$ \ce{2H2O2 -> 2H2O + O2} \qquad E^\circ = \qty{1.76}{V} - \qty{0.69}{V} = \qty{1.07}{V}. $$
The voltage is positive. One molecule of peroxide can take the electrons of the next one, and the pair ends as water and oxygen.
:::

So every bottle of peroxide in every pharmacy is on its way to become water. Yet you can buy one and use it a year later. The ladder tells you which way is down. It does not tell you how fast anything falls. Speed is the matter of Chapter 6, and Chapter 7 shows what a drop of blood does to the same bottle.

Now we can judge the coins at the start. If the $\ce{H+}$ of the vinegar takes the electrons of the zinc, the distance is from $-0.76$ V to 0, and a layer gives at most about 0.76 V. The museum found a little more than 0.6 V. If oxygen took them, the fall would be almost 2 V. So the ladder points at $\ce{H+}$, but it cannot settle the case, since vinegar is far from 1 mol/L of $\ce{H+}$ and oxygen is slow. Section 11.6 comes back to this.

::: check chk:the-potential-table
1. A cell has magnesium on the left and silver on the right, both under standard conditions. What is $E^\circ$, and which metal gets thinner?
2. Which of the metals zinc, iron, copper and silver should dissolve in acid and set hydrogen free?
3. You bubble chlorine into a solution of potassium bromide. Does the ladder allow bromine to form? Write the equation and the voltage.
4. Somebody chooses the copper half as the new zero of the ladder. What happens to the potential of zinc, and what happens to the voltage of the cell with zinc and silver?
:::

A long fall of an electron gives a strong push. You met another measure of push in Chapter 4, the Gibbs energy, and it had nothing to do with wires. Are they the same thing in two units?
