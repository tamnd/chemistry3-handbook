---
title: Solutions
---

## Check yourself

::: answer chk:lev-place
1. A is HF/STO-3G, B is HF/cc-pVQZ, C is MP2/cc-pVDZ, D is MP2/cc-pVQZ, E is CCSD(T)/STO-3G, F is CCSD(T)/cc-pVDZ. The corner at the top on the right stays empty.
2. The energy by MP2 in the set cc-pVTZ, at the structure that B3LYP found in def2-SVP. The larger set was used for the energy. A structure lies at the bottom of a valley, where a small error of the places costs little.
3. The end of one road, the best answer of one determinant. The way up is still missing.
:::

::: answer chk:lev-missing
1. Three of them. Each electron feels the pull of the nuclei, each feels the mean cloud of the others, and electrons with equal spins avoid each other. Two electrons with opposite spins do not avoid each other at every moment, and two clouds that do not touch do not lean together.
2. $0.063/4.3^2 = 0.0034$ kJ/mol. The program printed 0.00336.
3. For 20 functions $P = 210$ and $210 \times 211/2 = 22\,155$ integrals. For 40 functions $P = 820$ and 336 610 integrals. The factor is 15.2, already close to 16.
:::

::: answer chk:lev-safe
1. For ethanol and for water in their own shapes. In $\ce{H2}$ at 300 pm, four times the length of the bond, two determinants are nearly equally good. In ethene with one half turned by a right angle the second bond is broken, and the case is the same.
2. $0.05^2/1.0 = 0.0025\ E_\mathrm{h}$, which is 6.6 kJ/mol.
3. In MP2 each lift is computed by itself, from orbitals and levels that no longer change. In CCSD the size of each lift depends on the sizes of the others, so one has to go round until they fit.
:::

::: answer chk:lev-pull
1. B and D, the two without a valley. HF is such a method, and so is B3LYP without a correction.
2. B3LYP has 20 percent, PBE has none.
3. It needs only the places and the kinds of the atoms. No integral and no round depends on it.
:::

::: answer chk:lev-finish
1. You have 62 hours. Job A takes $10\ \text{min} \times 4^4$, which is 43 hours, and job D takes $2\ \text{h} \times 3^3$, which is 54 hours. Both end in time. Job B takes $1\ \text{h} \times 2^7 = 128$ hours, and job C takes $0.5\ \text{h} \times 3^5$, which is 122 hours.
2. The size doubles, and the time grows by 16, which is $2^4$. The power is 4.
3. For a small molecule the parts with a low power take most of the time: reading the input, the first guess, the grid. (There are more good answers.)
:::

::: answer chk:lev-defend
1. The second one. That everybody uses a level is no reason. The far pull is missing in it, the pair of molecules needs exactly that, and no known case was tested.
2. The mean is 0, the mean size is 6 kJ/mol, and the worst case is −9 kJ/mol.
3. The two sides have different sets. The smaller set lies higher by a large amount, and nothing on the other side cancels it.
:::

## First steps

::: solution exr:lev-read-five-names
*(a)* Hartree-Fock in the set cc-pVTZ. The name does not say where the structure came from.

*(b)* The energy by CCSD(T) in cc-pVTZ, at the structure by MP2 in cc-pVDZ.

*(c)* The functional PBE with the correction D4, in the set def2-SVP.

*(d)* The energy by B3LYP with D4 in def2-TZVP, at the structure of GFN2-xTB.

*(e)* The set, and the level of the structures.
:::

::: solution exr:lev-names-and-times
*(a)* Any order is a good guess, if you wrote it down before you computed. Many jobs with a high power are longer than they look.

*(b)* Job 1 takes $5\ \text{min} \times 3^3 = 135$ min, 2.3 hours. Job 2 takes $5\ \text{min} \times 3^4 = 405$ min, 6.8 hours. Job 3 takes $2\ \text{min} \times 4^5 = 2048$ min, 34 hours. Job 4 takes $1\ \text{min} \times 3^7 = 2187$ min, 36 hours.

*(c)* Job 4. An error of 1.5 in the size becomes $1.5^7 = 17$ in the time. For job 1 it is only $1.5^3 = 3.4$.
:::

::: solution exr:lev-thirty-functions
*(a)* $P = 30 \times 31/2 = 465$.

*(b)* $465 \times 466/2 = 108\,345$.

*(c)* $8 \times 108\,345 = 866\,760$ bytes, a little less than one megabyte.

