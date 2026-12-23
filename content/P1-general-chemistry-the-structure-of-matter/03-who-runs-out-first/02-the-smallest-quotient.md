---
title: The smallest quotient
---

There are seven slices of bread and two slices of cheese on a table. How many sandwiches can you make?

Two. The bread would be enough for three, but after two the cheese is gone, and three slices of bread are left. Now put four slices of cheese beside the seven slices of bread. This time the bread runs out first, after three sandwiches. There were more slices of bread than of cheese, both times, as you see in @fig:lim-sandwich-boxes. The larger number did not help.

::: figure fig:lim-sandwich-boxes {fig=p1-03-sandwich-boxes width=1}
The same seven slices of bread, and two different ends. On the left the cheese runs out first. On the right the bread runs out first, though there is more of it.
:::

What did you do in your head? You did not compare 7 with 4. You asked each thing the same question: for how many sandwiches are you enough? The bread answers $7/2 = 3.5$, and the cheese answers $4/1 = 4$. The smaller answer ends the work.

Molecules follow the same count. The left box in @fig:lim-ammonia-box has four molecules of nitrogen and six of hydrogen. The reaction is $\ce{N2 + 3H2 -> 2NH3}$, and here it runs as often as it can. The nitrogen is enough for $4/1 = 4$ runs. The hydrogen is enough for $6/3 = 2$ runs. So it runs twice. There were more molecules of hydrogen, and the hydrogen ran out.

::: figure fig:lim-ammonia-box {fig=p1-03-ammonia-box-before-after width=1}
Before and after, when the reaction has run twice. The nitrogen that is left has no partner. Count the atoms: eight of nitrogen and twelve of hydrogen in each box.
:::

## The rule

::: definition def:lim-limiting (The limiting reactant) {lean="none: a definition, with nothing to prove"}
The **limiting reactant** is the reactant that runs out first when a reaction goes as far as it can. It sets how much of each product can form. A reactant that is left over is *in excess*. Many books say *limiting reagent*, and they mean the same thing.
:::

To find it you need two divisions, as with the bread and the cheese.

