---
title: In ink first
---

**Not yet tested by a person.** We made this lab on paper, and a program counted it. Nobody has done it with a class or at a kitchen table. If you do it, tell us what went wrong.

A prediction is worth something only if it could have been wrong. If you see the answer first, you will find a way to be right. So this lab has one rule that matters more than all others: *you write your count in ink before you look at the lists.*

:::: lab lab:see-measured-spectra (Two gases, two lights) {kind=data data=F7/two-lights}

*The question.* How many bands will carbon dioxide and sulfur hexafluoride show, in which light, and is any place in both?

*What you need.* A sheet of paper, a pen that you cannot erase, and the table of rows in @sec:see-table. If you built models in Chapter 2 or 8, put them on the table. The lab takes about half an hour.

*Cover* @fig:see-lists with a sheet now. It stands below the lab.

1. Draw both molecules. In sulfur hexafluoride the sulfur atom sits in the middle, and the six fluorine atoms sit above, below, left, right, in front and behind. Write the number of vibrations beside each drawing.
2. Make a table with four columns: *row*, *how many vibrations*, *infrared, yes or no*, *Raman, yes or no*.
3. **Carbon dioxide.** Its rows in $\mathrm{D_{2h}}$ are $\mathrm{A_g}$ for the stretch together, $\mathrm{B_{1u}}$ for the stretch against each other, and $\mathrm{B_{2u}} + \mathrm{B_{3u}}$ for the bend. Fill in three lines. Remember that the bend counts as one place.
4. **Sulfur hexafluoride.** In Chapter 8 you found $\mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}}$. Fill in one line for each place, so six lines. The rows of $\mathrm{O_h}$ are in the last line of @sec:see-table.
5. Write four numbers for each molecule, in ink: bands in the infrared, bands in Raman light, places in both, places in neither.
6. Write one more sentence: *what would have to be on the list to show that I am wrong?*
7. Only now take the sheet away from @fig:see-lists. Tick each number that is right, and put a ring around each one that is wrong. Do not change any.

::::

::: figure fig:see-lists {fig=f7-09-lab-measured-lists width=1}
The lists of both labs as you get them, in cm⁻¹. The upper part belongs to this lab, and the lower part to the next one.
:::

**What you should find.** For carbon dioxide the count gives two bands in the infrared, one in Raman light, none in both and none in neither. For sulfur hexafluoride it gives two, three, none and one.

::: example ex:see-sf6 (Sulfur hexafluoride on trial)
*The vibrations.* Fifteen, at six places.

*Infrared.* The rows of $x$, $y$ and $z$ in $\mathrm{O_h}$ are $\mathrm{T_{1u}}$, and this row is there twice. So two bands.

*Raman.* The rows of the squares and products are $\mathrm{A_{1g}}$, $\mathrm{E_g}$ and $\mathrm{T_{2g}}$, each once. So three bands.

*Neither.* The row $\mathrm{T_{2u}}$ is in no column. Three vibrations are silent.

*Compare.* The table has 947.5 and 615.5 in the infrared, and 773.5, 641.7 and 525 cm⁻¹ in Raman light [@shimanouchi1972]. Two and three, and none in both. The answer to the question at the start of the chapter is two.

*What was risked?* One band at the same place in both lists would have shown that the molecule has no centre, or that we made a mistake.
:::

::: figure fig:see-sf6 {fig=f7-09-sf6-bands-predicted width=1}
Sulfur hexafluoride: the six places, what the count says on each of them, and what was measured.
:::

What about the sixth place? Nobody can see it in one step, in either light. And still a number for it stands in the books: 347 cm⁻¹. How do they know? Take *two* steps of the silent vibration. A u times a u is a g, so the double step may show in Raman light. People measured such a band and took half of its wavenumber. The number is less sure than the others, because two steps are seldom exactly twice as high as one.

::: figure fig:see-silent {fig=f7-09-silent-one-of-sf6 width=1 interactive=silent-one-of-sf6}
A silent vibration of sulfur hexafluoride. Two fluorine atoms that stand opposite each other move up, and the two beside them move down. The others stay at rest. All shifts cancel, so there is no dipole arrow that light could use.
:::

**The surprise.** Carbon dioxide has *two* lines in Raman light, and you had written one. Did the count fail? You know the answer from @ex:see-fermi-pair: the second line is a double step of the bend that has borrowed from the stretch. But be honest with your sheet. The ring stays. A count of single steps was compared with a list that also holds a double step, and nothing in the list tells you so. This is how it is with real spectra.

**How exact is it?** The count has no error. The measured places are good to about 1 to 6 cm⁻¹ for most of the gases in the table. This matters only when you ask whether two places are "the same". For sulfur hexafluoride the nearest two in different lists are 615.5 and 641.7, and they are 26 cm⁻¹ apart.

**What you did not predict.** Your sheet has no wavenumber on it. The count did not know that the breath of sulfur hexafluoride lies at 774 and not at 400. It also says nothing on which band is strong. If somebody tells you that symmetry "gives the spectrum", show them your sheet.

**It did not work?** If you have three places in the infrared for sulfur hexafluoride, you counted all rows with a u. A row must be *in the column*, and $\mathrm{T_{2u}}$ is not. If you have six infrared vibrations in place of two bands, you counted vibrations and not places. Both numbers are right, but an instrument draws places.

**Change one thing.** Do the same with methane, $\mathrm{A_1} + \mathrm{E} + 2\mathrm{T_2}$ in $\mathrm{T_d}$. Write your four numbers. The table has 3018.9, 1306.2 and a weak 1533 in the infrared, and 3019.5, 2917.0 and 1533.6 in Raman light. One band is too many and one is missing. Find both, and find for each of them a reason in the section on leaks.