*(d)* $30^4/8 = 101\,250$. This is 6.5 percent too small.
:::

::: solution exr:lev-who-sees-it
*(a)* No. The set does not matter, one determinant has no place for it.

*(b)* No. It adds up boxes, and each box knows only its neighbourhood.

*(c)* Yes, by the correction.

*(d)* Yes. Lifting one electron in each of the two clouds at the same time is just what it takes.

*(e)* Yes. Its last part looks at two places at once.

*(f)* No. See (a) and (b): a larger set never adds what the method leaves out.
:::

## A pencil and a little time

::: solution exr:lev-power-from-two
*(a)* From $t_1 = cK_1^p$ and $t_2 = cK_2^p$ follows $t_2/t_1 = (K_2/K_1)^p$. The logarithm of both sides gives $\ln(t_2/t_1) = p\,\ln(K_2/K_1)$, and you divide.

*(b)* $t_2/t_1 = 166.3/57.2 = 2.91$ and $K_2/K_1 = 202/106 = 1.906$. So $p = 1.067/0.645 = 1.65$.

*(c)* For example: the molecules are small, so parts with lower powers still count. And in a chain far parts do not overlap, so that some integrals are skipped or cheap.

*(d)* The ratio of the times can be wrong by a factor of 1.1/0.9 = 1.22. The error of $p$ is $\ln 1.22/\ln(K_2/K_1)$. For (b) this is $0.201/0.645 = 0.31$. So $p$ lies between about 1.3 and 2.0, still far from 4.
:::

::: solution exr:lev-guess-the-error
*(a)* Every guess counts that you wrote down before you read on. Compare it with (b).

*(b)* 98 percent, 12 percent and 9.4 percent. HF/STO-3G finds almost nothing of the energy.

*(c)* None of them. One percent is 8 kJ/mol. Even the best of our nine for this reaction, MP2/cc-pVTZ, is wrong by 12 kJ/mol.

*(d)* The error of a difference is not a fixed percentage of the difference. It depends on what changes. In burning all bonds change. Between two shapes no bond changes, but the far pull does. For the gap of butane B3LYP/cc-pVTZ is wrong by 1.2 kJ/mol (@fig:lev-other), nearly half of the gap.
:::

::: solution exr:lev-mean-and-worst
*(a)* P: the mean is 27/6 = +4.5, the mean size is 4.5, the worst case is +6. Q: the mean is −18/6 = −3.0, the mean size is 24/6 = 4.0, the worst case is −18.

*(b)* P is a narrow group to the right of zero. Q is a narrow group around zero and one point far to the left.

*(c)* P is always too high by about the same amount. Q is good for most and fails badly for one.

*(d)* P is the safer one, although its mean size is larger. You can subtract 4.5 from every result, and then the largest error is 1.5 kJ/mol. For Q no subtraction helps. First find out what is special about the sixth reaction.
:::

::: solution exr:lev-two-paragraphs
*(a)* B3LYP-D4/def2-TZVP//B3LYP-D4/def2-SVP.

*(b)* "For the product, which has more atoms, the smaller set was used." The two sides of the reaction then have different sets.

*(c)* You need the places of the atoms, the charge and the number of unpaired electrons, the program and its version, and the grid. The places and the grid are missing.
:::

::: solution exr:lev-pairs-of-butane
*(a)* $4 \times 6 + 10 = 34$ electrons, 17 pairs.

*(b)* 17 to 34 eV, which is about 1600 to 3300 kJ/mol.

*(c)* About one part in a thousand.

*(d)* Both shapes have the same 17 pairs in nearly the same bonds, so the missing energy is nearly the same and cancels. What does not cancel comes from the few pairs that come nearer to each other in the bent shape.
:::

::: solution exr:lev-exists-but-unknown
*(a)* In a town of 400 people at least two have the same birthday, because there are at most 366 days. Nobody has to know who they are.

*(b)* It tells that the search has a goal: three numbers for each place are enough, and nothing in nature forbids an exact rule. It also gives conditions that every good guess should obey.

*(c)* By a test against energies that are known from experiments or from much better methods, with molecules that were not used for its constants.
:::

## An evening

::: hint exr:lev-three-gates
Count the runs of each gate first, then multiply. For (c) each gate has its own factor.
:::

::: solution exr:lev-three-gates
*(a)* Gate 1: $200 \times 50 \times 2\ \text{s} = 20\,000$ s, 5.6 hours. Gate 2: $600 \times 20\ \text{min} = 200$ hours. Gate 3: $20 \times 5\ \text{h} = 100$ hours. Together about 306 hours.

