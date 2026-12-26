---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. In an estimate, a factor of three either way is a good result. All of this is work with a pencil: where a problem changes a molecule, it happens on paper. Unless a source is named, the numbers are invented for this page. Take $RT = \qty{2.479}{kJ/mol}$ at 25 °C and 2.579 at 37 °C, and use the values of the table at both temperatures.

## First steps

::: exercise exr:nrg-sixteen-carbons {level=1 kind=context views=true}
A long acid from a fat has 16 carbon atoms. Number 1 is the one of the $\ce{COO-}$ group. An enzyme cuts off two at a time, beginning at this end. In each piece the atom with the odd number becomes the $\ce{C=O}$ of the acetyl group, and the other one its $\ce{CH3}$.

First view: draw the chain as a zigzag and mark the cuts. Second view: put a finger on the map of @fig:nrg-carbon and go with one piece. Which door does it never see? Third view: count. How many CO₂ leave through each door for one acid, and after which round is atom 1 out? All 16 atoms are marked, and each piece has gone four rounds. How many of the 16 are still inside?
:::

::: exercise exr:nrg-join-nine {level=1 kind=computation}
A cell puts a phosphate group onto a molecule A. The step $\text{A} + \text{phosphate} \to \text{A-P} + \ce{H2O}$ has $\Delta G^{\circ\prime} = \qty{+9.0}{kJ/mol}$ at 25 °C.

- *(a)* How large is its constant? How many A-P are there for each A at balance, if the phosphate stands at 10 mmol/L?
- *(b)* Join the step with ATP. How large are $\Delta G^{\circ\prime}$ and the constant now?
- *(c)* The cell holds ten ATP for each ADP. How many A-P are there now for each A at balance?
- *(d)* By which factor has the partner moved the balance? Find the same factor from the numbers of ATP by themselves.
:::

::: exercise exr:nrg-another-ratio {level=1 kind=computation}
A cell has 4.0 mmol/L ATP, 1.0 mmol/L ADP and 10 mmol/L phosphate, at 37 °C.

- *(a)* What does ATP pay?
- *(b)* It now lowers ADP to 0.10 mmol/L, and the rest stays. What does ATP pay?
- *(c)* How many ATP for each ADP would it need for a payment of 55 kJ/mol?
- *(d)* Somebody says: "For more energy the cell needs more ATP." Look at (a) and (b), and say it better.
:::

::: exercise exr:nrg-gas-in-a-loaf {level=1 kind=computation}
A dough gets 5.0 g of kitchen sugar, $\ce{C12H22O11}$ with 342.3 g/mol, and yeast. Leave out the sugar that comes from the flour.

- *(a)* How many grams of CO₂ can come from it at most? How many litres is that at 25 °C, where one mole of gas fills 24.5 litres?
- *(b)* The dough has grown by 0.90 litres. Which share of the possible gas is in its bubbles?
- *(c)* In the oven the middle of the loaf goes from 25 to 95 °C. How much larger does the same gas get? Name one more reason why the loaf grows in the oven.
:::

## Two ideas at once

::: exercise exr:nrg-closed-station {level=2 kind=context}
In a cell the piece of line between C and D is closed (@fig:nrg-problem-cut). The enzyme for it is missing. All steps to the left of C can run in both directions.

- *(a)* Which stations fill in the first minutes, and which run empty?
- *(b)* C cannot rise without end. What stops it, even if there were no way to X?
- *(c)* In the healthy cell the product P slows the first enzyme of the line. What does this brake do now, and does it help?
- *(d)* Where does the traffic go in the end?
- *(e)* You do not know which piece is closed, but you can measure the amount at each station. How do you find it?
:::

::: figure fig:nrg-problem-cut {fig=b1-14-problem-cut-line width=0.95}
For @exr:nrg-closed-station. One line with a side line, and one closed piece. The names are invented.
:::

::: exercise exr:nrg-two-brakes {level=2 kind=data}
Two bacteria, M and N, make the same product. In both, the rate of making is $2/(1 + P^h)$, and the use is $kP$, as in @eq:nrg-brake. Somebody changes the use $k$ and writes down where $P$ comes to rest.

