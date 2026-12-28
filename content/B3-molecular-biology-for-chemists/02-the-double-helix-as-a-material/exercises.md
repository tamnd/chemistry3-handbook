---
title: Problems
---

Use the ten steps of @sec:dna-sum, which @fig:dhm-ten-steps shows too. They are for 37 °C and 1 mol/L of salt. An end costs 4.05 kJ/mol with G or C, and 4.31 with A or T. At 37 °C $RT = 2.579$ kJ/mol. The letters are pieces of the gene of insulin, and everything is on paper.

## First steps

::: exercise exr:dhm-five-steps {level=1 kind=computation}
The word for the first amino acid of the insulin gene begins the piece ATGGCC.

1. Write the five steps of this helix and their values.
2. Add them with the two ends. What is $\Delta G^\circ$ at 37 °C?
3. Compute the constant for the closing of the helix.
4. By how much would the sum change if you forgot the two ends? And the constant?
:::

::: exercise exr:dhm-order-four {level=1 kind=context views=true}
Four helices of eight pairs, one strand printed: TTTTTAAA, CTACCTAG, TTGCGTCA, GGCCGCCC.

1. Count G and C in each of them. Which one is the weakest, and which one the firmest?
2. Two of them have the same number of G and C. Draw both as stacks of eight plates. Mark each step with "weak", "middle" or "strong".
3. Which of the two is firmer? Say why without a full sum.
4. Now add the steps of these two. How large is the difference?
:::

::: exercise exr:dhm-three-salts {level=1 kind=computation}
The helix of AGGGAGCAGATGCTGGTAC has 18 steps, with $\Delta H^\circ = -608.8$ kJ/mol and $\Delta S^\circ = -1632.6$ J/(mol K) in 1 mol/L of salt. The strands together are 1 µmol/L.

1. Compute the term of the salt for 0.15, 0.05 and 0.01 mol/L.
2. Find the three melting temperatures.
3. The other helix of this chapter, with 20 pairs, melts at 57.2 °C in 0.05 mol/L. What is special about the two of them?
4. How many degrees does this helix lose when the salt gets ten times less?
:::

::: exercise exr:dhm-which-end {level=1 kind=context views=true}
A student draws a short helix. Above is 5′-AATAAAGCCC-3′, and below is 5′-TTATTTCGGG-3′. Each letter stands over its partner.

1. What is wrong with the drawing? Write the lower line as it should be.
2. Draw the helix as a row of ten plates between two arrows.
3. At which end does this helix open more often? Compare the first three steps with the last three.
4. In the drawing of the student each letter has the right partner. Why would these two strands still make no helix?
:::

## Two ideas at once

::: exercise exr:dhm-first-bubble {level=2 kind=context views=true}
Here are 60 letters of the gene of insulin, from number 530 to number 589:

AGGGGGTCAG GTGCACTTTT TTAAAAAGAA GTTCTCTTGG TCACGTCCTA AAAGTGACCA

1. Mark the longest row with nothing but A and T. How many letters does it have, and which numbers?
2. Compute the mean worth of a step inside this row. Do the same for the first eleven letters.
3. Draw the piece at 86 °C, with the open part as two arcs. Compare it with @fig:dhm-long-opens.
4. There is another short row with only A and T further to the right. Why does the helix not open there first?
:::

::: exercise exr:dhm-other-order {level=2 kind=computation}
The gene has the two pieces TGCAGGCA and GACCTAGG.

1. Show that both have the same letters.
2. Add the steps for both.
3. By which factor do the two constants differ?
4. The firmer one has weak pairs at both of its ends. Where does it get its strength from?
:::

::: exercise exr:dhm-three-prices {level=2 kind=computation}
1. Compute the share of errors at 37 °C for wrong pairs that cost 5, 15 and 25 kJ/mol.
2. One of the three needs the full formula and not the short one. Which one, and how large is the difference?
3. Which price gives one error in a million?
4. At the end of a strand a pair of G with T costs only 0.8 kJ/mol more than the right one. What share is this?
:::

::: exercise exr:dhm-formamide {level=2 kind=context views=true}
Formamide is $\ce{H-CO-NH2}$. Each mol/L of it in the water lowers the melting temperature of a long DNA by 2.4 to 2.9 degrees [@blake1996].

1. Draw formamide. Which of its groups give a hydrogen bond, and which take one?
2. Draw it beside the edge of an A that has lost its partner.
3. Water can make these bonds too. So this by itself cannot be the whole answer. What else could formamide do, if you think of the faces of the plates?
4. By how many degrees does the melting temperature fall in 2 mol/L of formamide? To which change of the salt does this correspond for a long DNA?
:::

::: exercise exr:dhm-two-curves {level=2 kind=data}
::: figure fig:dhm-problem-curves {fig=b3-02-problem-one-pair-wrong width=1}
The share of open helices for two helices of twenty pairs in the same water. One of them has a single wrong pair in the middle. Computed for this page.
:::

