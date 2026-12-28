---
title: What ATP does
---

A shop could take gold, chickens or shoes as payment. It takes coins, because everybody else takes them too, and because one can count them. In a cell ATP is the coin. Hundreds of reactions are joined to it [@milo2015a]. In this section we look at both sides of the coin: what it is, and what it is worth.

## Three groups in a row {#sec:nrg-three-groups}

::: figure fig:nrg-atp {fig=b1-14-atp-in-parts width=1}
ATP at pH 7.4. A base, a sugar and three phosphate groups in a row. Four minus charges sit close together. In a cell a magnesium ion usually holds on to two of the groups.
:::

::: definition def:nrg-atp (ATP) {lean="none: a definition, with nothing to prove"}
**ATP** is the nucleotide of adenine and ribose with three phosphate groups in a row (adenosine triphosphate). With two groups it is *ADP*, and with one *AMP*. When a group of ATP goes to water or to another molecule, much Gibbs energy is set free, and an enzyme can join this step to another one.
:::

Look at the charges in @fig:nrg-atp. Four of them stand within less than one nanometre. They push each other apart, and that is one reason, though not the largest, why the molecule is easy to take apart (@sec:pho-cut). Magnesium ions hold two of the groups and make the push weaker. Therefore the number in the table depends on the magnesium. Books have values between −28 and −34 kJ/mol [@milo2015a], and we take −30.5 everywhere.

## No energy in the bond {#sec:nrg-no-bond}

"ATP has an energy-rich bond. When it breaks, the energy comes out." Many books say it like that. Is it right? Volumes P2 and P3 have said no, and why (@sec:hea-atp, @sec:cou-handed-over), and I1 has shown it with four bonds (@sec:pho-atp). Here is the full account, bond by bond.

::: figure fig:nrg-break-make {fig=b1-14-break-and-make width=1}
The account of the bonds. Two bonds break, and that costs. Two of the same kinds form, and that pays the same. Mean prices for the bonds. What is measured is the small rest at the end.
:::

Water takes off the last phosphate. Which bonds break? One between phosphorus and oxygen, and one between oxygen and hydrogen in the water. Both cost: 366 and 463 kJ/mol as mean prices (@sec:pho-cut). And which bonds form? The oxygen of the water goes to the phosphorus, and the hydrogen goes to an oxygen atom. That is one bond P-O and one O-H, and they give 366 and 463 back.

| Bond | breaks, kJ/mol | forms, kJ/mol |
| ------------ | ----------: | ----------: |
| P-O | +366 | −366 |
| O-H | +463 | −463 |
| sum | +829 | −829 |

Table: The bonds of ATP and water. They are mean prices, and a real bond differs a little from its mean.

The sum is zero. A table of mean prices cannot see any gain here. The measured heat is −20.5 kJ/mol [@gajewski1986], less than three percent of what was turned over. So the gain does not sit *in* a bond. It comes from the whole picture before and after:

- *Sharing.* The free phosphate can spread its charge over more oxygen atoms than the group at the end of the row.
- *Water.* Water holds the two products better than it holds ATP.
- *Room for the charges.* Before, four charges sit in a row on one molecule. Afterwards they are on two molecules that can go away from each other. Many books name only this one. Volume I1 has compared it with a molecule that has no charges, and it is the smaller part (@sec:pho-cut).
- *More particles.* Two pieces have more freedom than one, and at pH 7 mostly an H⁺ comes free as well. This part is entropy and not heat. It makes the difference between the −20.5 of the heat and the −30.5 of the Gibbs energy.

And one thing is more important than all four. How much ATP pays depends on how far the cell keeps it from its balance.

## What it pays in a cell {#sec:nrg-in-a-cell}

::: example ex:nrg-atp-in-a-cell (The coin in a bacterium)
A bacterium that grows on glucose has 9.6 mmol/L ATP and 0.55 mmol/L ADP [@bionumbersmetabolites2026] and about 20 mmol/L phosphate [@milo2015a]. What does ATP pay at 37 °C?

*Solution.*
$$ Q = \frac{\qty{0.00055}{} \times \qty{0.020}{}}{\qty{0.0096}{}} = \qty{1.15}{} \times 10^{-3} $$
$$ \Delta G = -\qty{30.5}{} + \qty{2.579}{} \times \ln(\qty{1.15}{} \times 10^{-3}) = -\qty{30.5}{} - \qty{17.5}{} = \qty{-48}{kJ/mol} $$

*Check.* A measured value for this bacterium is −47 kJ/mol [@milo2015a]. That fits, and we got there from a table for 25 °C and with one digit in the phosphate. "About 50" is the number to keep.
:::

More than a third of the payment is not in the table. The cell makes it, by keeping much ATP and little ADP. In a resting muscle there is still less ADP, and the payment is above 60 kJ/mol. @fig:nrg-ratio shows how it goes.

::: figure fig:nrg-ratio {fig=b1-14-standard-and-real width=1 interactive=slide-the-ratio}
What ATP pays at 37 °C against the ratio of ATP to ADP, for 20 mmol/L phosphate. The dashed line is the standard value. Each factor of ten in the ratio is worth 5.9 kJ/mol. In the reader you change the ratio and the phosphate in a model of a cell.
:::

