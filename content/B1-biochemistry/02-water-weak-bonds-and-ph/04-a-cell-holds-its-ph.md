---
title: A cell holds its pH
---

In @sec:cel-thirty-four we counted the free $\ce{H+}$ in a bacterium. There were about 34. A cell makes and uses acids all the time, thousands of molecules in each blink of an eye. How can a number as small as 34 stay as it is, with so much coming and going?

Think of a shop with little money in the till and a large safe behind it. If a customer pays, the money goes into the safe. If someone needs change, it comes out of the safe. The till looks the same all day. The free protons are the till. The safe is every group that can take a proton or give one.

## Which groups are in the safe? {#sec:wat-safe}

A group can work in both directions only if it has both forms ready. By the rules of one, that is so when its $\mathrm{p}K_\mathrm{a}$ is within about one unit of the pH. In a cell at pH 7.2 this leaves few candidates. Phosphate is one of them, with 7.2. It is there free and also as a part of many small molecules. The other one is histidine, with 6.5, in nearly every protein.

::: figure fig:wat-with-without {fig=b1-02-with-and-without width=0.95}
One millimole of acid goes into one litre of water and into one litre of a phosphate buffer with 10 mmol/L. Both begin near pH 7.4. The water falls to pH 3.0, and the buffer to pH 7.2. Computed with @eq:buf-take, without salt effects.
:::

Look at @fig:wat-with-without. In plain water every proton stays free, and 1 mmol/L of them is pH 3. In the buffer $\ce{HPO4^2-}$ takes them:

$$ \ce{HPO4^2- + H+ -> H2PO4-} $$

::: example ex:wat-small-acid (A small amount of acid)
A phosphate buffer has 10 mmol/L in all, and its pH is 7.40. It gets 1.0 mmol/L of acid. What is the new pH?

*Solution.* From @ex:wat-phosphate, 61 percent is $\ce{HPO4^2-}$. That is 6.1 mmol/L, and 3.9 mmol/L is $\ce{H2PO4-}$. The acid turns 1.0 mmol/L of the first into the second, so 5.1 and 4.9 are left.

$$ \mathrm{pH} = \qty{7.2}{} + \log \frac{\qty{5.1}{}}{\qty{4.9}{}} = \qty{7.22}{} $$

*Check.* The two forms are now nearly equal, so the pH must be close to the $\mathrm{p}K_\mathrm{a}$ of 7.2. How many of the new protons stay free? At pH 7.22 there are 60 nmol/L, and before there were 40. So 20 nmol/L of 1.0 mmol/L stay free: one in 50,000.
:::

The buffer did not get rid of the acid. It turned a flood of free protons into a small change of a ratio.

And the cell? For the bacterium *Escherichia coli* the buffer capacity was measured. Different groups found between 10 and 100 mmol/L for each unit of pH [@bionumbersph2026].

::: figure fig:wat-count {fig=b1-02-cell-buffer-count width=1}
The protons of one bacterium, counted. Left, the free ones at pH 7.2 and at pH 7.1. Right, those that the cell must take up so that its pH falls by 0.1. On the right one dot stands for 10,000 protons: the dark dots are the lowest measured capacity, and with the pale ones it is the highest. The capacity is measured, the volume is the 0.9 fL of our model cell.
:::

Take one tenth of a unit. The capacity says 1 to 10 mmol/L, and in 0.9 fL that is half a million to five million protons. During that the number of free ones goes from 34 to 43. *For each proton that you find free, more than fifty thousand went into the safe.* So the small number of 34 is no danger at all. It is only the visible end of a large store.

A buffer has one weakness. It softens the blow, and it does not undo it. If acid comes in all day, even the largest safe is full in the end. So living cells also pump protons out and burn acids to carbon dioxide. The buffer gives them the time for it.

## A group on the edge {#sec:wat-histidine}

Now back to the odd line in the table of @sec:wat-which-one.

::: example ex:wat-histidine (Histidine between 7.4 and 6.8)
Histidine in a chain has $\mathrm{p}K_\mathrm{a} = 6.54$. Which share of it is charged at pH 7.4, and which at pH 6.8?

*Solution.* Histidine is charged *with* the proton. At pH 7.4 the share without it is $1/(1 + 10^{6.54 - 7.4}) = 1/(1 + 0.138) = 0.88$, so 12 percent is charged. At pH 6.8 the share without it is $1/(1 + 10^{-0.26}) = 0.65$, so 35 percent is charged.

*Check.* The pH stays above the $\mathrm{p}K_\mathrm{a}$ both times, so less than half may be charged. The ratio with to without goes from 0.138 to 0.550, a factor of $10^{0.6} = 4.0$, as it must for 0.6 units.
:::

Do the same with the others. Between 7.4 and 6.8, glutamic acid stays more than 99 percent minus, and lysine more than 99 percent plus. Only histidine changes, and it changes by a factor of three.

::: figure fig:wat-histidine {fig=b1-02-histidine-at-the-edge width=0.95}
The charge of three groups against the pH, for glutamic acid, histidine and lysine in a chain. The grey band runs from pH 6.8 to 7.4. In this band two of the curves are flat, and histidine is on its slope. Computed from measured values of the $\mathrm{p}K_\mathrm{a}$ [@thurlkill2006].
:::

That makes it a *sensor*. A protein that shall notice a small fall of the pH needs a group that is ready to tip. In Chapter 6 you will see haemoglobin let go of its oxygen where the blood is a bit more acid, and histidines have a part in it. In Chapter 7 the same group passes protons back and forth, many times in a second, because it takes them and lets them go with equal ease.

::: check chk:a-cell-holds-its-ph
1. Why is acetic acid, with $\mathrm{p}K_\mathrm{a} = 4.76$, a poor buffer for a cell?
2. A buffer has twice as much of everything. What happens to its pH, and what to its capacity?
3. The pH of a cell falls by 0.1. By which factor does the number of free $\ce{H+}$ grow?
4. Why is histidine a better sensor for the pH of blood than lysine?
:::
