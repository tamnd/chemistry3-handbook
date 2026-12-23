---
title: A List of Formulas
---

## A number with a net {#sec:mas-net}

So far you had four suspects, and somebody had told you their names. Usually nobody does. There is one number and an empty sheet of paper.

An ion with one charge was measured at 166.0623. Of which atoms is it made? Say that we allow carbon, hydrogen, up to four nitrogen atoms and up to eight oxygen atoms. Then we can write down every formula with the whole number 166. There are 59 of them, if none has more hydrogen than an ion can hold. Most fall at once, because their decimals are far away. How far is far? That depends on how much you trust the instrument.

Think of a net. You hold it over the axis with its middle at the measured mass, and the *tolerance* says how wide it is open. Every formula inside the net stays on the list. Every formula outside is struck out. A tolerance of 5 ppm at 166 u reaches 0.0008 u to each side.

::: figure fig:mas-net {fig=a2-02-ppm-net width=1 interactive=net-slider}
Three nets over one measured mass, 166.0623. Each short line is a formula of C, H, up to four N and up to eight O. Computed. On the screen you can open the net and watch the count.
:::

::: example ex:mas-net (Five, twenty, a hundred)
Which formulas are in a net of 5 ppm, of 20 ppm and of 100 ppm around 166.0623?

A computer adds up all possible sums of the four masses and keeps those that lie in the net. This is the result.

| Net | Formulas in it, each as an ion with one charge |
| --- | --- |
| 5 ppm | $\ce{C9H10O3}$ |
| 20 ppm | these, and $\ce{C7H8N3O2}$, $\ce{C12H8N}$ |
| 100 ppm | these, and $\ce{C4H10N2O5}$, $\ce{C3H10N4O4}$, $\ce{C5H12NO5}$, $\ce{C11H6N2}$, $\ce{C8H10N2O2}$, $\ce{C8H8NO3}$, $\ce{C6H6N4O2}$, $\ce{C5H10O6}$, $\ce{C13H10}$, $\ce{C3H8N3O5}$ |

One fish, three fish, thirteen fish. The ion $\ce{C9H10O3^{.+}}$ has 166.06245 u, and the measured mass is 0.9 ppm below it.

Keep this ion in mind. It comes back in Chapter 14, as the first file of the cold cases.
:::

You can check such a list without a computer. The whole number and the decimals are two separate accounts. In the account of the decimals each hydrogen atom adds 7.8 thousandths, each nitrogen atom adds 3.1, and each oxygen atom takes away 5.1. The formula must have $62.3 + 0.5 = 62.8$ thousandths, with the electron put back. Ten hydrogen and three oxygen atoms give $78.3 - 15.3 = 63.0$. This is as near as it gets with three decimals. Now try nine carbon atoms with ten hydrogen atoms and three oxygen atoms in the other account: $108 + 10 + 48 = 166$. Both accounts are right.

## Make the list shorter {#sec:mas-shorten}

Suppose that the instrument is not a good one, and 100 ppm is all you may trust. Then thirteen formulas are on the list. Do not throw the case away. The list has weak places, and you do not need a better balance to find them.

*The first sieve is $D$.* Work out the number of rings and double bonds for each formula with @eq:ske-unsaturation. Five of the thirteen give a half: $\ce{C7H8N3O2}$, $\ce{C12H8N}$, $\ce{C5H12NO5}$, $\ce{C8H8NO3}$ and $\ce{C3H8N3O5}$. If you have a reason to think that the peak is the whole molecule, these five are struck out. Eight are left.

*The second sieve is the small peak at 167.* About one of a hundred carbon atoms is a ¹³C, which is one unit heavier. So each carbon atom in the formula adds about 1.1 percent to the peak one unit above the molecule. Chapter 3 makes a method of this. Say that the peak at 167 has 10 percent, and that you trust it to lie between 8.5 and 11.5. Ten percent fits nine carbon atoms, and it does not fit three or thirteen. @fig:mas-shorten shows who falls through.

::: figure fig:mas-shorten {fig=a2-02-shorten-the-list width=1}
Thirteen formulas and two sieves. The first one keeps whole numbers $D$. The second one compares the peak at 167, computed for each formula, with 10 percent. This height is invented for this page.
:::

Two formulas are left, $\ce{C9H10O3}$ and $\ce{C8H10N2O2}$. The second one is 69 ppm away from the measured mass, so a net of 60 ppm would already do without it.

*The third sieve is another witness.* The carbon list counts kinds of carbon atoms, and the infrared looks for certain bonds. You will have both in a few chapters.

## Two fish in the net {#sec:mas-two-fish}

::: example ex:mas-two-in-the-net (When the net is as narrow as it gets)
An ion is measured at 222.0892. This number is invented for this page. The instrument is good, and the net has 5 ppm. The same atoms as before are allowed. What do you write into the file?

The net reaches 0.0011 u to each side. In it are two formulas.

| Ion | Exact mass, in u | $\Delta$, in ppm | $D$ | Peak at 223, in percent |
| --- | --- | --- | --- | --- |
| $\ce{C12H14O4^{.+}}$ | 222.0887 | +2.4 | 6 | 13.3 |
| $\ce{C13H10N4^{.+}}$ | 222.0900 | −3.6 | 11 | 15.6 |

It is tempting to take the first one, because 2.4 is less than 3.6. But the tolerance says that the instrument may err by 5 ppm. Within this limit a small error is no better clue than a larger one. The whole $D$ does not help either, and the peak at 223 differs by little.

So write: "Two formulas stay on the list." This is a complete answer. The next clue must be one that the two would answer in different ways. The carbon list would do it, or a measurement with a net of 1 ppm.
:::

A program gives you a list in a tenth of a second, with the best number at the top. That is a great help, and it is no verdict. The program knows only the elements that you allowed. If the molecule has a fluorine atom and nobody thought of fluorine, the list is long, tidy and wrong.

::: figure fig:mas-check-net {fig=a2-02-check-net width=1}
For the question below. Two measured masses, invented for this page, each with its net. The short lines are ions and their exact masses.
:::

::: check chk:mas-net
The first net stands at 28.0064 and has 40 ppm. The second one stands at 43.0400 and has 300 ppm.

1. Which ions are in the first net, and which are in the second?
2. Work out $D$ for the ions in the second net. Which of them can be a whole molecule?
3. How far can you close the second net until only one ion is left in it?
4. Somebody closes the second net to 20 ppm. What is in it now, and what would you conclude?
:::

## Why heavy is hard {#sec:mas-heavy}

You may have a feeling now that four decimals are always enough. They are for small molecules. At 44 u there is a handful of formulas. At 166 u there are 33 with a whole $D$, and at 500 u there are 144, with the same limits for nitrogen and oxygen. They all have to share the same small range of decimals, so they stand closer and closer. And the net grows, too, because 5 ppm of a large mass is more than 5 ppm of a small one. The fish become more, and the holes in the net become wider. @exr:mas-net-at-500 lets you estimate how bad it gets.
