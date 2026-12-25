---
title: Problems
---

Unless the text says something else, both sorts of ends are there in equal numbers, no rings form, and a "unit" is one monomer in the chain. Molar masses in g/mol: water 18.015, ethane-1,2-diol 62.07, terephthalic acid 166.13, hexanedioic acid 146.14, butane-1,4-diamine 88.15, ethanoic acid 60.05. The mean mass of a unit is 113.16 for nylon 6,6, 96.09 for PET and 91.07 for PEF. All work here is on paper. No problem asks how to make a polymer.

## Short ones {#sec:stg-short-ones}

::: exercise exr:stg-length-from-p {level=1 kind=computation}
Compute the mean length for the conversions 0.970, 0.985 and 0.9975. How many chains are left of 1000 units each time? What is the number average of a PET with the last conversion?
:::

::: exercise exr:stg-crowd-at-80 {level=1 kind=data}
**Count the chains.** @fig:stg-problem-crowd-at-80 shows a crowd of units. Count the units and the chains. Compute the links, the conversion and the mean length. What is the length that you meet most often, and how long is the longest chain? Which of the three numbers would you tell somebody who asks "how long are the chains"?
:::

::: figure fig:stg-problem-crowd-at-80 {fig=m1-04-problem-crowd-at-80 width=1}
Each square is one unit, and neighbours in a row are joined. A program made the crowd by chance. Simulated.
:::

::: exercise exr:stg-unit-from-two {level=1 kind=derivation views=true}
Butane-1,4-diamine is $\ce{H2N(CH2)4NH2}$, and hexanedioic acid is $\ce{HOOC(CH2)4COOH}$. Draw both molecules. Then draw a piece of the chain with three links, and mark the atoms that left as water. Last, draw the repeat unit between two brackets. What is its molar mass, and what is $M_0$? The name of this nylon has two numbers. Which ones?
:::

::: exercise exr:stg-water-of-a-kilogram {level=1 kind=computation}
How many grams of water leave while 1 kg of the nylon of @exr:stg-unit-from-two forms? How many grams of monomers go in? Which of your numbers changes when the chains get longer than 100 units, and by how much at most?
:::

## Two ideas in each {#sec:stg-two-ideas}

::: exercise exr:stg-slip-and-conversion {level=2 kind=computation}
A recipe has $s = 0.98$. Compute the mean length at 98, 99, 99.5 and 100 percent of the scarce ends. Do it again for $s = 0.99$. A chemist stands at $p = 0.98$ and $s = 0.98$, and she can improve one thing: the conversion to 0.995, or the balance to 0.99. Which one is worth more? Would your advice be the same if she stood at $p = 0.995$ and could go to 0.9975?
:::

::: exercise exr:stg-two-recipes {level=2 kind=data views=true}
**Which one had the better balance?** @fig:stg-problem-two-recipes shows the mean length of two batches against time. The numbers are invented. Read three points of each curve and make a table. Which batch had equal ends, and how do you see it? Estimate the ceiling of the other one, and compute its balance from it. Then draw both batches as free ends for 100 units against time, with a logarithmic scale if you have one. Which batch would you stop after 6 hours, and which one after 24?
:::

::: figure fig:stg-problem-two-recipes {fig=m1-04-problem-two-recipes width=1}
Mean length of two batches, G and H, against time. Invented, computed from two rate laws.
:::

::: exercise exr:stg-a-stopper {level=2 kind=computation}
A nylon shall have a mean of 80 units and keep it. How many guests with one end does the count need for 1000 units, when the reaction goes to its end? The guest is ethanoic acid. How many grams of it belong to 1 kg of units? Somebody forgot that the monomers already hold 0.4 percent of a molecule with one end. What is the mean length then? This is a count on paper and no recipe.
:::

::: exercise exr:stg-length-that-stops {level=2 kind=derivation}
In a closed vessel the mean length of a polyamide stops at 12 units. What is $K$ of one link? Now the vessel holds water already at the start, one molecule for each unit. Derive the equation for $p$, and compute the new mean length. Test your equation with $w_0 = 0$.
:::

