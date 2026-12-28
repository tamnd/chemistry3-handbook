---
title: Lines That Are Missing
---

## Planes between the planes {#sec:pdr-planes-between}

Look at salt along two directions. First take the planes (200). Each of them holds sodium ions and chloride ions side by side. All planes are alike, and at the angle of the line 200 all of them are in step. Everything adds.

Now take the direction of (111), from corner to corner. Here the planes take turns: one has only chloride ions, the next has only sodium ions. The distance $d_{111}$ goes from one chloride plane to the next chloride plane. The sodium plane lies half way. So its wave is late by half a wave, and it works *against* the chloride.

::: figure fig:pdr-two-waves-in-step {fig=m2-05-two-waves-in-step width=1}
Salt seen from the side. In (a) both kinds of ion lie in each plane, and the waves add. In (b) planes of $\ce{Cl-}$ and of $\ce{Na+}$ take turns, and the waves work against each other. A small wave is left, because $\ce{Cl-}$ has more electrons.
:::

It is the electrons that throw X-rays back. The ion $\ce{Cl-}$ has 18 of them and $\ce{Na+}$ has 10. In (200) they count together, and in (111) one is taken from the other. This is the whole idea of the section. All the rest is bookkeeping.

## Forward and back: arrows in the cell {#sec:pdr-two-arrows}

We need a rule that does the bookkeeping for any atom at any place. Take the planes $(hkl)$ and an atom at the place $(x, y, z)$, written as fractions of the edges. From one plane to the next the wave runs through one full turn. The number
$$ hx + ky + lz $$
says how many turns the atom is away from the plane through the corner. For a whole number the atom lies on a plane, and its wave is in step. For a half number it lies half way between two planes, and its wave is upside down.

The cosine of the turn does the work. It is $+1$ in step, $-1$ upside down and 0 at a quarter.

