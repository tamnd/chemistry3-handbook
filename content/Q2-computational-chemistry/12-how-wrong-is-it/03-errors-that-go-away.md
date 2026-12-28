---
title: Errors that go away
---

A chemist rarely needs one energy. He needs a difference, and in a difference an error can disappear. In this section you learn when it does, and how to choose a question for which it does.

## Two wrong numbers, one right answer {#sec:err-two-wrong}

Two friends are measured with the same tape, and the tape has lost its first two centimetres. Both heights are wrong by 2 cm. Who is taller, and by how much? That answer is right. The tape has made the same error twice, and the difference does not see it.

Our program does the same with methanol and ethanol. Both computed values are too high by 6.7 kJ/mol. Measured, ethanol lies 0.4 kJ/mol above methanol. Computed, it lies 0.4 kJ/mol above as well. Now take ethanol and ethyl acetate. One is wrong by +6.7 and the other by −3.4. Measured, ethyl acetate lies 8.6 kJ/mol above ethanol, and computed it lies 1.5 *below*. The two errors have gone in opposite directions, and the difference is wrong by 10.1 kJ/mol. It even has the wrong sign.

So it is not enough to know how large the errors are. You must know if they go together.

::: figure fig:err-hold-hands {fig=q2-12-errors-hold-hands width=1}
Pairs of neighbours, two molecules of the same kind that differ by one carbon atom. The error of the larger one is nearly the error of the smaller one. The correlation is 0.95.
:::

@fig:err-hold-hands has 44 pairs of neighbours. If one member of a pair is wrong by +6, so is the other. Why should that be? Because the same bad part of the model works in both of them. The program puts a certain charge on the O and the H of an alcohol, and the charge is a little wrong. It is wrong in the same way in methanol, in ethanol and in decanol.

