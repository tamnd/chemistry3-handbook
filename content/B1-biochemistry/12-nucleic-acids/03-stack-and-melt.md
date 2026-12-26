---
title: Stack and melt
---

The two strands are not bound to each other by any bond between atoms that share electrons. Warm water can part them, and cold water lets them find each other again. This is useful, because a cell must open the double chain to read it. It is also a good question. Which of the weak forces does the work?

## Who holds the helix? {#sec:dna-who-holds}

Two answers offer themselves. The hydrogen bonds hold the pairs *side by side*. The flat faces of neighbours lie *on top of each other*, like coins in a roll. This second contact is called *stacking*. In it act the attraction between large flat rings and the water, which loses nothing when two oily faces close up.

Most people choose the hydrogen bonds. They are drawn in each picture as dotted lines, two for A with T and three for G with C. But ask what happens when a pair opens. The groups at the edge do not stay free. Water is there, and it makes hydrogen bonds with each of them. So nearly as many hydrogen bonds are won as are lost, and only the difference counts. When two faces part, water comes between them and wins little.

Somebody measured both parts. In a double chain one strand can have a cut. At the cut the two neighbours may lie on each other or not, and this gives the stacking without the pairing [@wikipediadnahelix2026].

::: figure fig:dna-stack {fig=b1-12-stack-does-most width=1}
What stacking and pairing give for each of the ten kinds of steps at 37 °C. A step is two pairs that lie on each other. A bar to the left holds the helix, and a bar to the right pulls it apart. The mark :: stands between two neighbours of one strand. Data from two pages of an encyclopaedia, turned into kJ/mol.
:::

Read @fig:dna-stack from the top to the bottom. The stacking bars are long for nearly all steps, from 0.8 to 9.1 kJ/mol. The pairing bars are short. A pair of A with T gives *nothing*. In water it even costs 0.3 kJ/mol. A pair of G with C gives 2.2 kJ/mol. With all sixteen steps in equal shares stacking gives 5.1 kJ/mol for a step and pairing 1.0 kJ/mol. So stacking does more than four fifths of the work.

What are the hydrogen bonds good for, then? They *choose*. A wrong pair has groups that point at each other and find no partner, neither in the pair nor in water. That costs much more than a right pair gives. So stacking pays for the helix, and the hydrogen bonds see to it that the right strands come together.

## Add up the neighbours {#sec:dna-sum}

Since a step is the unit of the work, you can compute a helix from its steps. There are four letters, so there are sixteen steps. But the step 5′-CA-3′ on one strand is 5′-TG-3′ on the other, and these two are the same thing seen from two sides. Ten kinds remain.

::: law law:dna-neighbours (The sum over neighbours) {lean="none: a rule from measured melting curves"}
The Gibbs energy of a short double helix in water is a sum. Each step from one pair to the next gives its own part, and each end costs something:

$$ \Delta G^\circ = \sum_{\text{steps}} \Delta G^\circ_{\text{step}} + \Delta G^\circ_{\text{first end}} + \Delta G^\circ_{\text{last end}} . $$ {#eq:dna-neighbours}

The same sum holds for $\Delta H^\circ$ and for $\Delta S^\circ$.
:::

| Step, 5′ to 3′ | On the other strand | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(mol K) | $\Delta G^\circ$ at 37 °C, kJ/mol |
| ------- | ------- | -------: | -------: | -------: |
| AA | TT | −33.1 | −92.9 | −4.26 |
| AT | AT | −30.1 | −85.4 | −3.67 |
| TA | TA | −30.1 | −89.1 | −2.50 |
| CA | TG | −35.6 | −95.0 | −6.12 |
| GT | AC | −35.1 | −93.7 | −6.09 |
| CT | AG | −32.6 | −87.9 | −5.40 |
| GA | TC | −34.3 | −92.9 | −5.51 |
| CG | CG | −44.4 | −113.8 | −9.07 |
| GC | GC | −41.0 | −102.1 | −9.36 |
| GG | CC | −33.5 | −83.3 | −7.66 |
| end with A or T | | 9.6 | 17.2 | 4.31 |
| end with G or C | | 0.4 | −11.7 | 4.05 |

The table holds for 1 mol/L of table salt [@wikipedianucthermo2026]. These numbers are larger than the bars of the last figure, because the salt and the way to measure were different. Compare numbers within one set only.

::: example ex:dna-sum (One short helix)
**How firm is the helix of CGTTGA with its partner at 37 °C?** *Take the steps from the table.*

*Read the steps along the strand:* CG, GT, TT, TG, GA. TT is the row AA, seen from the other strand, and TG is the row CA.

*Add.* $-9.07 - 6.09 - 4.26 - 6.12 - 5.51 = -31.05$ kJ/mol. One end is C and costs 4.05, and the other end is A and costs 4.31. The sum of all is $-31.05 + 8.36 = -22.69$ kJ/mol, and this is $\Delta G^\circ$.

*Compare.* The page with the table gives −22.4 kJ/mol for the same helix, because it adds values that were rounded in another unit. A measurement gave −21.8 kJ/mol [@wikipedianucthermo2026]. The sum is right within one kilojoule per mole.

*Check the size.* The equilibrium constant is e to the power $22.69/2.579 = 8.80$, about 6600. That is much, and still a helix of six pairs is weak. With one micromole per litre of strands fewer than one in a hundred is in a helix.
:::

::: figure fig:dna-add-up {fig=b1-12-add-up-a-helix width=1}
The sum for CGTTGA as a staircase. Each step goes down by its part, and the two ends go up again.
:::

## When does it melt? {#sec:dna-melt}

Two strands in one helix have much less freedom than two free ones, so $\Delta S^\circ$ is negative. Forming the helix gives off heat, so $\Delta H^\circ$ is negative too. In the cold the heat wins, and in the warm the freedom. This opening is the **melting of DNA**. The temperature at which half of all strands are in a helix is called the *melting temperature*, $T_\mathrm{m}$. The word is borrowed. No crystal melts here, and the helix opens in water.

::: figure fig:dna-melting {fig=b1-12-melting-by-light width=1}
Melting seen by light. The curve is computed for CGCGCGCG at one micromole per litre. The absorbance at 260 nm rises by 37 percent when all helices have opened. The melting temperature is where half of the rise is done.
:::

One can watch it. Bases absorb ultraviolet light with a wavelength of 260 nm. In a stack they absorb less than when they are free. On melting the absorbance rises by about 37 percent [@wikipediahyperchromicity2026]. So a lamp, a cell with the solution and a slow heater give the curve of @fig:dna-melting.

How does $T_\mathrm{m}$ depend on the sum? Take a strand that pairs with a copy of itself, such as CGCGCGCG, with the concentration $C$ in all. At the melting temperature half of the strands are free, $C/2$, and the other half is in helices, two in each, so $C/4$. Then $K = (C/4)/(C/2)^2 = 1/C$. For two different strands with $C/2$ each, half of each is free, $C/4$, and the helices have $C/4$ too. Then $K = 4/C$. Put this into $\Delta H^\circ - T\Delta S^\circ = -RT\ln K$ and solve for $T$:

$$ T_\mathrm{m} = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln C} \quad\text{(one strand with its copy)}, \qquad T_\mathrm{m} = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln (C/4)} \quad\text{(two different strands)}. $$ {#eq:dna-melt}

$C$ is the number that stands before mol/L. *More strands melt later.* This is odd for a melting point, and natural for a balance in which two become one.

A strand with its own copy needs one more thing. Such a helix looks the same when you turn it end over end. So it has only half as many ways to be there, and its entropy is smaller by $R\ln 2 = 5.8$ J/(mol K).

::: example ex:dna-two-helices (Eight pairs of CG against eight of AT)
**At which temperatures do CGCGCGCG and ATATATAT melt, both with 1 µmol/L of strands?** *Each strand pairs with a copy of itself.*

*CGCGCGCG* has four steps CG and three steps GC, and two ends with C or G.
$$ \begin{aligned} \Delta H^\circ &= 4(-\qty{44.4}{}) + 3(-\qty{41.0}{}) + 2(\qty{0.4}{}) = -\qty{299.8}{}\ \mathrm{kJ/mol}, \\ \Delta S^\circ &= 4(-\qty{113.8}{}) + 3(-\qty{102.1}{}) + 2(-\qty{11.7}{}) - \qty{5.8}{} = -\qty{790.7}{}\ \mathrm{J/(mol\,K)}. \end{aligned} $$

$R\ln(10^{-6}) = -114.9$ J/(mol K). So $T_\mathrm{m} = 299{,}800/905.6 = 331.1$ K, or 57.9 °C.

*ATATATAT* has four steps AT and three steps TA. The same way gives a heat of −191.5 kJ/mol and an entropy of −580.3 J/(mol K), so $T_\mathrm{m} = 191{,}500/695.2 = 275.5$ K, or 2.3 °C.

*Compare with your guess.* The difference is 56 degrees, for one kind of letter against the other. *Check.* Is it the hydrogen bonds? CG has three and AT has two. But GGGGCCCC has the same number of hydrogen bonds as CGCGCGCG, and it melts at 50.2 °C. The order of the letters counts too, and only the steps know the order.
:::

::: figure fig:dna-slide {fig=b1-12-slide-the-sequence interactive=slide-the-sequence width=1}
The melting of six short helices. The strands are invented for this page. On the screen you choose one of them and change its amount, and you read the melting temperature.
:::

Long helices melt at higher temperatures, for the ends cost less for each pair. They also melt in a narrow range. With a thousand pairs a small change of temperature is multiplied by a thousand in the sum.

## Salt holds the charges {#sec:dna-salt}

Put a double chain into pure water, and it comes apart at a much lower temperature. Why? Each strand has a negative charge at each letter. In 0.332 nm of the double chain there are two charges, six in each nanometre. They push each other away, along the strand and across the grooves.

::: figure fig:dna-salt {fig=b1-12-salt-holds-charges width=1}
A piece of the double chain from the end, in little salt and in much salt. Around the negative phosphates there are more positive ions than negative ones. With more salt this cloud is denser and closer, and the strands feel less of each other's charge.
:::

Salt helps. Positive ions such as $\ce{Na+}$ gather around the chain, and their cloud hides a part of the charge. The page on this light gives a rule: ten times more salt with single charges raises $T_\mathrm{m}$ by about 16.6 degrees [@wikipediahyperchromicity2026]. It holds for long chains and not for each amount of salt. The table above is for much salt, so in thin salt water all its helices melt earlier.

In a cell the charge is hidden by ions, and also by proteins that are full of positive side chains. That is a question of @sec:dna-packing.

::: check chk:dna-first-to-melt
@fig:dna-first-to-melt has three melting curves, P, Q and R. The helices are ACGTACGT, AAAATTTT and CGCGAATTCGCG, all at 1 µmol/L and in the same salt.

1. Which curve belongs to which helix? You need no sum, only two reasons.
2. Read the three melting temperatures.
3. Which of the curves moves to the left when you take ten times less of the strands?
4. Somebody measures curve Q again in water with less salt. Where does it move, and why?
:::

::: figure fig:dna-first-to-melt {fig=b1-12-check-first-to-melt width=1}
For @chk:dna-first-to-melt. Three computed curves. The strands are invented, except the last one, which is the one of 1BNA.
:::
