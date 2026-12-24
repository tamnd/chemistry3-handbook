---
title: Too high or too low?
---

Citric acid is for later. Take an acid with one proton first, the ethanoic acid of vinegar, in a solution of 0.10 mol/L. What is its pH?

Volume P2 found the equation in @sec:pro-four-facts. The solution has no charge, so the plus side is as large as the minus side. Write $h$ for the concentration of $\ce{H3O+}$, as a pure number of mol/L, and $c$ for all the acid that was put in. Then
$$ h = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$ {#eq:num-acetic}
On the left is the plus charge of the oxonium ions. On the right is the minus charge, first of the ethanoate ions and then of the hydroxide ions.

You could multiply this out and look for a formula. There is another way to use an equation, and it needs no algebra at all. Choose a number for $h$, put it in on both sides, and compare. The equation is then not a riddle but a *test*. A guess that makes the two sides equal is a [root]{.idx} of the equation.

## One root, and no more {#sec:num-one-crossing}

A test helps only if there is something to find. Could it be that no $h$ passes, or that three of them do? Settle this first. It costs a few lines.

::: theorem thm:num-one-root (A weak acid has one pH) {lean="none: volume P2 has the checked proof, with the equation multiplied out"}
Let $K_\mathrm{a}$, $K_\mathrm{w}$ and $c$ be larger than zero. Then @eq:num-acetic has exactly one positive root, and it lies between $\sqrt{K_\mathrm{w}}$ and $c + \sqrt{K_\mathrm{w}}$.
:::

::: proof
Let $h$ grow. The left side grows with it. On the right $h$ stands below the line in both fractions, so the right side falls. Plus minus minus, the difference of the two sides, therefore rises all the way, and something that always rises is zero at most once.

At $h = \sqrt{K_\mathrm{w}}$ the last term $K_\mathrm{w}/h$ is by itself as large as the left side, and the ethanoate comes on top. The minus side is larger. At $h = c + \sqrt{K_\mathrm{w}}$ the ethanoate is less than $c$ and the hydroxide is less than $\sqrt{K_\mathrm{w}}$, so the plus side is larger. The difference changes its sign on the way and makes no jump, so somewhere it is zero.
:::

The proof gives you more than a yes. It gives you two fences, with the root between them. For $K_\mathrm{w} = 10^{-14}$ and $c = 0.10$ they stand at $h = 10^{-7}$ and at $h = 0.10$, which is pH 7 and pH 1. The first says that an acid never makes water basic. The second says that it cannot give more protons than it has.

It also tells you which way to go after a wrong guess. Too much minus means that $h$ must grow, so the pH is lower than your guess. Too much plus means that the pH is higher.

## Halve it {#sec:num-halving}

Now guess. Which number between 1 and 7 would you take? If you take the middle, you are rid of half of the interval, whatever the test says. Then take the middle of what is left. This is the method of [halving]{.idx}, or *bisection*, and @fig:num-halving shows it at work.

::: figure fig:num-halving {fig=f1-13-halving width=1 interactive=halve-the-ph}
The pH of ethanoic acid with 0.10 mol/L. Above: the plus charge less the minus charge. It is zero at one place only. Below: the interval that is left before each guess, with the guess in its middle. The root, the dashed line, never leaves the bars.
:::

::: example ex:num-acetic (The pH without a shortcut)
Ethanoic acid has $\mathrm{p}K_\mathrm{a} = 4.76$ [@iupac2026], so $K_\mathrm{a} = 1.738\times10^{-5}$. The first guess is pH 4, and this is $h = 10^{-4}$. The minus side is
$$ \frac{\qty{1.738e-5}{} \times \qty{0.10}{}}{10^{-4} + \qty{1.738e-5}{}} + \frac{10^{-14}}{10^{-4}} = \frac{\qty{1.738e-6}{}}{\qty{1.174e-4}{}} + 10^{-10} = \qty{0.0148}{}. $$
The plus side is 0.0001. There is far too much minus, so pH 4 is too high. The root lies between 1 and 4, and the next guess is 2.5.

@fig:num-halving-table has the first six guesses. Do the second, the third and the fourth yourself with a pocket calculator before you compare. The button $10^x$ turns the pH into $h$, and the hydroxide may be left out here, since it is a hundred million times smaller than the rest.
:::

::: figure fig:num-halving-table {fig=f1-13-halving-table width=1}
The first six guesses for ethanoic acid with 0.10 mol/L. The two charges are in mol/L, and the longer bar tells you in which direction to go. The scale of the bars is logarithmic: a bar that is longer by the same piece means ten times as much charge.
:::

Look at the fourth guess, 2.875. The two charges are almost equal, and in fact this guess is only 0.008 away from the root. The fifth and the sixth are further off. Did the method go backwards? No. It was lucky once, and it cannot know that. What it promises is the interval, and the interval gets shorter each time.

::: derivation der:num-bisection (How many guesses?) {lean="none: a power of two, with nothing more to prove"}
The first interval has the width $W$, here from 1 to 7, so $W = 6$. Each guess leaves one half of the interval. After $n$ guesses its width is
$$ \frac{W}{2^n}. $$ {#eq:num-width}
Now give the middle of this last interval as your answer. The root is on one side of it, so you are wrong by at most half of the width, $W/2^{n+1}$.

Do you want the pH to within 0.005? Then $6/2^{n+1}$ must be at most 0.005, so $2^{n+1}$ must be at least 1200. Now $2^{10} = 1024$ is a little too small and $2^{11} = 2048$ is enough. Ten guesses will do.
:::

Ten guesses divide the doubt by 1024, about a thousand. So ten guesses buy three digits, and ten more buy the next three. You know this *before* you start, for each equation and each acid. After 14 guesses the interval goes from 2.8827 to 2.8831, and the answer is pH 2.88 with $h = 1.31\times10^{-3}$ mol/L.

## On which scale? {#sec:num-scale}

We halved the pH. Why not the concentration? The fences for $h$ were almost 0 and 0.10 mol/L, so the first guess is 0.05 mol/L, then 0.025, then 0.0125. @fig:num-log-axis-helps follows both ways.

::: figure fig:num-log-axis-helps {fig=f1-13-log-axis-helps width=1}
Twelve guesses, once with the concentration halved and once with the pH halved. All guesses are drawn as pH. The dashed line is the root.
:::

The root is about 0.0013 mol/L. That is close to the left end of an interval that goes from 0 to 0.10. So the first six guesses only walk down, each half of the one before. After them the pH is known to be above 2.8, and nothing more. The other way has it between 2.875 and 2.969 by then. Later the two are equally good, as they must be, because each of them halves.

When you do not even know the power of ten of a number, halve its logarithm. This is good advice for concentrations, for equilibrium constants and for rates. Chemistry has its logarithmic scales because its numbers differ by powers of ten, and the pH is one of them.

::: remark rem:num-new (If this is new to you)
You know this method from a game. Somebody thinks of a number from 1 to 1000, and you may only ask "is it larger than 500?". If you always ask for the middle, ten questions are enough. The chemistry is only in the person who answers. Here the balance of the charges answers.
:::

## Three protons {#sec:num-three-protons}

Now the lemon. Citric acid has three acid groups, marked in @fig:num-citric-acid. The fourth group with an OH sits on a carbon atom that has no double-bonded oxygen. It keeps its proton in water.

::: figure fig:num-citric-acid {fig=f1-13-citric-acid width=0.6}
Citric acid. The three marked groups give away a proton each.
:::

So the acid is in the glass in four forms, from the whole molecule, which we call $\mathrm{H_3Cit}$, to the ion $\mathrm{Cit^{3-}}$ that has lost all three protons. @fig:num-shares shows how much of each there is. The three values of $\mathrm{p}K_\mathrm{a}$ are 2.96, 4.38 and 5.68, at 20 °C in water with a little salt [@iupac2026]. They lie at the crossings. And they lie so close together that at most pH values three of the forms are there at once.

::: figure fig:num-shares {fig=f1-13-shares width=0.95}
The four forms of citric acid against the pH. Where two neighbours are equal, the pH is the $\mathrm{p}K_\mathrm{a}$ between them: 2.96, 4.38 and 5.68.
:::

How many charges does one molecule of the acid carry on the average? Call this number $z$. At pH 0 it is almost 0 and at pH 8 almost 3. It is all that we need, because the rest is bookkeeping.

::: derivation der:num-charge-balance (Lemon juice with soda) {lean="none: a derivation on paper, from four equilibria and one balance"}
Count each form against the whole acid. The first equilibrium says $K_1 = h\,[\mathrm{H_2Cit^-}]/[\mathrm{H_3Cit}]$, so for one $\mathrm{H_3Cit}$ there are $K_1/h$ of $\mathrm{H_2Cit^-}$. The second gives $K_1K_2/h^2$ of $\mathrm{HCit^{2-}}$ in the same way, and the third gives $K_1K_2K_3/h^3$ of $\mathrm{Cit^{3-}}$. Multiply all four numbers by $h^3$, to be rid of the fractions. The four forms then stand to one another as
$$ h^3 \;:\; K_1h^2 \;:\; K_1K_2h \;:\; K_1K_2K_3. $$ {#eq:num-weights}
Their sum is $D = h^3 + K_1h^2 + K_1K_2h + K_1K_2K_3$. The second form has one charge, the third two, the last three. So the mean charge is
$$ z(h) = \frac{K_1h^2 + 2K_1K_2h + 3K_1K_2K_3}{D}. $$ {#eq:num-mean-charge}
The baking soda brings sodium ions, and its other half leaves as $\ce{CO2}$. We take all of the $\ce{CO2}$ as gone. Then plus is equal to minus when
$$ h + [\ce{Na+}] = c\,z(h) + \frac{K_\mathrm{w}}{h}. $$ {#eq:num-lemon}
Multiply by $h\,D$, and the highest power of $h$ is $h \cdot h \cdot h^3 = h^5$.
:::

There is the equation of degree five. Nobody has to multiply it out. In the form of @eq:num-lemon it is a test like the one before, and the only new thing in it is $z$.

Is there one root again? The left side rises with $h$. On the right, look at the weights of @eq:num-weights. If $h$ doubles, the first grows eight times, the second four times, the third twice, and the last stays. So the forms with fewer charges win, and the mean charge $z$ falls. The hydroxide falls too. One side rises and one falls, and they cross once, whatever the soda. @fig:num-two-curves-cross draws it for 0.25 mol/L of acid with 0.50 mol/L of sodium.

::: figure fig:num-two-curves-cross {fig=f1-13-two-curves-cross width=0.85}
The plus charge and the minus charge of lemon juice with two moles of sodium for each mole of acid, against the pH. The plus charge is almost all sodium, so its line is level. The two curves meet once, at pH 5.03.
:::

You can think of the test as a pair of scales, as in @fig:num-charge-scale. On the left pan is the plus charge, on the right pan the minus charge. The guess sets the pans, and the lighter side tells you where to go.

::: figure fig:num-charge-scale {fig=f1-13-charge-scale width=1}
Three guesses for the same juice. The numbers are charges in mol/L. At pH 4 there is not enough minus, so the pH is higher. At pH 6 there is too much.
:::

## The curve of the lemon {#sec:num-the-curve}

Fresh lemon juice has 1.44 g of citric acid in a fluid ounce [@penniston2008]. That is 48.7 g/L, or 0.25 mol/L. Now choose an amount of soda, halve the pH from 0 to 14, write down the result, and take the next amount. By hand this is work for an evening, and a program does it in no time. Both do the same thing.

::: example ex:num-lemon (Seven glasses)
Citric acid with $c = \qty{0.25}{mol/L}$ and $\mathrm{p}K_\mathrm{a}$ values of 2.96, 4.38 and 5.68 gives, from @eq:num-lemon, the row below. The sodium is in moles for each mole of acid.

| Sodium | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 1.79 | 2.92 | 3.67 | 4.37 | 5.03 | 5.73 | 9.54 |

Test one of them by hand, the fifth. Two moles for each mole of acid are $[\ce{Na+}] = 0.50$. Guess pH 5, so $h = 10^{-5}$. With $K_1 = 1.10\times10^{-3}$, $K_2 = 4.17\times10^{-5}$ and $K_3 = 2.09\times10^{-6}$ the four weights are 0.1, 11.0, 45.7 and 9.6, all times $10^{-14}$. Their sum is 66.4. So $z = (11.0 + 2 \times 45.7 + 3 \times 9.6)/66.4 = 1.98$, and the minus side is $0.25 \times 1.98 = 0.495$. The plus side is 0.500. There is a little too much plus, so the pH is a little above 5.
:::

@fig:num-no-steps draws the curve. If you chose B, you were right. Up to 2.5 moles of soda each half mole lifts the pH by about 0.7, except the first, which does more. There is no jump after the first proton and none after the second. Only when the last protons are gone does the curve shoot up.

::: figure fig:num-no-steps {fig=f1-13-no-steps width=1}
The computed pH of lemon juice with soda. The dashed curve is an acid that does not exist, with three $\mathrm{p}K_\mathrm{a}$ values that lie four units apart. Such an acid gives its protons one after the other, and you see a jump after the first and after the second. The third is so weak an acid that its jump drowns in the hydroxide.
:::

Three acid groups do not make three steps. A step needs a gap: one kind of proton must be used up before the next kind begins to leave. In @fig:num-shares there is no such gap. The same curve stands in @sec:buf-many-protons, where a chemist titrates the acid with sodium hydroxide.

Do you see something in the row of numbers? With one mole of soda the pH is 3.67, and this is the middle between 2.96 and 4.38. With two moles it is 5.03, the middle between 4.38 and 5.68. Here is why. In the middle between the first two values, there is as much $\mathrm{H_3Cit}$ as $\mathrm{HCit^{2-}}$. One of them has no charge and the other has two, and nearly all the rest has one. So the mean charge is almost exactly 1, and one mole of sodium balances it. The equation of degree five has places where you can read off the root in your head. For the places in between you cannot count on a formula.

For the glass with two moles, @fig:num-lemon-three-views puts the strip, the ions and the balance side by side.

::: figure fig:num-lemon-three-views {fig=f1-13-lemon-three-views width=1}
Lemon juice with two moles of soda for each mole of acid. (a) The strip shows pH 5. (b) Fifty citrates with their charges, and a hundred sodium ions as dots. Most citrates have two charges, a few have one, and as many have three. (c) The balance, in mol/L.
:::

::: example ex:num-kitchen (How much is that in the kitchen?)
100 mL of the juice hold $0.100 \times 0.25 = \qty{0.025}{mol}$ of citric acid. Baking soda is sodium hydrogencarbonate, $\ce{NaHCO3}$, with 84.0 g/mol. One mole of soda for each mole of acid is therefore $0.025 \times 84.0 = \qty{2.1}{g}$, and the pH goes to 3.7. Two moles are 4.2 g, and the pH goes to 5.0. For all three protons the juice needs 6.3 g. The last number of the table, 9.54, is for a solution that has lost all of its $\ce{CO2}$. In a real glass some stays dissolved, and it keeps the pH lower.
:::

There is still a stain on this table. It says 1.79 for the juice without soda. A list of measured values gives 2.0 to 2.6 for lemon juice [@fda2007]. The halving is not to blame, because more guesses do not move the 1.79. Something is wrong all the same, and it is not the arithmetic. What did we forget to put on the scales? Look at the glass once more, and keep your guess for @sec:num-potassium.

::: check chk:too-high-or-too-low
1. For ethanoic acid with 0.10 mol/L somebody tests pH 3.5 and finds plus 0.00032 and minus 0.0052, in mol/L. Is the pH higher or lower than 3.5?
2. You know that a pH lies between 4 and 5. How many guesses do you need to know it to within 0.01?
3. An equation has one side that rises with $x$ and one that falls. Does it always have a root? Draw two curves for your answer.
4. Use @eq:num-weights to find the four shares of citric acid at pH 4.38, in percent. What is $z$ there?
5. Without any computing, which pH belongs to a solution that holds one mole of sodium for each mole of an acid with the $\mathrm{p}K_\mathrm{a}$ values 3.0 and 5.0?
:::

Halving asks only for a sign, too high or too low. It throws the rest of the answer away. For the first guess the test said 0.0001 against 0.0148, and for the fourth 0.00133 against 0.00129. The second is nearly right and the first is not, and a person would use that. How far should you jump, when you know how far off you are?
