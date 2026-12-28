---
title: Data lab, long letters
---

Nine crystals with long stacks lie in the drawer. Two substances, 12 to 60 layers. You read the stacks, and you test whether a layer is always equally high.

::: lab lab:ccp-long-letters (Long letters) {kind=data data=M2/polytypes}
**Question.** Does the height of a layer depend on the letters around it? And which of the two substances is nearer to the cubic stack?

**The data.** All nine are entries of the Crystallography Open Database: four of zinc sulfide [@cod2310812; @cod2310815; @cod2310813; @cod2310814] and five of cadmium iodide [@cod8103827; @cod2106203; @cod2106204; @cod2106205; @cod2106999]. The edge $a$ is 382 pm in the first four and 424 pm in the others. A layer means one layer of sulfur or of iodine.

| Name | Substance | Layers in the cell | $c$, pm |
| ---- | -------------- | ---: | ------: |
| Z16 | zinc sulfide | 16 | 5008 |
| Z20 | zinc sulfide | 20 | 6260 |
| Z48 | zinc sulfide | 48 | 15,024 |
| Z60 | zinc sulfide | 60 | 18,780 |
| C12 | cadmium iodide | 12 | 4101 |
| C14 | cadmium iodide | 14 | 4784.5 |
| C16 | cadmium iodide | 16 | 5468 |
| C20 | cadmium iodide | 20 | 6835 |
| C30 | cadmium iodide | 30 | 10,252 |

The places of the 12 layers of iodine in C12, from the bottom to the top, as $(x, y)$ in parts of the edges:

| Layers | Places |
| ------ | ------------------------------------------------------ |
| 1 to 4 | (0, 0), (⅔, ⅓), (⅓, ⅔), (⅔, ⅓) |
| 5 to 8 | (0, 0), (⅔, ⅓), (⅓, ⅔), (⅔, ⅓) |
| 9 to 12 | (⅓, ⅔), (⅔, ⅓), (0, 0), (⅔, ⅓) |

The letters of five others:

| Name | Letters |
| ---- | ------------------------------------------------ |
| Z16 | C A B C A B C A B A C B A C B A |
| Z20 | A B C A B C B A C A B C B A C B C A C B |
| C14 | A C A C B C A C A C B C A C |
| C16 | A C B C A C B C A C A C A C A C |
| C20 | A C B C A C A C A C A C A C A C A C A C |

**Safety.** This is work with a table and a pencil. Compounds of cadmium are poisonous, and nobody needs the solid for it.

**Do this.**

1. Take the letter A for (0, 0), B for (⅓, ⅔) and C for (⅔, ⅓). Write the 12 letters of C12.
2. Write the marks h and c under the letters of all six stacks. The first layer lies on the last one of the cell below.
3. Compute the share of h for each.
4. Draw $c$ against the number of layers for all nine crystals. What do you see?
5. Compute the height of one layer for each substance, and compare it with the height for hard balls, $\sqrt{2/3}\,a$.
6. In Z48 the marks are h at the layers 1, 10, 17, 26, 33 and 42, and c at all others. After how many layers do the *marks* repeat? Why is the cell longer than that?

**What you write down.** A table with nine rows and the columns name, height of a layer, share of h (six of them), and one sentence for each of the two questions.
:::

## What we found {#sec:ccp-lab-letters}

Cover this part until your table stands. A program of ours read the nine files, sorted the layers by their height and wrote the letters. It gave these marks.

| Name | Marks | Share of h |
| ---- | ------------------------------------------------ | -----: |
| Z16 | h c c c c c c c h c c c c c c c | 0.13 |
| Z20 | h c c c c h c c h c c h c c c h c c h c | 0.30 |
| C12 | h c h c h c h h h c h h | 0.67 |
| C14 | h h h c h c h h h c h c h h | 0.71 |
| C16 | h c h c h c h c h h h h h h h h | 0.75 |
| C20 | h c h c h h h h h h h h h h h h h h h h | 0.90 |

*Step 1.* C12 is A C B C A C B C B C A C.

*Step 4.* The points of zinc sulfide lie on one straight line through the origin, and those of cadmium iodide on another. So each layer adds the same height, whatever its neighbours are.

*Step 5.* One layer of zinc sulfide has 313.0 pm, and balls would ask for 311.9. One of cadmium iodide has 341.75 pm, and balls would ask for 346.2. So the first stack is a trace too tall, and the second is flat by 1.3 percent.

Now be careful with step 4. Is it too good? In all nine records the points lie on the lines to the last digit. A real measurement scatters a little. We think that the people who wrote the records measured the height of a layer once and multiplied. The records do not say so. If it is true, then the line in your drawing shows what they *assumed*, and not what they found. To test it you would need nine separate measurements of $c$.

*Step 6.* The marks repeat after 16 layers. The letters do not: after 16 layers the row starts again on another letter. Only after three rounds, 48 layers, is the first layer again over itself. Z60 does the same with $3\times20$. A cell that is three times as long tells you about a push to the side, and not about a richer pattern.

*The two substances.* Zinc sulfide is mostly c, with a few h. Cadmium iodide is mostly h, with a few c. That is a hint about their energies, but a weak one: a database shows the crystals that somebody found worth a paper.