| | $k = 0.5$ | $k = 1$ | $k = 2$ |
| --- | --: | --: | --: |
| $P$ in M | 1.38 | 1.00 | 0.68 |
| $P$ in N | 1.12 | 1.00 | 0.82 |

- *(a)* Compute the flow for all six cases.
- *(b)* Which bacterium holds its level better? Which one lets its flow follow the use better? Is this a surprise?
- *(c)* Find $h$ for each of them from the column $k = 0.5$. Check it with the column $k = 2$.
- *(d)* A Hill number cannot be larger than the number of seats that work together. What does your $h$ say about the first enzyme of N?
:::

::: exercise exr:nrg-which-carbon-goes {level=2 kind=context views=true}
Yeast gets glucose in which one carbon atom is marked.

First view: draw the six carbon atoms in a row, cut the row in the middle, and mark what leaves as CO₂ when the yeast ferments. Second view: draw the two molecules of ethanol and write the old number at each carbon atom. Third view: use @fig:nrg-follow-table and fill in a table with two rows, "ferments" and "burns with oxygen". Its columns are the marks on atoms 1, 2 and 3, and in each field stands how much of the mark comes out as CO₂ in the end.

You are shut out of the room and get only the gas. Which mark tells you whether the yeast ferments or burns, and which one tells you nothing?
:::

::: exercise exr:nrg-climb {level=2 kind=computation}
A step $\text{S} \to \text{A}$ has $\Delta G^{\circ\prime} = \qty{+5.0}{kJ/mol}$, and no ATP takes part. S is held at 1.0 mmol/L, at 37 °C.

- *(a)* Below which concentration must the next enzyme keep A, so that the step runs?
- *(b)* Now three such steps follow each other, $\text{S} \to \text{A} \to \text{B} \to \text{C}$, and each has +5.0 kJ/mol. Below which concentration must C stay?
- *(c)* The cell is our model bacterium with 0.9 fL of water. After how many such steps would fewer than one molecule be left?
- *(d)* What does this say about long paths that build something?
:::

::: exercise exr:nrg-one-atom-in-atp {level=2 kind=context views=true}
Change one atom. In ATP an oxygen atom stands between the last phosphorus and the one before it. On paper, put a $\ce{CH2}$ group in its place, and leave all else as it was.

First view: draw both molecules as in @fig:nrg-atp, and count the charges at the phosphates. Second view: draw an enzyme that has a place for ATP beside its pocket. Does the new molecule fit? Third view: draw what must happen when the last group goes over to a sugar. Which bond breaks, and which atom has to take its two electrons?

Then say why the last group stays where it is. Laboratories use such molecules to take a picture of an enzyme with a full pocket. Why do they not use ATP itself?
:::

::: exercise exr:nrg-smell-of-bread {level=2 kind=context}
A dough smells a little of alcohol before it is baked, and the bread hardly does.

- *(a)* The bubbles of a loaf hold 1.5 litres of CO₂ at 25 °C, where one mole fills 24.5 litres. How many grams of ethanol have been made with this gas at least?
- *(b)* Why "at least"?
- *(c)* Gas and ethanol are made in equal numbers of molecules. Why do you find the one in the bubbles and the other one mostly in the water of the dough?
- *(d)* What happens to both in the oven? And why does this not work with salt, which is also in the water of the dough?
:::

::: exercise exr:nrg-foam-stops {level=2 kind=data}
@fig:nrg-problem-foam shows three glasses with 7 g of yeast in 150 mL of water. For each one the loss of a fourth glass without sugar has been taken away. A and B were at 38 °C, C at 20 °C. A and C got 20 g of sugar, and B got 5 g.

- *(a)* Which share of the possible CO₂ had come out of A and of B after 60 minutes?
- *(b)* A and B run together for 20 minutes, although A has four times as much sugar. What is the narrow place in this time?
- *(c)* Why does B stop below its limit of 2.57 g? Give two reasons that do not contradict each other.
- *(d)* After how many minutes in all would A have used up its sugar, if it went on at the rate of its last half hour? Would you believe the number?
- *(e)* Somebody says: "In B the yeast has died." How could the curve go on, if this were wrong and somebody stirred in another 5 g of sugar?
:::

