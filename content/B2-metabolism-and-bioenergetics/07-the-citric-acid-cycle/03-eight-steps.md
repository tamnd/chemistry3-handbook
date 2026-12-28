---
title: Eight Steps
---

You know the idea now. This section has the names. Do not learn them as a list. At each station ask one question: *what is this step for?*

## Around the circle {#sec:cit-around}

::: definition def:cit-cycle (Citric acid cycle) {lean="none: a definition"}
The **citric acid cycle** is a closed path of eight reactions. In each turn an acetyl group joins oxaloacetate, two molecules of $\ce{CO2}$ leave, four pairs of electrons go on trays, one GTP or ATP is made, and one oxaloacetate comes back.
:::

It has other names: the *tricarboxylic acid cycle*, because citrate has three carboxylates, and the *Krebs cycle*. In our cells it runs in the matrix, the inner room of the mitochondrion [@wikipediacitricacidcycle2026].

::: figure fig:cit-stations {fig=b2-07-eight-stations width=1 interactive=walk-the-eight-steps}
The eight stations. The number on each arrow is the number of the step. Beside the arrow stands what goes in and what comes out.
:::

| Step | What happens | What it is for | What comes out |
| ---: | ------------------------------ | ------------------------------ | ---------------- |
| 1 | acetyl−CoA and oxaloacetate make citrate | two carbon atoms get a carrier | CoA−SH |
| 2 | citrate becomes isocitrate | the OH moves to a place where it can become a C=O | |
| 3 | isocitrate becomes 2-oxoglutarate | C=O at the right distance, the first $\ce{CO2}$ goes | $\ce{CO2}$, NADH |
| 4 | 2-oxoglutarate becomes succinyl−CoA | as with pyruvate, the second $\ce{CO2}$ goes | $\ce{CO2}$, NADH |
| 5 | succinyl−CoA becomes succinate | the thioester pays for a phosphate bond | GTP or ATP, CoA−SH |
| 6 | succinate becomes fumarate | two H go, a C=C comes | $\ce{FADH2}$ |
| 7 | fumarate becomes malate | water brings an OH | |
| 8 | malate becomes oxaloacetate | the OH becomes a C=O | NADH |

Cut the circle in the middle. *Steps 1 to 4 get rid of two carbon atoms. Steps 5 to 8 get the C=O back.* The second half has a rhythm that you will meet in fat as well: take two H and make a C=C, add water and get an OH, take two H more and get a C=O.

Two small things. In step 6 the tray is not NAD⁺ but FAD, and it does not float away. It is built into the enzyme, and the enzyme sits in the inner membrane. Chapter 10 empties this tray on the spot. And in step 5 there are two enzymes, one that makes GTP and one that makes ATP [@wikipediacitricacidcycle2026]. We write GTP, and we count it like ATP.

## The books of one turn {#sec:cit-books}

Add up the eight reactions. All that is made in one step and used in the next one drops out, and this is left:

