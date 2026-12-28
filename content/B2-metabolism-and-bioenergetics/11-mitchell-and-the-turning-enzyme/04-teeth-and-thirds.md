---
title: Teeth and Thirds
---

## A gear that does not fit {#sec:mtc-teeth}

The ring has eight teeth, and the head has three pockets. A whole turn takes eight H⁺ and makes three ATP. So one ATP costs

$$ \frac{\ce{H+}}{\text{ATP}} = \frac{N_\mathrm{c}}{3} $$ {#eq:mtc-teeth}

at the ring, where $N_\mathrm{c}$ is the number of teeth. For eight teeth it is $8/3 = 2.67$. Is your guess from the start of the chapter right?

No H⁺ was cut into pieces. The ATP do not all cost the same. Turn the ring tooth by tooth and look when a third is full: after 3 teeth, after 6, and after 8. So the three ATP cost three, three and two H⁺, and the mean is 2.67 (@fig:mtc-teeth). A broken number in chemistry nearly always means this: somebody has taken a mean.

::: figure fig:mtc-teeth {fig=b2-11-teeth-against-thirds width=1 interactive=teeth-against-thirds}
Rings with 8, 10 and 14 teeth over the same three thirds. On the site you move a ring tooth by tooth, and the count runs along.
:::

But then how does the shaft stand still between 2 and 3 teeth, in a place where no pocket is ready? It does not have to. The shaft and the holder are not stiff. In the pictures of the machine one sees them twist and bend [@zhou2015]. So the wheel can go on by one tooth, and the head waits and lets the shaft wind up a little. *That is the spring we were looking for.* Three H⁺ need not meet. They come one after the other, and the shaft keeps the sum.

The number of teeth is not the same in all living things. Cattle have eight, and probably all animals with a backbone do. Fungi, bacteria and leaves have between ten and fifteen [@watt2010]. In the green sacs of leaves there are 14 [@yokoyama2023].

## Is it enough? {#sec:mtc-is-it-enough}

::: example ex:mtc-is-it-enough (Do eight teeth pay for three ATP?)
A mole of H⁺ is worth 17.4 kJ. In the water of the cell a mole of ATP costs about 50 kJ. Can a ring with eight teeth pay for it?

*Solution.* $17.4 \times 8/3 = 46$ kJ for one mole of ATP. That is *not* enough for 48, and still less for 55.

*What is wrong here?* The sum is right. But the ATP of the ring is not yet where we need it. It is *inside* the mitochondrion, and there it is cheaper. A general article computes with 40 kJ/mol inside [@wikipediachemiosmosis2026]. For 40 the wheel is strong enough. To bring the ATP out costs extra.

*Check.* 46 is more than 40 and less than 50. So the wheel turns, and somebody else has to lift the ATP over the wall.
:::

::: figure fig:mtc-carrier {fig=b2-11-carrier-takes-one width=1}
Two carriers in the wall. One brings ADP in and ATP out, the other one brings phosphate in with an H⁺. Together they cost one H⁺ and one charge.
:::

Who lifts it? There are two doors in the inner wall (@fig:mtc-carrier).

- One of them exchanges: one ADP goes in, one ATP goes out [@wikipediatranslocator2026]. ADP has three negative charges here, and ATP has four. So one negative charge goes out in the sum. The inside is negative, and it is glad to push it out. That costs one charge of the voltage.
- The other one lets a phosphate in together with one H⁺. The two charges cancel. It costs the *crowd* one H⁺, and no voltage.

Now add the two. One charge comes from the voltage, one H⁺ from the crowd. That is just what *one H⁺* pays when it goes in by itself. So each ATP in the cell costs one H⁺ more than at the ring:

$$ \frac{8}{3} + 1 = \frac{11}{3} = \qty{3.67}{} . $$

And $17.4 \times 11/3 = 64$ kJ/mol. That is enough for 48, for 50 and for 55.

## What a tray is worth {#sec:mtc-tray}

::: definition def:mtc-p-o (P/O ratio) {lean="none: a definition, with nothing to prove"}
The **P/O ratio** is the number of ATP that are made from ADP and phosphate while one *atom* of oxygen becomes water. One atom of oxygen takes two electrons. So it is also the number of ATP for one tray, NADH or $\ce{QH2}$.
:::

You can compute it now. NADH brings ten H⁺ out, and one ATP costs 3.67. For $\ce{QH2}$ it is six.

| Ring | H⁺ for one ATP in the cell | ATP for NADH | ATP for $\ce{QH2}$ |
| --- | ---: | ---: | ---: |
| 8 teeth | 3.67 | $10/3.67 = 2.73$ | $6/3.67 = 1.64$ |
| 10 teeth | 4.33 | 2.31 | 1.38 |

These are *limits*. They hold if not one H⁺ gets back by another way. What does one measure? People have measured this ratio since 1937. A review of 2005 finds that about 2.5 and 1.5 fit most of the reports, and it adds that 2.3 and 1.4 are possible as well [@hinkle2005]. The values 2.5 and 1.5 are what you get when one ATP costs four H⁺. Most books use them.

## The ledger of one glucose {#sec:mtc-ledger}

This is the milestone. The books of Chapters 5, 7 and 10 come together on one page. But first two of the trays have to get in.

Glycolysis fills two NADH in the water of the cell. The chain takes NADH only from *inside*, and NADH cannot cross the inner wall [@wikipediamalateshuttle2026]. So what crosses is not the tray but the two electrons on it. There are two ways (@fig:mtc-shuttles).

::: figure fig:mtc-shuttles {fig=b2-11-two-shuttles width=1}
How electrons from outside come in. The left way loads an NADH inside, the right one loads Q in the wall.
:::

- *Malate carries them.* Outside, oxaloacetate takes the electrons and becomes malate. Malate goes in. Inside it gives them to NAD⁺. The outer tray is as good as an inner one.
- *Glycerol 3-phosphate carries them.* It gives them to a flavin in the wall, and the flavin gives them to Q [@wikipediaglycerolshuttle2026]. The way is short, but the pair misses Complex I. It lifts six H⁺ and not ten.

::: example ex:mtc-ledger (The ledger of one glucose)
One glucose becomes six $\ce{CO2}$. How many ATP does it bring at the most, with a ring of eight teeth?

*Solution.* Count the trays, then the H⁺, then the ATP.

| Where | Made directly | Trays | H⁺ |
| --- | ---: | --- | ---: |
| glycolysis | 2 ATP | 2 NADH, outside | $2 \times 10$ |
| pyruvate to acetyl-CoA | | 2 NADH | $2 \times 10$ |
| citric acid cycle, two turns | 2 GTP | 6 NADH | $6 \times 10$ |
| | | 2 $\ce{FADH2}$ | $2 \times 6$ |
| sum | 4 | 12 trays | 112 |

112 H⁺ at 3.67 for each ATP make 30.5 ATP. With the four from the second column that is **34.5**. If the two outer trays take the way over glycerol 3-phosphate, they lift 12 H⁺ and not 20. Then it is 104 H⁺, and **32.4** ATP.

*Check.* Go by the trays: $10 \times 2.727 + 2 \times 1.636 + 4 = 34.5$. And the electrons must agree with the air: 12 trays bring 24 electrons, and $\ce{6 O2}$ take 24.
:::

::: figure fig:mtc-ledger {fig=b2-11-ledger-of-one-glucose width=1}
The four books of one glucose: trays, H⁺, ATP, and at the end the range.
:::

With the measured ratios it is $10 \times 2.5 + 2 \times 1.5 + 4 = 32$, or 30 with the shorter way. That is the 30 of Chapter 6.

And there are smaller bills that we have left out. The two GTP are made inside, and to carry them out as ATP costs one H⁺ each. The way over malate takes, by our own count, one H⁺ for each tray, because a charge goes along. With both, 112 becomes 108, and the limit falls from 34.5 to 33.5. With the shorter way it is 31.8.

## Where does 38 come from? {#sec:mtc-why-38}

Many books, cups and posters say 38. Nobody has measured it. It comes from a time in which one gave *whole* ATP to each tray: three for NADH, two for $\ce{FADH2}$. Then it is $10 \times 3 + 2 \times 2 + 4 = 38$. It is older than the counted protons [@wikipediamalateshuttle2026].

::: figure fig:mtc-why-38 {fig=b2-11-why-38 width=1}
Five numbers for the same glucose, and what makes each one smaller than the one before.
:::

In a world in which X exists, this was right. A molecule hands over a phosphate, and there is no half phosphate. With a wall and a crowd the reason is gone. A tray pays into a common purse, and 2.73 is a price like any other.

So what is the true number? *About 30, and it is not fixed.* It depends on the way of the outer trays, on what the cell uses the crowd for besides ATP, and on how much leaks. Be careful with everybody who tells you this number with a decimal and without a range. That includes us.

How good is the machine, then? Glucose burns with a Gibbs energy of 2883 kJ/mol. Thirty-two ATP at 50 kJ/mol hold 1600 kJ/mol, and that is 56 percent. The rest is lost for work. How much *heat* leaves is another question, and it comes back in @mis:mtc-makes-energy. Do not put too much into the 56. The 2883 are a standard value, and the 50 belong to a cell.

::: check chk:mtc-ledger
@fig:mtc-check-ledger has the ledger of *one pyruvate* that burns to $\ce{CO2}$ inside a mitochondrion, with three empty places. Take eight teeth.

1. How many H⁺ do its trays lift?
2. How many ATP is that at the limit, with the GTP?
3. Two pyruvate come from one glucose. How much is left for glycolysis with its two outer trays, if they take the way over malate?
:::

::: figure fig:mtc-check-ledger {fig=b2-11-check-ledger width=1}
For @chk:mtc-ledger.
:::