::: figure fig:nrg-problem-foam {fig=b1-14-problem-yeast-curves width=0.95}
For @exr:nrg-foam-stops. Loss of mass by CO₂ after 0, 10, 20, 30, 40, 50 and 60 minutes. A: 0, 0.3, 1.0, 1.9, 2.8, 3.7, 4.6 g. B: 0, 0.3, 1.0, 1.8, 2.2, 2.3, 2.3 g. C: 0, 0.1, 0.2, 0.4, 0.6, 0.9, 1.2 g. Invented for this page, and no result of the lab.
:::

## An evening

::: exercise exr:nrg-steady-level {level=3 kind=derivation}
Take the small line of @eq:nrg-two-steps, in its steady state.

- *(a)* Derive the level $a$ of the station between the two steps, and show that $a/(Ks) = 1/(1 + Ke_2/e_1)$.
- *(b)* In @eq:nrg-flow the first step has the resistance $1/e_1$. Show that its *share* of the whole resistance is $1 - a/(Ks)$.
- *(c)* $a/(Ks)$ is $Q/K$ of the first step. Write its $\Delta G$ in the cell with it. How large is the share of a step that has −0.2 kJ/mol at 37 °C, and of one that has −5.9 kJ/mol?
- *(d)* Now three steps in a row. The level at each station, divided by the level that it would have at balance with S, is 1, 0.10 and 0.001. Compute $\Delta G$ and the share of the resistance for the first and for the second step. Is the step that falls farthest the narrow place?
:::

::: exercise exr:nrg-atp-of-a-bacterium {level=3 kind=estimation}
How many? A bacterium of 1 fL uses ten million ATP in a second [@bionumberspower2026] and divides after one hour. It has 3.0 million proteins with 300 residues each, and each residue costs about 4 ATP. In its 0.9 fL of water ATP stands at 9.6 mmol/L.

- *(a)* How many ATP does it use from one division to the next?
- *(b)* Which part of this is the price of its protein?
- *(c)* How long would the stock of ATP last without loading?
- *(d)* How many molecules of glucose does it burn for all this, at 30 ATP each? How heavy are they, and how heavy is the bacterium itself without its water, if it weighs 1 pg and 70 percent of that is water?
:::

::: exercise exr:nrg-brake-at-the-end {level=3 kind=context}
An engineer builds a path $\text{A} \to \text{B} \to \text{C} \to \text{P}$ and lets P slow the *last* enzyme, because "there it works fastest". The flow is 1.0 mmol/L in a second. Now the need for P falls to one half, and the last step slows down as it should.

- *(a)* By how much has C risen after one minute, if the steps before it go on as before? Compare this with the 9.6 mmol/L of ATP in a bacterium.
- *(b)* Name two things that the cell loses by this, although it makes no P too much.
- *(c)* After some time the first steps do slow down. Why, without any brake?
- *(d)* In another path the line forks: from B one way goes to P and another way to R. Where do you put a brake for P, and where one for R? Why should neither of them close the step from A to B by itself?
:::

::: exercise exr:nrg-nothing-shared {level=3 kind=derivation}
In one vessel are glucose, phosphate, ATP and ADP. The phosphate is held at 10 mmol/L. $K_1 = 0.0038$ belongs to @eq:nrg-sugar and $K_2 = 2.2 \times 10^5$ to @eq:nrg-atp, both at 25 °C and for concentrations in mol/L.

- *(a)* Two enzymes are there: one lets glucose take free phosphate, the other one lets water split ATP. Write down the ratio of glucose phosphate to glucose at balance. Does it contain anything of ATP?
- *(b)* Now only one enzyme is there, and it hands the group from ATP to glucose. Write its balance with $K_1K_2$. How large is the ratio, while the cell holds 17 ATP for each ADP?
- *(c)* All three enzymes are there, and nobody loads new ATP. Show that the ratio falls back to the one in (a).
- *(d)* So what must be true of the enzyme that hands the group over, and of the reaction of ATP with water, for a joined reaction to be of any use?
:::