::: law law:err-difference (The error of a difference) {lean="none: the identity eq:prp-cross of Volume F3 with a minus sign, averaged over a list"}
Let the errors of two computed numbers have the standard deviations $s_1$ and $s_2$ and the correlation $r$. Then the error of their difference has the standard deviation
$$ s = \sqrt{s_1^2 + s_2^2 - 2\,r\,s_1 s_2} . $$ {#eq:err-difference}
The mean errors are subtracted, too. For $r = 0$ the squares add, as in @law:prp-squares. For $r = 1$ and $s_1 = s_2$ nothing is left.
:::

You know the derivation from F3, where two results came from the same pipette (@der:prp-shared). There the shared error did harm, because the results were added. Here we subtract, and the same term is a gift. When an error leaves a difference because it stands on both sides, we call this **error cancellation**.

::: example ex:err-cancel (How much is a friend worth?)
*A method has errors with the standard deviation 20 kJ/mol for each of two molecules. How large is the error of the difference?*

*Without any connection,* $r = 0$: $\sqrt{20^2 + 20^2} = 28$ kJ/mol. The difference is worse than each of its parts.

*With $r = 0.95$:* $\sqrt{400 + 400 - 2 \times 0.95 \times 400} = \sqrt{40} = 6.3$ kJ/mol.

*With $r = 0.99$:* $\sqrt{8} = 2.8$ kJ/mol.

*Compare with our list.* Two molecules of the same kind have a difference that is wrong by 1.7 kJ/mol, as the root mean square over all 481 such pairs. For two of different kinds it is 5.3 kJ/mol. The program is the same. The question is another one.
:::

::: figure fig:err-cancel-or-add {fig=q2-12-cancel-or-add width=1 interactive=cancel-or-add}
The error of a difference against the correlation of the two errors, for two errors of 20 kJ/mol each. Most of the gain comes at the end, between 0.9 and 1. On a screen you move the correlation and see 200 pairs.
:::

## Count the bonds {#sec:err-count-the-bonds}

How do you find two molecules whose errors go together, before you know the errors? Look at the bonds. A method that is wrong by 5 kJ/mol for one $\ce{C-H}$ bond is wrong by about the same for another one. So write a reaction that has the same bonds on both sides.

::: definition def:err-isodesmic (Isodesmic reaction) {lean="none: a definition, with nothing to prove"}
An **isodesmic reaction** has the same number of bonds of each type on its two sides. Only their neighbours change.
:::

The word is from Greek and means "equal bonds". Such reactions often exist on paper only [@wikipediaisodesmic2026]. That does not matter. A heat depends on the start and the end and not on the way (@law:hea-hess), so a reaction that no flask has ever seen is as good as any other.

::: figure fig:err-same-bonds {fig=q2-12-same-bonds-both-sides width=1}
A reaction on paper. An OH group moves from methanol to ethane. Each side has one $\ce{C-C}$ bond, one $\ce{C-O}$, one $\ce{O-H}$ and nine $\ce{C-H}$.
:::

Count them in @fig:err-same-bonds. Methanol has three $\ce{C-H}$, one $\ce{C-O}$ and one $\ce{O-H}$. Methanol is toxic and its vapour burns [@pubchemmethanol2026], but here it stays on paper. Ethane has six $\ce{C-H}$ and one $\ce{C-C}$. On the other side ethanol has five $\ce{C-H}$, one $\ce{C-C}$, one $\ce{C-O}$ and one $\ce{O-H}$, and methane has four $\ce{C-H}$. Nine, one, one and one on each side. The recipe is short.

::: algorithm alg:err-build (Build a reaction with equal bonds)
1. Write the molecule that you want on the right side.
2. Cut it in your mind into small pieces with two heavy atoms each. Close the open ends with H.
3. Write these small molecules on the left side.
4. The middle atoms now stand twice on the left. Write each of them once on the right, closed with H, for example as $\ce{CH4}$.
5. Count the bonds of each type on both sides. If they do not agree, go back to rule 2.
6. Look up measured heats for all molecules but the first one.
:::

Rule 6 is the price. The small molecules must have good measured values, because their errors go straight into your answer.

## Three ways to one heat {#sec:err-three-ways}

We want one number for ethanol: its energy, with the nuclei at rest. There are three ways to compute it.

- *From the atoms:* $\ce{C2H5OH -> 2 C + 6 H + O}$. All eight bonds break, and nothing cancels.
- *From two gases:* $\ce{2 CO + 4 H2 -> C2H5OH + H2O}$. Carbon monoxide is a toxic gas [@nhscarbonmonoxide2025], and here it is a formula. Electron pairs stay pairs, but strong bonds become other ones.
- *With equal bonds:* $\ce{CH3OH + C2H6 -> C2H5OH + CH4}$.

The reference has 3394.2, −363.1 and −21.3 kJ/mol for the three, from the set W4-11 [@karton2011]. If a method were perfect, each way would give the right energy of ethanol. Before you read on, put the three in order. In which one will a poor method do the least harm?

Count what is new on the right side. In the first way all eight bonds of ethanol are gone, and an error in the energy of a bond is made eight times with the same sign. In the second way there are as many electron pairs as before, but the bond of carbon monoxide and those of hydrogen have become $\ce{C-H}$, $\ce{C-C}$, $\ce{C-O}$ and $\ce{O-H}$ bonds. A method that is wrong for one kind in another way than for the next one shows it here. In the third way each bond finds its partner on the other side. Only the neighbours are different.

Here are the errors of nine real levels.

| Method and set | From the atoms | From two gases | With equal bonds |
| --- | ---: | ---: | ---: |
| HF/STO-3G | −421.5 | −103.3 | +10.3 |
| HF/cc-pVTZ | −900.3 | +85.2 | +3.2 |
| PBE/cc-pVTZ | +41.4 | −35.8 | +0.6 |
| B3LYP/6-31G* | −36.3 | +43.0 | +1.9 |
| B3LYP/cc-pVTZ | −23.0 | +18.3 | +1.2 |
| ωB97X-D/cc-pVTZ | −17.7 | −23.9 | +1.3 |
| MP2/cc-pVTZ | −50.5 | +13.8 | −1.3 |
| CCSD(T)/cc-pVDZ | −251.1 | +100.0 | +2.3 |
| CCSD(T)/cc-pVTZ | −84.0 | +30.0 | +0.2 |

The errors are in kJ/mol, computed minus reference. We made them from single energies in the database CCCBDB [@cccbdbenergy2022]. Each molecule stands at the structure that the level found itself. There is one exception, ethanol by CCSD(T), which stands at the structure of B3LYP/6-31G*. For methanol the same change costs less than 1 kJ/mol.

Take care with the signs. In the first way ethanol stands on the left side of the arrow, and in the other two it stands on the right. So a *minus* in the first column and a *plus* in the others mean the same thing: the energy of ethanol came out too high. In the row of ωB97X-D the first two errors are both negative. The first puts ethanol too high, the second too low.

::: figure fig:err-three-ways {fig=q2-12-three-ways-to-one-heat width=1}
The error of one energy of ethanol by three ways, for six methods in cc-pVTZ. All bars have the same scale. The energies are from CCCBDB [@cccbdbenergy2022], and the reference is W4-11 [@karton2011].
:::

Go along the row of HF/cc-pVTZ. From the atoms it is wrong by 900 kJ/mol, more than a quarter of the whole energy. From two gases it is wrong by 85, and with equal bonds by 3. The method is the same, and so is the ethanol. Only the question has changed.

Was your order right? The way with equal bonds is the best one in all nine rows. The other two are less far apart than you may have thought. In seven rows the way from the gases beats the way from the atoms, and in two rows it does not.

Now look at the last row. In many tests CCSD(T) is the judge, and here it misses the energy from the atoms by 84 kJ/mol. B3LYP misses it by 23. Is the judge no good? Compare the two rows of CCSD(T). A larger set has taken away two thirds of the error, so at least that part belonged to the set and not to the method. In a molecule more electrons are close to each other than in the single atoms, and a small set gives them too little room to stay apart. So a method without its set has no error that you could name, and a level without a question has none either.

There is a trap in the third way. The reaction with equal bonds asks little of the method. Its whole energy is 21 kJ/mol, and a method that says "zero" is wrong by only 21. The error of HF/STO-3G, 10 kJ/mol, looks small in the table, and it is half of the whole. All the chemistry has gone into the measured heats of the other three molecules. That is fine, as long as you say it.

## Errors that grow {#sec:err-that-grow}

Take the way from the atoms again and make the molecule longer. Each new $\ce{CH2}$ group brings two $\ce{C-H}$ bonds and one $\ce{C-C}$ bond, and the method makes its small error once more.

::: figure fig:err-per-molecule {fig=q2-12-error-per-molecule-or-atom width=1}
The error of the energy that takes a molecule apart into atoms, for 18 molecules and two methods in cc-pVTZ. A dashed line joins two molecules whose formulas differ by one $\ce{CH2}$. The energies are from CCCBDB [@cccbdbenergy2022], and the reference is W4-11 [@karton2011].
:::

The dashed lines in @fig:err-per-molecule are nearly parallel. Six times a molecule becomes larger by $\ce{CH2}$, and each time the error of CCSD(T)/cc-pVTZ grows by 23 to 29 kJ/mol, by 27 in the mean. For HF it is about 290 each time. An error that comes so evenly can be foretold. For ethanol it is −84, so for propan-1-ol expect about −111 kJ/mol.

The points of B3LYP do not fall like this. One more $\ce{CH2}$ changes its error by something between −10 and +7 kJ/mol. The errors are smaller, and you cannot foretell the next one from the last.

So a mean absolute error for energies of this kind depends on the size of the molecules in the list. In the study of @sec:err-tell-a-friend the errors grow with the number of atoms, and the authors therefore also give them for each atom [@pernot2018]. If your molecule is three times as large as those of the list, do not expect the error of the list.

::: example ex:err-fifteen (One method and many marks)
*How large is the mean absolute error of HF/cc-pVTZ?*

*For the 18 molecules of @fig:err-per-molecule, from the atoms,* it is 546 kJ/mol.

*For the fifteen reactions of Chapter 2* (@sec:lev-fifteen-reactions) it is 28 kJ/mol. They are made of the same 18 molecules.

*Sort the fifteen.* In two of them oxygen gas takes part, and there the mean is 115 kJ/mol. In three others there is carbon monoxide, and there it is 30. For the other ten it is 9.7.

*For one reaction with equal bonds* it was 3.2 kJ/mol.

*Compare with a better method.* CCSD(T)/cc-pVTZ has 53, 9.0, 32, 10, 4.1 and 0.2 kJ/mol at the same six places. Each number is smaller, and they go up and down in the same way.

*So* the question has no single answer. From the best place to the worst the mark of HF changes by a factor of 170. Between the two methods it changes by a factor of 2 to 16. When a paper gives you one number for a method, ask first which questions were in the list.
:::

## Right by luck {#sec:err-luck}

There is a second way in which errors cancel, and it is not a friend. Two errors with different causes can have opposite signs. Put our 15 alcohols and our 21 esters into one list. The alcohols are wrong by +6.0 in the mean, the esters by −2.8. The mean error of the mixed list is +0.9 kJ/mol. That looks like a good method. But both kinds are wrong, each in its own direction.

::: figure fig:err-luck {fig=q2-12-luck-has-two-errors width=1}
Two kinds of molecules in one list. The alcohols are wrong to one side and the esters to the other side. The mean error of both together, +0.9 kJ/mol, stands at a place where no molecule of the list is.
:::

The small mean says nothing about your molecule. If it is an alcohol, expect about +6, and if it is an ester, expect about −3. It also depends on the mixture. Four times as many esters of the same sort would move the mean to −1.5 kJ/mol, although no calculation has changed. The mean *absolute* error is not deceived, because signs cannot cancel in it. For this list it is 4.2 kJ/mol. So when a mean error is much smaller than the mean absolute error, look for two heaps.

How do you tell a friend from luck? Ask for the reason. In the reaction with equal bonds you can say *which* error goes away and why. In a lucky case you can only say that it did. Luck ends when you change one thing, for example the size of the molecule or the set of functions.

The table of @sec:err-three-ways has such a case. From the atoms, HF misses by 421.5 kJ/mol in the smallest set and by 900.3 in a good one. How can the better set be worse? Hartree-Fock binds a molecule far too weakly. The small set STO-3G pushes the other way and makes the bond energy 479 kJ/mol larger than the good set does. The two errors have opposite signs, so the poor level hides one behind the other. The good set takes away its own error, and the whole error of the method comes to light.

::: check chk:err-cancels
1. Two molecules have the errors +12 and +9 kJ/mol. What is the error of the difference, and what would it be for +12 and −9?
2. Which of the three reactions in @fig:err-build-check has equal bonds on both sides? Repair one of the others.
3. In a list, $s_1 = s_2 = 4$ kJ/mol and $r = 0.5$. How large is the error of a difference?
4. Somebody says, "I subtract, so all errors go away." Give him a case from this section in which it was the other way round.
:::

::: figure fig:err-build-check {fig=q2-12-check-build-a-reaction width=1}
Three reactions on paper. Count the bonds of each type.
:::