$$ \begin{aligned} & \text{acetyl-CoA} + 3\,\ce{NAD+} + \ce{FAD} + \ce{GDP} + \mathrm{P_i} + 2\,\ce{H2O} \\ &\quad \longrightarrow 2\,\ce{CO2} + \ce{CoA-SH} + 3\,\ce{NADH} + 2\,\ce{H+} + \ce{FADH2} + \ce{GTP} \end{aligned} $$ {#eq:cit-one-turn}

This is no new law. It is the sum of eight lines, as a bill is the sum of what you bought. (How many H⁺ one writes depends on how one writes the phosphates. We take the ions at a pH a little above 7.)

Oxaloacetate stands on neither side. It went in and it came out. It is a helper, and in @sec:cit-which-first you will see that this is exactly how it was found.

::: example ex:cit-one-turn (Do the electrons agree?)
Four trays with two electrons each came out. Did the acetyl group have eight electrons to give?

Now write the burning of the group on paper. A thioester and the acid from which it is made have the same electrons, so we may count with acetate:
$$ \ce{CH3COO- + 2 O2 + H+ -> 2 CO2 + 2 H2O}. $$
Two molecules of $\ce{O2}$ take $2 \times 4 = 8$ electrons. On the other side, $3 \times 2$ in NADH and $1 \times 2$ in $\ce{FADH2}$ are 8.

*What this means:* nothing is lost and nothing comes from nowhere. All electrons of the two carbon atoms sit on trays now. Not one of them has touched oxygen yet.
:::

You can keep this book at each station. Count how many electrons the molecule could still give to oxygen: citrate 18, isocitrate 18, 2-oxoglutarate 16, succinate 14, fumarate 12, malate 12, oxaloacetate 10. Each tray takes away two, and a step without a tray takes nothing (@fig:cit-electrons).

::: figure fig:cit-electrons {fig=b2-07-eight-electrons width=1}
The four books of one turn. Left, one acetyl group and its four full trays. Right, the table.
:::

Now a question with a trap. *Where do the four oxygen atoms of the two $\ce{CO2}$ come from?* Look at the left side of @eq:cit-one-turn. There is no $\ce{O2}$. One came with the acetyl group. Two come from the two molecules of water. The last one comes from the phosphate, which hands one of its oxygen atoms to succinate in step 5. The oxygen that you breathe is nowhere to be seen.

This is a balance over many turns. It does not follow a single atom. The two $\ce{CO2}$ of one turn are old carboxylates of oxaloacetate, and they take their old oxygen atoms along. The new ones stay in the circle and leave later.

## The step that goes uphill {#sec:cit-uphill}

Look at step 8. Malate gives two electrons to NAD⁺. The potentials of Chapter 4 say something alarming: −0.17 V for oxaloacetate and malate, −0.32 V for NAD⁺ and NADH. Malate holds its electrons *more* tightly than NADH does. Filling this tray costs Gibbs energy.

::: example ex:cit-hard-step (How little oxaloacetate is there?)
How large is the climb, and how much oxaloacetate stands in balance with malate?

The two electrons go from −0.17 V up to −0.32 V. With $F$ = 96.485 kJ/(mol V):
$$ \Delta G^{\circ\prime} = -2 \times \qty{96.485}{} \times (-\qty{0.32}{} - (-\qty{0.17}{})) = +\qty{28.9}{}\ \mathrm{kJ/mol}. $$
At 25 °C the constant of this balance is $e^{-28.95/2.479} = 8.5 \times 10^{-6}$. Suppose that a mitochondrion holds 1 mmol/L malate and eight NAD⁺ for each NADH. Then
$$ [\text{oxaloacetate}] = \qty{8.5}{} \times 10^{-6} \times 8 \times 1\ \mathrm{mmol/L} = \qty{6.8}{} \times 10^{-5}\ \mathrm{mmol/L} = \qty{0.07}{}\ \text{µmol/L}. $$

*What this means:* for each oxaloacetate there are about 15,000 molecules of malate. (The table belongs to 25 °C, and a mitochondrion of ours is at 37 °C. That moves the numbers a little. The pH moves them more: the table belongs to pH 7, and step 8 gives off an H⁺. At pH 8 there would be ten times as much oxaloacetate, still less than 1 µmol/L.) If step 1 waited for more, the circle would stand still.
:::

::: figure fig:cit-hard-step {fig=b2-07-hard-step-is-pulled width=1}
Step 8 and step 1 on one scale of Gibbs energy. Left, with all things at the standard state, step 8 is a wall. Right, with 0.07 µmol/L oxaloacetate, it is level, and step 1 keeps it that low. (For step 1 we took the −31 kJ/mol of a thioester bond [@wikipediaacetylcoa2026], and on the right 0.1 mmol/L citrate and as much free coenzyme A as loaded.)
:::

Step 1 does not wait. The broken thioester pushes it so hard that it takes oxaloacetate even when there is almost none. It drains the little puddle, and malate runs after it. A step uphill is pulled by the step behind it. This is why the first push had to be so strong, and why the circle needs its sulfur.

::: example ex:cit-how-fast (How many turns in a day?)
The person of Chapter 1 takes in 21.7 mol of $\ce{O2}$ on a quiet day. How many moles of acetyl groups can go through the circle?

Each acetyl group has eight electrons, enough for two $\ce{O2}$. So at most
$$ \qty{21.7}{} / 2 = \qty{10.9}{}\ \mathrm{mol}. $$

*What this means:* not all oxygen goes to acetyl groups, for the trays of the earlier steps need some as well. So 11 mol is a ceiling. If they all came from sugar, it would be two thirds of that, about 7 mol. Oxaloacetate for so many turns weighs nearly 1 kg. No mitochondrion holds that. The same molecules go round and round.
:::

::: check chk:cit-one-turn
@fig:cit-check-turn shows the bill of one turn with four empty boxes.

1. Fill the boxes.
2. Two turns belong to one molecule of glucose. How many trays come out of the circle for one glucose, and of which kind?
3. In which steps does carbon leave, and in which steps are trays filled? Are they the same steps?
4. Why is oxaloacetate not on the bill?
:::

::: figure fig:cit-check-turn {fig=b2-07-check-one-turn width=1}
For @chk:cit-one-turn. What goes into one turn stands on the left, and what comes out stands on the right.
:::