::: derivation der:lim-smallest-quotient (The smallest quotient ends the reaction)
A reaction takes $a$ molecules of A and $b$ molecules of B each time it runs. We start with the amounts $n_\mathrm{A}$ and $n_\mathrm{B}$ in moles. Let the reaction run $x$ moles of times, that is, $x \times 6.022\times10^{23}$ times. It has then used $a\,x$ of A and $b\,x$ of B, so
<!-- chb:allow U003 a, b and x are counts here, and the registry has other quantities for the three letters -->
$$ n_\mathrm{A} - a\,x \quad\text{and}\quad n_\mathrm{B} - b\,x $$
<!-- chb:allow U003 a, b and x are counts here, and the registry has other quantities for the three letters -->
are left. Neither can be less than nothing. The first is not below zero as long as $x \le n_\mathrm{A}/a$, and the second as long as $x \le n_\mathrm{B}/b$. Both must hold. So the largest possible $x$ is the smaller of the two quotients:
$$ x_\text{max} = \text{the smaller of } \frac{n_\mathrm{A}}{a} \text{ and } \frac{n_\mathrm{B}}{b}. $$ {#eq:lim-smallest}
With this $x$ one of the two is at zero. That one is the limiting reactant. With three or more reactants there is one quotient for each, and the smallest one ends the reaction.
:::

::: lean der:lim-smallest-quotient
**A computer checked this.** Lean is a program that checks a proof, step by step. It took any number of reactants, with any coefficients above zero. It checked that the largest $x$ that takes no amount below zero is the smallest quotient, and that at this $x$ at least one reactant is used up. Lean does not say that a real reaction goes that far.
:::

The quotient is the number of times that the reaction can run if only this reactant counted. Say it in these words, and you never need to learn a rule by heart.

Two warnings belong to it. The rule says how far a reaction *can* go. Some reactions stop earlier, and volume P2 shows why. And the rule says nothing about how fast it goes.

## Back to the five glasses

Now the glasses. The soda has the coefficient 3 and the acid the coefficient 1. Each glass has \qty{0.02381}{mol} of soda, so the quotient of the soda is $0.02381/3 = 0.00794$ mol, or \qty{7.94}{mmol}. One millimole is a thousandth of a mole. For the acid you divide its mass by 192.123 g/mol and then by 1. @fig:lim-quotient-bars has both quotients for each glass.

::: figure fig:lim-quotient-bars {fig=p1-03-quotient-bars width=1}
Amount divided by coefficient, in mmol, for the five glasses. In each pair the shorter bar is filled. It ends the reaction.
:::

Read the picture from left to right. In glass 1, 2 and 3 the bar of the acid is the shorter one. In glass 4 and 5 it is the bar of the soda, and that bar is the same in both. So glasses 4 and 5 must give the same gas, and they do.

| Glass | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Citric acid, g | 0.50 | 1.00 | 1.50 | 2.00 | 3.00 |
| Smaller quotient, mmol | 2.60 | 5.20 | 7.81 | 7.94 | 7.94 |
| Runs out first | acid | acid | acid | soda | soda |
| $\ce{CO2}$, g | 0.344 | 0.687 | 1.031 | 1.048 | 1.048 |

For the last row, take the smaller quotient three times, because each run makes three molecules of gas, and multiply by 44.009 g/mol.

::: example ex:lim-soda-acid (Two glasses with the same soda)
Glass 2 has 2.00 g of soda and 1.00 g of acid. The quotients are
$$ \frac{\qty{0.02381}{}}{3}\ \unit{mol} = \qty{0.00794}{mol} \text{ for the soda}, \qquad \frac{\qty{1.00}{}}{\qty{192.123}{}}\ \unit{mol} = \qty{0.00520}{mol} \text{ for the acid}. $$
The acid is smaller, so it runs out. The gas is $3 \times 0.005205 = 0.015615$ mol, and it weighs $0.015615 \times 44.009 = 0.687$ g.

Glass 5 has the same soda and 3.00 g of acid. The acid now has $3.00/192.123 = 0.0156$ mol, about twice the quotient of the soda. The soda runs out. The gas is $3 \times 0.007936 = 0.02381$ mol, and it weighs 1.048 g. Three times the acid gave about one and a half times the gas.
:::

Now you can settle the vote. Glass 1 is calm because its acid is gone. It still has soda, so more *acid* makes it foam again. Glass 5 is calm because its soda is gone. It has acid that waits, so more *soda* makes it foam again. The two glasses look the same, and they need different powders. A calm glass is not empty. It is a glass in which one thing is missing.

## The bend

Draw the last row of the table against the mass of the acid, as in @fig:lim-bend. You get two straight lines that meet. On the slope each bit of acid makes its own share of gas. On the flat part there is no soda left for it.

::: figure fig:lim-bend {fig=p1-03-bend-in-the-line width=0.86 interactive=limit-lab}
The computed mass of gas for 2.00 g of soda. The numbers are those of the glasses. The bend is at 1.525 g of acid, where both powders run out together.
:::

You have seen the number at the bend before. It is the 1.525 g of @ex:lim-acid-for-soda, the acid that the soda needs. At the bend the two quotients are equal, and nothing is left over. So the bend is a way to measure a recipe. If you did not know the equation, you could find the proportion of the two powders from the graph. You could find the formula of an unknown solid in this way.

## Two roads to one answer

Some people like to ask another question: how much acid does the soda need? For 2.00 g of soda it is 1.525 g. If there is less, the acid runs out. If there is more, the soda does. @fig:lim-two-roads has both roads for glass 2.

::: figure fig:lim-two-roads {fig=p1-03-two-roads width=1}
Two roads from the same masses to the same answer. The upper one compares two quotients. The lower one compares what is needed with what is there.
:::

Take the road that you like. The lower one is short when there are two reactants. The upper one is better for three or more. If a result matters, go both, because an error on one road will not repeat itself on the other.

## Ten grams and ten grams

In your prediction 10 g of iron oxide met 10 g of carbon monoxide. The gas is a poison, and this happens inside a closed steel works and not on a table. On paper it is a good test.

::: example ex:lim-blast-furnace (Iron oxide and carbon monoxide)
The equation is $\ce{Fe2O3 + 3CO -> 2Fe + 3CO2}$. The amounts are
$$ n(\ce{Fe2O3}) = \frac{\qty{10.0}{g}}{\qty{159.687}{g/mol}} = \qty{0.0626}{mol}, \qquad n(\ce{CO}) = \frac{\qty{10.0}{g}}{\qty{28.010}{g/mol}} = \qty{0.357}{mol}. $$
The quotients are $0.0626/1 = 0.0626$ mol and $0.357/3 = 0.119$ mol. The iron oxide is smaller, so it runs out, and carbon monoxide is left over.

The iron is two moles for each run, $2 \times 0.06262 = 0.1252$ mol, and it weighs $0.1252 \times 55.845 = 6.99$ g.
:::

In @fig:lim-furnace-count you see the two heaps compared in three ways.

::: figure fig:lim-furnace-count {fig=p1-03-furnace-count width=1}
Iron oxide and carbon monoxide, 10.0 g of each. The masses are equal. There is almost six times as much carbon monoxide in moles. After the division by the coefficients it is about twice as much. Only the last pair answers the question.
:::

Did you write that the carbon monoxide runs out, because the recipe takes three of it? That is a good thought, and it is half of the way. The three is in the count, but the molecules of carbon monoxide are light, so there are many in 10 g. Did you write that nothing is left, because 10 is equal to 10? Then you compared grams. Neither the mass nor the coefficient decides by itself. Look at the quotient.

::: check chk:the-smallest-quotient
1. A workshop has 11 wheels and 4 frames. How many bicycles can it build, and what is left over? Which two quotients did you compare?
2. In $\ce{2H2 + O2 -> 2H2O}$ there are \qty{4.0}{mol} of hydrogen and \qty{3.0}{mol} of oxygen. Which one is the limiting reactant? How much water can form?
3. In $\ce{4Fe + 3O2 -> 2Fe2O3}$ there is \qty{1.0}{mol} of each. A friend says: "Oxygen has the smaller coefficient, so it runs out first." Is that right?
4. Glass 2 is calm. Then 1.00 g of citric acid is added to it. How much more gas can come?
5. In glass 4 there is \qty{0.0238}{mol} of soda and only \qty{0.0104}{mol} of acid. Why does the soda run out all the same?
:::
