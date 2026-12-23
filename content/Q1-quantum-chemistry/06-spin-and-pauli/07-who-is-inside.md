---
title: Who is inside?
---

**A lab on paper.** You need nine measured numbers and a calculator. They come from the database of the National Institute of Standards and Technology, and a program copied them. No person has compared them with the page yet.

## The question

You cannot look into an atom and count the electrons near the nucleus. But you can pull them out one after the other and write down each price. Can you tell from the prices how many electrons were inside?

::: lab lab:spi-who-is-inside (Nine prices) {kind=data data=ionization-energies}

All the work here is with numbers.

The energies in eV that take the electrons away one after the other [@kramida2024]:

| Element | First | Second | Third | Fourth |
| --- | ---: | ---: | ---: | ---: |
| He | 24.587 | 54.418 | | |
| Li | 5.392 | 75.640 | 122.454 | |
| Be | 9.323 | 18.211 | 153.896 | 217.719 |

**Your work.**

1. **The sums.** Add up the prices of each element. With a minus sign the sum is the energy of the whole atom.
2. **All inside.** Compute the energy of each atom with *all* its electrons in 1s, from @eq:spi-all-in-1s. Compare with your sums, in percent.
3. **Two inside.** Now assume that only two electrons are in 1s. Compute the energy of these two alone, for Li⁺ and Be²⁺, with $N = 2$. Compare it with the sum of the *last two* prices of each element.
4. **The jump.** For each element divide each price by the one before. Where is the largest jump?
5. **The outer electron.** Two inner electrons should hide two charges of the lithium nucleus. So the third electron should feel the charge 1, and in the level $n = 2$ it should cost $13.606/4$ eV. Compare this with the measured price. What does the difference say?

Draw your bars from steps 1 and 2 into @fig:spi-data-lab-bars.

:::

::: figure fig:spi-data-lab-bars {fig=q1-06-data-lab-bars width=0.95}
The sums of the measured prices. Beside each bar is a place for your own bar, with all electrons in 1s.
:::

## Compare

Do your own work first. These are our numbers.

- **The sums.** 79.005, 203.486 and 399.149 eV.
- **All inside.** 77.5, 230.2 and 510.4 eV. Helium is 2 % too low, lithium 13 % too high and beryllium 28 % too high.
- **Two inside.** Li⁺: 196.5 eV against 198.1 measured. Be²⁺: 370.0 against 371.6. Both agree to better than 1 %, and both are a little too *low*, as helium was.
- **The jump.** Lithium: a factor of 14 between the first and the second price. Beryllium: 2.0, then 8.5, then 1.4. Each time the large jump comes when two electrons are left.
- **The outer electron.** 3.40 eV against 5.39 measured. It costs more, so it feels more than one charge. Its cloud reaches between the two inner electrons, where they hide less of the nucleus.

**What the data say.** The formula with one orbital fits wherever two electrons are left, in three different elements, and fails as soon as there are more. The number two came out of the prices. We did not put it in.

**What they do not say.** These nine numbers do not know about the spin. They say "two", and they do not say "of opposite spin". That comes from the magnet of @sec:two-spots-on-a-plate, and from silver, where one electron without a partner makes two spots. Only together do the two results give the law of @sec:spi-which-sign.

**A question at the end.** A formula that is off by 2 % for helium was good enough to decide between two pictures. For lithium the pictures differed by 13 %. How good would the formula have to be if they differed by 1 %?