1. Read the two melting temperatures from @fig:dhm-problem-curves. Which curve belongs to the helix with the wrong pair?
2. Estimate the price of the wrong pair with @eq:dhm-tm-shift. Take $|\Delta S|$ = 1955 J/(mol K).
3. Which share of errors does this price give at 37 °C?
4. At which temperature would you look if you wanted to tell the two helices apart as well as possible?
:::

::: exercise exr:dhm-one-turn {level=2 kind=computation}
1. How many phosphates are in one turn of the helix, and how long is this turn?
2. Two charges of one electron each stand at a distance $r$ in water. Their energy is $1.77\ \text{kJ nm/mol}$ divided by $r$. Compute it for two neighbours in a strand, with $r = 0.68$ nm. Compare it with $RT$.
3. The cloud lowers it by the factor $\mathrm{e}^{-r/\lambda}$, where $\lambda$ is the Debye length. Compute the energy for 0.15 mol/L of salt, with 0.78 nm, and for 0.01 mol/L, with 3.04 nm.
4. The helix has 19 such neighbours in each strand of twenty letters. Why can you not simply multiply?
:::

::: exercise exr:dhm-hairpin {level=2 kind=context views=true}
A *hairpin* is a single strand that pairs with itself. The gene has the letters GCATTGTGGAACAATGC, from number 1294 to 1310.

1. Find the two ends that fit each other, and draw the hairpin. How many pairs does it have, and which letters are in the loop?
2. Add the steps of its stem. Leave the ends and the loop out.
3. Why does its melting temperature not depend on how much of it is in the water?
4. Two such strands could also pair with *each other*. When does this happen more often?
:::

::: exercise exr:dhm-sea-and-cell {level=2 kind=context}
The sea has 0.47 mol of sodium and 0.053 mol of magnesium in a kilogram [@wikipediaseawater2026]. A cell of a mammal has about 0.11 mol/L of potassium and sodium together [@bionumbersions2026], and free magnesium of the order of 1 mmol/L [@wikipediamagnesiuminbiology2026].

1. The cell has four times less of the single ions. How many degrees would this cost a short helix, by @law:dhm-salt?
2. Compute the ratio of @sec:dhm-magnesium for both waters. Which ions decide?
3. Why is the true difference smaller than your number from part 1?
4. In a cell most of the DNA has company in the water. What else has positive charges and could do the work of salt?
:::

## A long evening

::: exercise exr:dhm-gene-by-pairing {level=3 kind=estimation}
Think of a cell that copies its DNA by pairing in equilibrium and by nothing else.

1. The gene of insulin has 1431 letters. How many of them are wrong after one copy if a wrong pair costs 8, 14 or 24 kJ/mol?
2. Do the same for the DNA of *E. coli* with 4.64 million pairs, for the best of the three prices.
3. A real cell of *E. coli* makes one lasting error in about 1000 generations. Which price would pairing need for this?
4. By how many kJ/mol is the best wrong pair too cheap? What kinds of help can you think of?
:::

::: exercise exr:dhm-two-crowds {level=3 kind=derivation}
Two letters compete for one open place. The right one has the concentration $c_r$ and the wrong one $c_w$. The place binds each of them in equilibrium, and the wrong one is worse by $\Delta\Delta G$.

1. Show that the share of the wrong one among the filled places is
$$ f = \frac{1}{1 + \dfrac{c_r}{c_w}\,\mathrm{e}^{\Delta\Delta G/RT}} . $$
2. The wrong letter is ten times as concentrated as the right one. How many kJ/mol of the price are lost by this at 37 °C?
3. In a cell three wrong letters compete with one right one. What is $f$ if all four have the same concentration and all three wrong ones the same price?
4. What does the formula say about a cell that runs short of one of the four letters?
:::

::: exercise exr:dhm-chromosome-ball {level=3 kind=estimation}
Chromosome 11 of the human has 135.09 million pairs [@wikipediachromosome112026], and the largest one has 249 million [@wikipediachromosome12026].

1. How long is the thread of chromosome 11?
2. How wide would its loose ball be? Take $P = 50$ nm.
3. Show that the thread is $\sqrt{L/2P}$ times as long as its ball is wide. Compute this number.
4. The largest chromosome has 1.84 times as many pairs. How much wider is its ball?
5. Which persistence length would the thread of chromosome 11 need to make a ball of 6 µm? What does this tell you about the packing?
:::

::: exercise exr:dhm-slope-of-salt {level=3 kind=derivation}
Let the entropy of forming a helix with $n$ steps change with the salt by $a\,n\ln c$, with $a = 1.54$ J/(mol K). The enthalpy stays the same.

1. Show from @eq:dna-melt that
$$ \frac{\mathrm{d}T_\mathrm{m}}{\mathrm{d}\ln c} = -\frac{a\,n\,T_\mathrm{m}^2}{\Delta H^\circ} . $$
2. Compute the slope for the helix of 20 pairs at 57.2 °C, with $\Delta H^\circ = -646$ kJ/mol. How many degrees is this for a factor of ten?
3. Show that for a long helix the slope does not depend on $n$. Compute it at 87 °C with −34.9 kJ/mol for a step.
4. For long helices one measures 16.6 degrees for a factor of ten. Compare. What must be different in a long helix?
:::
