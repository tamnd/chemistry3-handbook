---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Where a problem says "made up", the numbers are ours and nobody has measured them. The problems are for paper. None asks you to cook, mix, open or taste anything.

## First steps

::: exercise exr:egg-three-centimetres {level=1 kind=computation}
A flat piece of fish is 3 cm thick and hot on both sides. After what time has its middle gone nine tenths of the way? Use @eq:egg-square with $\alpha = 1.4 \times 10^{-7}$ m²/s. The same fish is folded, so that it is 6 cm thick. What now?
:::

::: exercise exr:egg-name-the-hold {level=1 kind=context}
Look at the three holds of @fig:egg-what-holds. Which one gives way in each of these cases?

- A: A jelly of whey protein is stirred with a substance that opens S-S bridges, and it gets soft.
- B: Milk gets a salt that catches all of its calcium. Now an enzyme can cut off the hair, and still no curd forms.
- C: A soap goes around the oily parts of open chains. The chains no longer find each other.
:::

::: exercise exr:egg-quarter-kilo {level=1 kind=computation}
How much dry gluten is in 250 g of flour with 11 percent of protein, if 80 percent of the protein is gluten? How much is it in 250 g of cake flour with 7 percent? What would you expect for the wet gluten in each case?
:::

::: exercise exr:egg-read-the-loss {level=1 kind=data}
Read from @fig:egg-juice how much beef loses at 65 °C, halfway between two dots. What is left of 200 g? Between which two temperatures does the group that loses most get to a loss of a third?
:::

## Two ideas at once

::: exercise exr:egg-slow-egg {level=2 kind=context views=true}
An egg lies for 45 minutes in water of 65 °C, and another one for 6 minutes in boiling water. Use @fig:egg-slow-egg and @ex:egg-how-long. What does each egg look like when it is opened? Then tell the story of the first egg from three sides: what the eye sees, what the balls of ovotransferrin and of ovalbumin do, and where the point lies on the map.
:::

::: exercise exr:egg-brine {level=2 kind=context}
Two equal pieces of meat have 1000 g each. One lies in salt water first and takes up 80 g of it. Both are cooked in the same way. The first one loses 22 percent of the mass that it had when the cooking began, the second one 27 percent. The numbers are made up. How heavy are the two pieces at the end? Somebody says: "The salt kept all of this juice in the meat." How much of the difference is water that came from the brine? What do we know about how the salt does it?
:::

::: exercise exr:egg-sour-milk {level=2 kind=data}
Skim milk was brought to one of four pH values, then heated for ten minutes or not, and then made sour slowly at 30 °C. The table shows the pH at which it began to set [@ahmadi2024].

| pH before heating | not heated | 80 °C | 90 °C |
| --- | --- | --- | --- |
| 6.3 | 5.05 | 4.98 | 4.79 |
| 6.6 | 4.66 | 5.13 | 5.22 |
| 6.9 | 4.77 | 5.25 | 5.43 |
| 7.2 | 4.79 | 5.36 | 5.44 |

Draw the three columns as three lines against the pH before heating. What does heating do at pH 6.6, 6.9 and 7.2, and what does it do at 6.3? Then let ordinary milk, pH 6.6, get sour by 0.5 pH units an hour, a made-up speed. After how many hours does it set without heating and after heating to 90 °C?
:::

::: exercise exr:egg-nitrogen-of-milk {level=2 kind=computation views=true}
A laboratory finds 0.53 g of nitrogen in 100 g of milk. How much protein is this with the factor for milk, 6.38? How much is it with the common factor, 6.25? In truth 5 percent of the nitrogen of this milk sits in small molecules that are no protein. How much protein is there then? Say what each of these three sees: the person who drinks the milk, the laboratory, and somebody who could look at the molecules.
:::

::: exercise exr:egg-one-hour {level=2 kind=computation}
@fig:egg-problem-slabs shows the middle of two flat pieces, P and Q, that went into water of 60 °C at the same moment. P is 2 cm thick. How thick is Q? How thick may a piece be, if its middle has to have gone nine tenths of the way after one hour? And after half an hour? These are times for the heat to walk in, and no cooking times (@sec:egg-two-questions).
:::

::: figure fig:egg-problem-slabs {fig=e3-04-problem-two-slabs width=1}
For @exr:egg-one-hour. The temperature in the middle of two flat pieces, computed.
:::

::: exercise exr:egg-check-a-sentence {level=2 kind=context}
Check this text. We made it up for this problem. "Sear the roast on all sides first. The crust closes the pores, so the juice stays inside. That is why a seared roast weighs more at the end. A roast without a crust gets dry because its proteins are cut into small pieces by the heat, and small pieces cannot hold water." Find each claim, and say what is wrong or right about it and which number or which figure of this chapter you would show.
:::

## A long evening

::: exercise exr:egg-derive-the-square {level=3 kind=derivation}
Derive the form of @eq:egg-square without solving any equation. First use only the units: from a thickness $d$ in metres and a diffusivity $\alpha$ in m²/s, which time can one build? Then do it with a picture: heat is handed on in random steps to the left and to the right, each of length $\ell$ and each in the time $t_1$. How many steps does it take to get a distance $L$ away? What do the two ways leave open, and where does the 4 come from?
:::

::: exercise exr:egg-two-hurdles {level=3 kind=data}
Take the table of @sec:egg-clock. From the times at 60 and 70 °C, compute the activation energy of the yolk and of the white with

$$ E_\mathrm{a} = \frac{R \ln (t_1/t_2)}{1/T_1 - 1/T_2} $$

Compare with a reaction that has 50 kJ/mol: how many times faster does it get in the same ten degrees? Why do the two lines of @fig:egg-slow-egg come closer to each other to the right? Start from the times at 75 °C: at which temperature would the two lines meet? Is this answer worth anything?
:::

::: exercise exr:egg-find-the-gel-point {level=3 kind=data views=true}
An instrument moves a sample of egg white a tiny bit to and fro while it is heated by 1 °C a minute, and it gives the stiffness $G$. The numbers are made up, and their shape is like the one that Kuang and others [@kuang2023] measured.

| Temperature, °C | 54 | 56 | 58 | 60 | 62 | 64 | 66 | 68 | 70 | 72 | 74 | 76 | 78 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $G$, Pa | 0.5 | 0.4 | 0.6 | 4 | 16 | 40 | 65 | 85 | 100 | 115 | 150 | 420 | 1300 | 2400 |

Draw it twice, once with an even scale for $G$ and once with a scale on which each step is ten times more. Where would you put the gel point, and by which rule? Which of the two steps can you not see in the first drawing? Name the protein of each step. What would change in the table, if the sample were heated ten times more slowly? At the end say in one sentence each what the eye, the instrument and the chains do at 60 °C.
:::

::: exercise exr:egg-all-chains {level=3 kind=estimation}
Pull all protein chains of one egg straight and tie them end to end. How long is the thread? The white of a large egg has 3.6 g of protein, and for the yolk take 2.7 g. One residue has 110 g/mol in the mean and is 0.364 nm long. Compare with the way from the earth to the sun, $1.5 \times 10^{11}$ m. Does boiling the egg change your answer?
:::

::: exercise exr:egg-what-nitrogen-cannot-see {level=3 kind=context}
The price of milk, of wheat and of feed often goes by the protein in it, and the protein is often found by counting nitrogen. Name three different things that this count cannot tell. For each of them, say in words what else one would have to look at. Then think about the buyer: why is a single number that stands for something else a weak point, and what makes it stronger? Answer in words only.
:::
