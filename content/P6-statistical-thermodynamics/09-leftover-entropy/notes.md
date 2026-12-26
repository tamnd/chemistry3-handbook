---
title: Notes
---

## History

::: note {for=history}
Carbon monoxide came first. J. O. Clayton and William Giauque published its heats in 1932. In 1933 Giauque and Muriel Ashley wrote about ice, and later papers name this work for the discovery that ice keeps entropy [@li2024ice]. The title begins with "Molecular Rotation in Ice at 10 K", so they first thought of molecules that go on turning in the cold. In 1935 Linus Pauling published his count for ice, and he named "other crystals with some randomness" in the title [@pauling1935]. So the gap was known, and the count explained it without any motion. The careful measurement came a year later, from Giauque and John Stout [@giauque1936]. It was the test of the count, and the count passed. (These papers are not free to read. We know their titles and dates, and their results from later papers [@kozliak2008; @feistel2006; @li2024ice].)
:::

::: note {for=history}
For more than thirty years nobody knew the exact number, not even for flat ice. In 1967 Elliott Lieb found it for the flat sheet without end [@lieb1967]. For real ice, with its rings of six, no exact number is known [@li2024ice]. There are only estimates, and they are good.
:::

::: note {for=history}
The bump at 72 K has its own story. In 1972 S. Kawada published on ice with potassium hydroxide, and the title already speaks of a change from one solid to another. In 1984 Tajima, Matsuo and Suga published the heats of heavy ice with the same help. The dates and titles are from the list of papers in [@kozliak2008].
:::

## Our numbers

The heat capacities of ice come from a formula that was fitted to the measurements of a century [@feistel2006; @iapws2009]. For steam we took 44.01 kJ/mol from the heaters of [@wagman1968]. At 25 °C the gap is 3.27 with these numbers, 3.39 with the better model of the molecule in the tables, and 3.05 with the heat from the pressure gauge. So the first digit is safe, and the second one is not.

The counts of the sheets are from our own program, `data/P6/ice-counts`. For the smallest sheet it went through all 256 settings one by one. For nine molecules a second program did the same with all 262,144. The larger ones it counted row by row. The two ways agree where both can be done.

The arrows, throws and fillings in the figures are from random numbers with a fixed start. No person has done the labs, and the time of a quarter of an hour for the hunt is a guess.

## One open question

In the lab the gap falls from 3.21 to 2.69 when the water is warmer. We blamed the steam, which is not an ideal gas. This is a claim, and you can test it. Take the measured volume of the steam and use it in the place of $RT/p$ in the formula behind @eq:ice-cc. Does the gap come to rest? We did not do it.

## Where it goes

Chapter 10 has the pull between the molecules of a gas, which the lab needed at the end. Chapter 13 takes the marks on a grid again. There the neighbours have a price, and the grid must choose between order and many ways. E9 has the old and cold ice of comets and moons, which had more time than any laboratory.

## Other books

The paper of Evguenii Kozliak and Frank Lambert is free and short [@kozliak2008]. It has the table of the crystals that remember, and it argues about the reasons. The paper of Rainer Feistel and Wolfgang Wagner is free, too [@feistel2006]. Its section 3 has the entropy that ice keeps.

## Talk about it

1. A new pack of cards is in a known order. Another one was shuffled and then glued together. Which one has more entropy, and who must know what for your answer? Is the glued pack like ice?
2. Pauling said "if the atoms did not know of each other", and the atoms do. When is a wrong assumption good enough? How do you find out without the exact answer?
3. Suppose that the gap had come out as 5.8 and not 3.3. Which story about ice would you tell then? Could each number be explained afterwards?

And one thing to do. Look at the bubbles and cracks in an ice cube, and then at a flake of frost on a window or in the freezer. Which of these things you see count for the leftover entropy, and which do not? Would two flakes with the same form also have their hydrogen atoms in the same way?