*(b)* A quarter of it, 76 hours, a little more than three days.

*(c)* The factors are $1.5^3 = 3.4$, $1.5^4 = 5.1$ and $1.5^7 = 17.1$. The gates take 19, 1013 and 1709 hours. Now gate 3 is the dearest.

*(d)* About 1370 hours have to go. For example, let 4 molecules and not 10 pass gate 3, which saves 1025 hours, and 2 shapes and not 3 pass gate 2, which saves 338 hours. This makes 1363 hours, near enough. The risk: the right shape may have been the third one, and gate 2 no longer sees it.
:::

::: hint exr:lev-rounds-that-swing
The new rest is $(1 - m)$ times the old one plus $m$ times what a full round would give. In (d) draw the sizes of both factors against $m$ and look where the two lines cross.
:::

::: solution exr:lev-rounds-that-swing
*(a)* For 0.5 the rest changes its sign and halves in each round. For 1 it swings to and fro for ever. For 1.2 it grows, and the rounds run away.

*(b)* The mixture has the rest $(1 - m)\,r + m\,(-q\,r) = \bigl(1 - m(1 + q)\bigr)\,r$.

*(c)* The size of $1 - 2.2\,m$ must be less than 1, so $m$ lies between 0 and $2/2.2 = 0.91$. The best is $m = 1/2.2 = 0.45$: the rest is gone after one round.

*(d)* The factors are $1 - 1.2\,m$ and $1 - 2.2\,m$. For a small $m$ the first is the larger one, for a large $m$ the second has the larger size, with a minus sign. They are equal in size when $1 - 1.2\,m = 2.2\,m - 1$, so $m = 2/3.4 = 0.59$. Each round then multiplies both rests by 0.29 in size.
:::

::: hint exr:lev-error-that-grows
For (c) and (d) add up the errors of the right side and subtract those of the left side. Mind the sign: a molecule whose bonds come out too weak lies too high in energy.
:::

::: solution exr:lev-error-that-grows
*(a)* The error is $1 + 5n$ kJ/mol, too weak.

*(b)* 101 kJ/mol. For $n$ = 20 the energy is about $1759 + 19 \times 1220 = 24\,939$ kJ/mol, and 101 is 0.40 percent of it. For methane it is 6 of 1759, 0.34 percent. In percent the large molecule is only a little worse, and in kJ/mol it is 17 times worse.

*(c)* Each molecule lies too high by $1 + 5n$. Right side: $2 \times 11 = 22$. Left side: $16 + 6 = 22$. The error is zero.

*(d)* Right side: $4 \times 6 = 24$. Left side: 21. The error is +3 kJ/mol.

*(e)* The more alike the two sides are, the better the errors cancel. In (c) both sides have the same kinds and numbers of bonds and the same number of molecules with carbon. In (d) the number of these molecules changes.
:::

::: hint exr:lev-stretched-bond
Think of $\ce{H2}$ first. One pair, two places to be, and one electron with each nucleus at the end.
:::

::: solution exr:lev-stretched-bond
*(a)* Near the bottom both curves run side by side. From about one and a half times the length on, the curve of HF climbs above the true one and goes on climbing, when the true one is already flat.

*(b)* One determinant puts both electrons of the bond into one cloud that covers both halves. So half of the time it has both electrons on the same half, however far apart the halves are. In truth each half keeps one.

*(c)* The last point of HF lies at about +885 kJ/mol, and the true curve of this set is at zero. So HF is 885 kJ/mol too high. This is more than the whole depth of the valley, 536 kJ/mol in this set.

*(d)* No. It is much better than HF near the bottom, and it can fail badly far out, because the start is wrong. Tell the person that a start with two or more determinants is needed, the subject of Q3. Or that the energy of two separate halves is easy to compute, if only the depth of the valley is needed.
:::

::: hint exr:lev-six-constants
Think of a pupil who has seen the questions of the test before the test.
:::

::: solution exr:lev-six-constants
*(a)* The second one for energies of the same kind, and next to it the third one as a warning. The first one was made small by the fit itself.

*(b)* Between 5 and 6: the constants have not only learned the 100 numbers by heart. The 22: the method has nothing for molecules that touch, and the fit could not see it.

*(c)* How large is its error for energies that were not in the fit? With 60 constants for 100 numbers a small error in the fit says little.

*(d)* The energies fix only one combination of the two. The method has fewer than six constants that mean something, and the single values of these two should not be explained.
:::