::: definition def:pdr-structure-factor (Structure factor) {lean="none: a definition; the sum adds the waves of the atoms"}
The **structure factor** of the planes $hkl$ is the sum of the waves of all atoms in one cell, each with its size and its delay. When the cell has a centre at its corner, so that for each atom at $(x,y,z)$ there is an equal one at $(-x,-y,-z)$, it is
$$ F_{hkl} = \sum_j f_j \cos 2\pi(hx_j + ky_j + lz_j). $$ {#eq:pdr-structure-factor}
The sum goes over all atoms $j$ of one cell. The number $f_j$ says how strongly the atom scatters, counted in electrons.
:::

Without such a centre there is a second sum with sines, and the two are joined like the sides of a right triangle. We leave that to the volume on crystals, A6. In a liquid there is a curve with a similar name, $S(Q)$, in @sec:rdf-way-back. It is another thing: it describes how atoms in a liquid keep their distance, and it has no numbers $hkl$.

The detector does not see $F$. It counts rays, and their number goes with the square, $F^2$. So a minus sign is lost, and with it a part of the information. This loss is the "phase problem", and A6 lives with it.

::: derivation der:pdr-salt (The two kinds of lines of salt) {lean="none: a sum of eight cosines that are plus or minus one"}
A cell of salt has four $\ce{Cl-}$ at $(0,0,0)$, $(\tfrac12,\tfrac12,0)$, $(\tfrac12,0,\tfrac12)$ and $(0,\tfrac12,\tfrac12)$, and four $\ce{Na+}$ at the same places moved by $(\tfrac12,0,0)$.

*The four places of one kind.* For $\ce{Cl-}$ the numbers $hx+ky+lz$ are $0$, $\tfrac{h+k}{2}$, $\tfrac{h+l}{2}$ and $\tfrac{k+l}{2}$. If $h$, $k$ and $l$ are all even or all odd, these are whole numbers. All four cosines are $+1$, and the sum is $4f_-$. If they are mixed, two of the cosines are $+1$ and two are $-1$, and the sum is 0.

*The other kind.* Moving an ion by half an edge adds $h/2$ turns. For even $h$ nothing changes. For odd $h$ all four waves turn upside down. So
$$ F_{hkl} = \begin{cases} 4(f_- + f_+) & h, k, l \text{ all even,}\\ 4(f_- - f_+) & h, k, l \text{ all odd,}\\ 0 & \text{mixed.} \end{cases} $$ {#eq:pdr-salt}
:::

::: figure fig:pdr-sum-in-the-cell {fig=m2-05-sum-in-the-cell width=1}
The sum as arrows, one for each ion of the cell, as long as its number of electrons. Forward and forward give 112. Forward and back give 32 in salt, and nothing at all in potassium chloride.
:::

::: example ex:pdr-electrons (How weak is an odd line?)
Count electrons for $f$: 10 for $\ce{Na+}$, 18 for $\ce{Cl-}$ and 18 for $\ce{K+}$. How strong is an odd line of salt, compared with an even one, for one stack of planes?
$$ \left(\frac{4(18 - 10)}{4(18 + 10)}\right)^2 = \left(\frac{8}{28}\right)^2 = \qty{0.082}{}. $$
That is 8 %. For $\ce{KCl}$ it is $(0/36)^2 = 0$. The odd lines vanish.
:::

There is the answer to the opening question. Powder B is potassium chloride. It has the same structure as salt, but its two ions have the same number of electrons, and to X-rays they look alike.

::: figure fig:pdr-slide-the-second-ion {fig=m2-05-slide-the-second-ion width=1 interactive=slide-the-second-ion}
How strong an odd line is when the partner of $\ce{Cl-}$ has more or fewer electrons. The three dots are real ions, and the curve is $\bigl(\tfrac{18-n}{18+n}\bigr)^2$. Move the number of electrons, and watch the odd lines go and come back.
:::

## Like a simple cube {#sec:pdr-like-a-simple-cube}

Now your prediction. Make all ions of salt equal. The odd lines vanish, and only the even ones stay. Of the five lines below 60° three stay: 200, 220 and 222.

Look at what is left. The sums of the squares are 4, 8, 12, 16. Divided by 4 they are 1, 2, 3, 4. That is the row of a *simple* cube with half the edge. And it is one: eight equal balls at these places stand on the corners of small cubes with the edge $a/2$. The pattern did not lie. It described the solid as X-rays see it.

So Bragg's two crystals had the same structure, and the simpler picture came from the ions and not from the arrangement. He told later that this pair led him to the structure of both [@bragg1922; @bragg1913].

::: example ex:pdr-kcl (Two lines of potassium chloride)
The edge of $\ce{KCl}$ is 629.31 pm at 25 °C [@swanson1953a]. For rays of 154.06 pm the line 200 should stand at 28.34° and the line 220 at 40.51°. The table has 28.35° and 40.53°, computed from its distances.

If you did not know the structure, you would call these two lines 100 and 110 of a simple cube with the edge 314.7 pm. Which one is right? The density decides. The small cube has room for one ion, so it would hold $\ce{K+}$ in one place and $\ce{Cl-}$ in the next. A box that is not the same each time is no cell.
:::

## Missing for a reason, missing by luck {#sec:pdr-missing-for-a-reason}

There are now two sorts of silence. The line 100 of salt is missing because the waves of *equal* ions cancel each other. It would be missing for any ions, with any number of electrons, as long as they sit on a face-centred lattice. The line 111 of potassium chloride is missing because two *different* ions happen to be of the same size for X-rays.

::: definition def:pdr-systematic-absence (Systematic absence) {lean="none: a definition; the sums are in the text around it"}
A **systematic absence** is a set of lines that must be missing for every solid with a certain lattice, whatever its atoms are. Mirrors that glide and axes that screw have such sets too.
:::

The rules of @sec:pdr-squares-that-add are of this kind, and each is one line of arithmetic now.

- *Body-centred.* Two equal atoms, at $(0,0,0)$ and $(\tfrac12,\tfrac12,\tfrac12)$. The second one is late by $\tfrac{h+k+l}{2}$ turns. For an odd sum it is upside down, and $F = f - f = 0$.
- *Face-centred.* Four equal atoms. For mixed numbers two stand against two, and $F = 0$.

A systematic absence says something about the arrangement, and it is exact. An absence by luck says something about the atoms, and it is only as good as the luck.

::: check chk:lines-that-are-missing
Iron is body-centred at room temperature. Which of the six lines in @fig:pdr-check-which-is-gone does it have? The planes (100) are there in every cube. Why do they give no line?
:::

::: figure fig:pdr-check-which-is-gone {fig=m2-05-check-which-is-gone width=1}
For @chk:lines-that-are-missing.
:::

## Against the measurement {#sec:pdr-against-measurement}

Do the strengths in the tables agree? The count of electrons says that an even line of salt is as strong as every other even line. The table says something else: 200 has 100, 220 has 55, 222 has 15 [@swanson1953]. Three things are still missing.

1. *Copies.* The cube has 6 planes of the kind (200), counting both sides, 12 of the kind (220) and 8 of the kind (111). In a powder they all fall on the same ring, so the line gets stronger with their number.
2. *The size of the ion.* Its electrons do not sit in one point. At large angles the waves from two sides of the same ion are out of step. So $f$ falls with the angle.
3. *The angle itself.* A ring at a small angle is small, and its rays are packed closely; there is also a factor from the direction in which X-rays swing. Together they multiply the strength by $(1+\cos^2 2\theta)/(\sin^2\theta\cos\theta)$.

::: figure fig:pdr-fall-with-angle {fig=m2-05-fall-with-angle width=1}
How many electrons an ion seems to have at each angle, for rays of 154.06 pm. At 0° it is the full number. The curves come from a published formula [@waasmaier1995].
:::

Look at the two upper curves. $\ce{K+}$ and $\ce{Cl-}$ both begin at 18. But potassium has 19 protons and chlorine has 17, so $\ce{K+}$ holds its electrons tighter and closer. At 24.5°, where the line 111 of $\ce{KCl}$ should stand, the two curves are no longer equal. The luck is not perfect.

::: figure fig:pdr-salt-against-potash {fig=m2-05-salt-against-potash width=1}
Computed lines of both salts. The black dots are the measured strengths, where the strongest line is 100 [@swanson1953; @swanson1953a]. The scale on the left is the strength, and the heights go as its square root.
:::

| Line | $\ce{NaCl}$, count of electrons | $\ce{NaCl}$, full computation | $\ce{NaCl}$, measured | $\ce{KCl}$, full computation | $\ce{KCl}$, measured |
| --- | --: | --: | --: | --: | --: |
| 111 | 15 | 8.5 | 13 | 0.5 | none |
| 200 | 100 | 100 | 100 | 100 | 100 |
| 220 | 90 | 65 | 55 | 67 | 59 |
| 311 | 10 | 1.9 | 2 | 0.4 | none |
| 222 | 37 | 21 | 15 | 22 | 23 |

The second column has the copies and the factor of the angle in it, but it takes 10 and 18 electrons at every angle. It gives far too much for 220, 311 and 222. The full computation comes closer for these three. It is still too high for most lines, because we left out that the ions swing about their places. Two people who measured the same solid also differ, sometimes by a lot. So use a strength as "strong", "weak" or "none", and not to two digits.

And look at the fifth column. The odd lines of $\ce{KCl}$ are *not* zero. They are half a percent of the strongest line. The people of 1953 did not list them, and that is no contradiction: they give strengths in whole percent. A line that is too weak to see is not the same as a line that cannot be there.
