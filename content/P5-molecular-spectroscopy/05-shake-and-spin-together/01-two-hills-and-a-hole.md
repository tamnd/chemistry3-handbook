---
title: Two Hills and a Hole
---

One photon, one jump. That rule has not changed. What is new is that this one jump changes *two* things.

## One jump, two changes {#sec:hcl-one-jump}

A molecule of hydrogen chloride flies through the tube. It turns, because nearly all molecules of a warm gas turn. It does not shake more than it must, because one step of shaking costs 2886 cm⁻¹, and the heat of a room is only 207 cm⁻¹. Now a photon comes and is taken. The molecule goes from $v$ = 0 to $v$ = 1. From then on it shakes more strongly.

But the photon also brings one packet of turn with it, and this packet cannot get lost. So the molecule turns one step faster afterwards, or one step slower. It cannot go on turning as before.

::: figure fig:hcl-two-changes {fig=p5-05-one-jump-two-changes width=1}
The same jump in three views. Left, the marked line in the band. In the middle, the molecule before and after: it shakes more, and it turns faster (the shaking is drawn much too large). Right, the arrow goes from one small ladder to the other.
:::

@fig:hcl-two-changes shows the main idea of this chapter. A line of this band is not a level, and it is not a molecule. It is the distance between a rung of the lower ladder and a rung of the upper ladder. Each ladder has its own shaking state, and its rungs are the turning states.

So the energy of the photon is used twice. The large part pays for the shaking. A small part is added when the molecule turns faster, and it is given back when the molecule turns slower. That is why the lines stand on *both* sides of 2886.

## Letters for the lines {#sec:hcl-letters}

::: definition def:hcl-branch (Branch) {lean="none: a definition"}
A **branch of a band** is the set of all lines in which $J$ changes in the same way. In the *R branch* it grows by one. In the *P branch* it falls by one. In the *Q branch* it stays the same.
:::

The letters are three neighbours of the alphabet, P, Q, R, for minus one, zero, plus one [@wikipediarovib2026]. In brackets behind the letter stands the $J$ of the *lower* state, from which the molecule starts. So R(2) goes from $J$ = 2 to $J$ = 3, and P(2) goes from $J$ = 2 to $J$ = 1.

Try the ends of this rule. There is a line R(0): a molecule that does not turn begins to turn. There is no line P(0), because a molecule that does not turn cannot turn slower. The P branch begins with P(1).

::: figure fig:hcl-all-arrows {fig=p5-05-two-ladders-all-arrows width=1}
The turning levels in $v$ = 0 and in $v$ = 1, with the first arrows of both branches. The gap between the two ladders is drawn much too small: it is 23 times as large as the first four rungs together.
:::

::: figure fig:hcl-build {fig=p5-05-build-the-band width=1 interactive=build-the-band}
From arrows to lines. Each arrow above gives the line below it. Its height in the band says how many molecules start from this rung, and how many directions are open to them.
:::

## The hole {#sec:hcl-hole}

Where would the line stand of a molecule that shakes more and turns as before? In the middle, at 2886 cm⁻¹. This would be the Q branch. For hydrogen chloride it is missing, and this is not a weak line. It is no line at all.

The reason is the packet of turn. A photon has one, always. The two atoms of $\ce{HCl}$ shake along the line on which they stand. In this motion there is nothing that could take a turn. So the packet must go into the turning of the whole molecule, and $J$ must change (@fig:hcl-hole).

::: figure fig:hcl-hole {fig=p5-05-hole-in-the-middle width=1}
Why the middle is empty. The photon brings one packet of turn. The molecule can use it to turn faster or slower. It cannot take the energy and leave the packet lying about, so the arrow with an unchanged $J$ is crossed out.
:::

Remember the words "along the line". In @sec:hcl-needle-rule you meet molecules that shake across it. They have a full middle.

## Where the lines stand {#sec:hcl-places}

Now the sum. Both ladders are ladders of a stick, but the sticks are not equal. In $v$ = 1 the bond is a little longer in the mean, so the upper constant $\tilde B_1$ is a little smaller than $\tilde B_0$. Call the distance between the two lowest rungs $\tilde\nu_0$, the *middle of the band*.