::: exercise exr:stg-name-the-moves {level=2 kind=derivation}
**Name the moves.** Look at @fig:stg-two-diol-ends. A base has taken a proton from the alcohol end of the right chain, and this end now attacks. Use the words of Volume O2, Chapter 5: which move comes first, and at which atom? Which move comes second, and what leaves? Draw the two steps with arrows, and write R for the rest of each chain. What else could leave in the second step? What would you see then?
:::

::: exercise exr:stg-twice-the-time {level=2 kind=computation}
A batch starts with single molecules and follows the straight line of @eq:stg-line. After 3 hours the mean length is 40. How long is it after 6 hours? When is it 200? How many of 1000 ends react in the first 3 hours, and how many in the next 3? A buyer says: "The second half of the time is wasted, because hardly anything reacts." Answer in two sentences.
:::

::: exercise exr:stg-another-catalyst {level=2 kind=data}
The authors of the lab data also used a second catalyst. At 205 °C its samples had 7414, 9619, 11,664, 12,376 and 12,737 g/mol after 0, 1, 2, 3.5 and 5 hours [@kasmi2017]. Compute the units and the missing links for 1000 units. Compare with the column of @lab:stg-from-conversion-to-chain: which batch has the longer chains at the start, and which one at the end? Which batch closed more links in the five hours? Can you say from these numbers which catalyst is the better one?
:::

## Longer ones {#sec:stg-longer-ones}

::: exercise exr:stg-two-sorts {level=3 kind=derivation}
Two monomers have two ends each. There are $n_\mathrm{A}$ molecules with acid ends and $n_\mathrm{B} > n_\mathrm{A}$ molecules with amine ends. Derive the mean length *without* counting ends: count pieces and links, as in @der:stg-count-the-molecules. Show that your result is @eq:stg-balance. Then show that for $p = 1$ each chain holds one amine molecule more than acid molecules. Last, prove that a mixture with $s < 1$ is always shorter than one with $s = 1$ at the same $p$.
:::

::: exercise exr:stg-vacuum-and-thin {level=3 kind=context}
A plant for a polyester wants 150 units, and its ends have $K = 4$. How many milligrams of water may be left in 1 kg of the melt? The unit has 96.09 g/mol. The water must travel to the surface. In a layer that is twice as thick it needs four times the time. What does this do to a tank that is 2 m deep, against a film of 1 mm? Explain to somebody who pays for the plant why the last part has a pump, why it has large turning discs that carry films of melt, and why both are missing in the first part. What would change if $K$ were 400?
:::

::: exercise exr:stg-ends-in-a-jacket {level=3 kind=estimation}
A fleece jacket holds about 400 g of PET. Take a number average of 19,200 g/mol. How many chains is that, and how many ends? How many links are in the jacket? One unit adds about 0.5 nm to a stretched chain. If you put all the chains in one line, how long is it? Compare it with the way from the Earth to the Sun, $1.5\times10^{11}$ m. In the wash some chains break. How many links must open in the jacket before the mean length is halved, and which share of all links is that?
:::

::: exercise exr:stg-old-bottles {level=3 kind=data views=true}
Old bottles come back, and their PET has a mean of 200 units. One way to use them again starts with ethane-1,2-diol. Each molecule of diol can open one ester link and sit at one of the two new ends. Compute the mean length after 5, 10, 20 and 50 molecules of diol for each 1000 units, and count the diol as a unit. Make a table, and draw the length and also the chains for 1000 units against the diol. Which of the two drawings is a straight line? How can the factory get back to 200 units, and what must leave? Why does the way through short chains make it easier to clean the melt? This is a count and no recipe.
:::

::: exercise exr:stg-why-the-salt {level=3 kind=context}
A factory of 1938 has two ways to nylon 6,6. In the first way it weighs the two monomers, and each weighing can be wrong by 0.5 percent. In the second way it makes the salt and cleans it by crystallization. What is the worst balance of the first way, and the longest chain that it allows? What is the mean at $p = 0.995$? In the second way a little of the diamine goes into the air while the salt is heated. What does that do to the balance, and how can the factory see it in the ends of the product? Carothers did not live to see the factory. Write to him in five sentences why the salt was a good idea.
:::