Go to the left in the figure, in your mind and past the edge of the paper. At some ratio ATP would pay nothing. With 20 mmol/L phosphate this is at one ATP for seven *million* ADP. A cell in which the paths stand still slides towards this place. The molecules of ATP that are left in it are the same as before, with the same bonds. They pay nothing, because there is no distance left to the balance.

A charged battery is a better picture than a full tank. What counts is how far it is from flat.

## Why does it not fall apart? {#sec:nrg-why-lasts}

If water takes ATP apart so gladly, why is there any ATP left after a minute? The cell is full of water.

Downhill does not mean fast. The four charges that make ATP easy to split *in the balance* also keep water away: an oxygen atom with its electrons comes badly at a phosphorus atom behind so many minus charges. Without an enzyme this goes slowly [@wikipediaatp2026]. Paper in air is a similar case. It burns downhill, and yet books can stand on a shelf for centuries.

This is what makes a good coin. It is worth something, and it does not melt in the pocket. The hill in front of the reaction lets the *enzymes* say when and for what it is spent. That is Chapter 7 again: an enzyme changes no balance, but it opens one road and leaves the others closed.

## Loaded again {#sec:nrg-loaded}

One glucose burns to CO₂ and water with about −3000 kJ/mol. That is much for one step and for one coin. The paths cut it into small change: about 30 ATP for each glucose [@bionumberssugar2026]. At 50 kJ/mol this is $30 \times 50 = 1500$ kJ/mol, one half.

Only four of these ATP come straight out of the steps on our map. Where do the others come from? The paths take not only carbon atoms off. They also take *hydrogen*, two at a time, and hang it on a carrier. A row of proteins in a membrane passes its electrons on to the oxygen that you breathe in. There is the O₂, at last: it becomes water and not CO₂. With the energy of this, the proteins bring H⁺ from one side of the membrane to the other.

Now you are back in Chapter 11. A sheet with more H⁺ outside than inside, and with a voltage of about 0.16 V across it [@bionumbersvoltage2026], is a store. A mole of H⁺ that comes back through the voltage gives

$$ F \times \qty{0.16}{V} = \qty{96.5}{} \times \qty{0.16}{} = \qty{15}{kJ/mol}. $$ {#eq:nrg-proton}

ATP costs about 48. So three H⁺, with 46, are a little too few, and four, with 62, are. And about four it is [@bionumbersvoltage2026]. A large protein in the membrane is the gate. It lets H⁺ through and puts a phosphate onto ADP for it. Volume B2 opens this machine and lets it turn.

Here no phosphate goes from molecule to molecule before the ATP is there. The shared piece is the gate itself: no H⁺ gets through without work done. It is the second way to join two things, and P3 has it with sodium and sugar (@sec:cou-ion-gradient).

## Kilograms in a day {#sec:nrg-kilograms}

Now your guess from the first page.

::: example ex:nrg-per-day (How much ATP in a day?)
An adult takes in about 8.4 MJ with the food of a day. Say that 40 percent of it are caught as ATP, and that each mole takes 50 kJ. The body holds about 0.1 mol of ATP at one moment [@wikipediaatp2026]. How much ATP is made in a day, and how often is each one used?

*Solution.*
$$ \frac{\qty{0.40}{} \times 8400}{50} = \qty{67}{mol}, \qquad 67 \times \qty{507}{g/mol} = \qty{34}{kg}. $$
The body holds only $0.1 \times 507 = 51$ g. So each molecule is used $67/0.1 = 670$ times in a day, about once every two minutes.

*Check.* A second way: about 3 mol of glucose would have the energy of this food, and 30 ATP for each make 90 mol or 46 kg. The source of the stock says that each ATP goes round 1000 to 1500 times in a day [@wikipediaatp2026]. That would be 100 to 150 mol, or 51 to 76 kg. The largest of these numbers is a little more than twice the smallest, and an estimate cannot do much better. (The source writes the stock as "0.1 mol/L" for the whole body. An amount has no "per litre", so we read it as 0.1 mol.)
:::

::: figure fig:nrg-kilograms {fig=b1-14-kilograms-a-day width=1}
The stock is a handful of 51 g. The flow of one day is 34 kg, because each molecule goes round some 670 times.
:::

Many kilograms, then, and that in a body that holds a handful. The number is no secret of strong people. Most of it is made and used while you sit, read or sleep. It goes into work that you do not feel: ions brought back across membranes, proteins built, the heart, the breath. @lab:nrg-day-of-atp lets you play with the doubts in this sum.

The small stock says something else. A store it is not. If the loading stopped, the handful would be gone within minutes. ATP is for passing on. The stores of the body are fat and glycogen, the tree of sugar from Chapter 10.

::: check chk:what-atp-does
1. Four people explain where the energy comes from (@fig:nrg-check-where). Who is right?
2. A cell has ten times as much ADP as before, and all else is the same. How much less does ATP pay at 37 °C?
3. The bond account gives zero, and ΔG is not zero. Is this a contradiction?
4. Why would a coin that reacts with water in one second be useless?
:::

::: figure fig:nrg-check-where {fig=b1-14-check-where-energy width=0.95}
For check question 1. Four sentences about ATP.
:::