::: law law:hcl-branches (The two branches of a band) {evidence=lab:hcl-one-hundred-twenty-seven lean="none: the derivation is in the text"}
For a stiff straight molecule that shakes along its axis, the lines stand at
$$ \tilde\nu_\mathrm{R}(J) = \tilde\nu_0 + (\tilde B_1 + \tilde B_0)(J+1) + (\tilde B_1 - \tilde B_0)(J+1)^2, \qquad J = 0, 1, 2, \ldots $$ {#eq:hcl-r}
$$ \tilde\nu_\mathrm{P}(J) = \tilde\nu_0 - (\tilde B_1 + \tilde B_0)J + (\tilde B_1 - \tilde B_0)J^2, \qquad J = 1, 2, 3, \ldots $$ {#eq:hcl-p}
Here $J$ is the turning state from which the molecule starts, and $\tilde\nu_0$ is the middle of the band.
:::

::: derivation der:hcl-branches (Both branches from two ladders)
The lower rung has the height $\tilde B_0J(J+1)$. The upper rung has the height $\tilde\nu_0 + \tilde B_1J'(J'+1)$. A line is the difference. For the R branch $J' = J + 1$, and
$$ \tilde\nu_\mathrm{R} = \tilde\nu_0 + \tilde B_1(J+1)(J+2) - \tilde B_0J(J+1). $$
Write $n = J + 1$. Then $(J+1)(J+2) = n^2 + n$ and $J(J+1) = n^2 - n$. So $\tilde\nu_\mathrm{R} = \tilde\nu_0 + (\tilde B_1 + \tilde B_0)n + (\tilde B_1 - \tilde B_0)n^2$. For the P branch $J' = J - 1$, and the same steps with $n = -J$ give the second line.
:::

The derivation gives a present: it is *one* formula for both branches. Put $n$ = 1, 2, 3 for R(0), R(1), R(2), and $n$ = −1, −2, −3 for P(1), P(2), P(3). The value $n$ = 0 is the hole.

Look at the last term. $\tilde B_1 - \tilde B_0$ is negative, and $n^2$ is always positive. So this term pushes all lines down, to the left, and it pushes the far ones the most. In the R branch the teeth get closer and closer. In the P branch they move apart. The measured lines show it. The first teeth of R stand 19.66, 19.01, 18.38 and 17.72 cm⁻¹ apart, those of P 21.47, 22.05, 22.63 and 23.18. Take a ruler to @fig:hcl-opening. You can see it with the naked eye.

::: example ex:hcl-where-is-r2 (Where does R(2) stand?)
The constants are $\tilde\nu_0$ = 2885.98, $\tilde B_0$ = 10.441 and $\tilde B_1$ = 10.137 cm⁻¹. (You will get them yourself in this chapter.) Where does the line stand on which a molecule goes from $J$ = 2 to $J$ = 3?

A guess first. It is an R line, so it lies above the middle. It is the third one, and the steps are about 20. So it stands near 2945.

The sum, with $n = J + 1 = 3$:
$$ \qty{2885.98}{} + \qty{20.578}{} \times 3 - \qty{0.304}{} \times 9 = \qty{2885.98}{} + \qty{61.73}{} - \qty{2.74}{} = \qty{2944.97}{}\ \mathrm{cm^{-1}}. $$

*What this means:* the measured line stands at 2944.92 [@plyler1960]. The formula is good to a few parts in a hundred thousand. What is missing, 0.05 cm⁻¹, is the stretching of the bond by the turning (Chapter 3). A molecule in $J$ = 3 is pulled longer than one in $J$ = 2.
:::

::: check chk:hcl-name-the-line
@fig:hcl-check-name shows a band of a molecule with two atoms. One line has a mark.

1. Which letter and which number has the marked line?
2. In which turning state is the molecule afterwards?
3. Can a molecule that is not turning give this line?
4. How do you find the first line of each branch, if nobody has written a number on the picture?
:::

::: figure fig:hcl-check-name {fig=p5-05-check-name-the-line width=1}
For @chk:hcl-name-the-line. An invented band. More energy is on the right.
:::

## The shape of the hills {#sec:hcl-hills}

Why are the lines in the middle of each hill the strongest? You know the answer from Chapter 3. The lower ladder is the same one, and the crowd stands on it in the same way. At room temperature 5 percent of the molecules are in $J$ = 0, 13 in $J$ = 1, 18 in $J$ = 2, 19 in $J$ = 3, 16 in $J$ = 4, and then fewer and fewer. A line can only be strong if many molecules start there.

The crowd is divided between the two branches, but not into equal halves. From $J$ the molecule can go up to a state with $2J + 3$ directions or down to one with $2J - 1$. The larger goal takes more. So the share $(J+1)/(2J+1)$ goes into the R line, and $J/(2J+1)$ into the P line. For $J$ = 0 everything goes to R. For $J$ = 1 it is two thirds, and for a large $J$ it is nearly one half. That is why the R hill is higher than the P hill.

So each of the two hills is a picture of the crowd. It is the hill of Chapter 3, drawn twice: once to the right, and once in a mirror to the left. In @sec:hcl-area we turn this around and ask the hills for the temperature.
