---
title: Orbitals that need themselves
---

One electron and one nucleus: this was a problem with a formula. Add a second electron, and there is no formula any more. The two push each other, and the push depends on where both are at the same moment. This section replaces the push by something that a pencil can handle. Then it finds out how to begin.

## The push of a cloud {#sec:scf-push-of-a-cloud}

In Chapter 8 you let each electron of helium move in the *cloud* of the other one. Look at this step again, because now it becomes a method.

A point electron at a distance of 0.5 bohr from the nucleus pushes as a point does. Come close to it, and the push grows without end. If you use this push, your electron needs to know at every moment where the other one is. A cloud does not ask for this. It is the same charge, but spread out in the way that the square of the orbital says. Its push is smooth everywhere (@fig:scf-mean-of-the-other).

::: figure fig:scf-mean-of-the-other {fig=q1-13-mean-of-the-other width=1}
The energy of the push along a line through a helium atom. Dashed: the other electron is a point, 0.5 bohr to the right of the nucleus. Full line: the other electron is a cloud around the nucleus. Far away the two agree. Near the point they do not.
:::

How large is the push of the cloud? For the best single function of helium, $\mathrm{e}^{-\zeta r}$ with $\zeta$ = 1.6875, it is 1.69 $E_\mathrm{h}$ at the nucleus and not more, 0.91 at 1 bohr and 0.50 at 2 bohr. At 2 bohr nearly the whole cloud lies inside, and from there on it acts as if all of it sat at the centre.

So the first decision of the method is this:

**Each electron moves in the push of the average cloud of all the others.**

The decision is wrong in one point, and you should keep it in mind to the end of the volume. Real electrons keep out of each other's way at each moment. In the model an electron knows only where the others are *on average*. If both electrons of helium are at the right side for a moment, the cloud does not notice. What this costs is small, about one percent of the energy, and it is the subject of Chapter 14.

## Round and round {#sec:scf-round-trip}

This decision, taken to its end, is the **method of Hartree and Fock**. With a cloud in place of a point, each electron has an equation of its own, with a fixed push in it. An equation for one electron is something that you can solve. But the push needs the clouds, and the clouds are the squares of the orbitals, and the orbitals are what you want to find. The equation needs its own answer as an input.

You have met such equations in F1. There you put the answer back in, and what came out was the next guess (@sec:apx-back-in). Here is this idea for electrons.

::: algorithm alg:scf-round-trip (The round trip) {concept=hartree-fock-method}
1. **Guess.** Choose an orbital for each pair of electrons. It may be a bad one.
2. **Build.** Square the orbitals to get the clouds. Compute the push of the clouds, and add it to the motion and to the pull of the nuclei.
3. **Solve.** Solve the equation for one electron in this push. You get new orbitals.
4. **Compare.** Are the new clouds the same as the old ones, to the figures that you want? If not, go back to 2 with the new ones.
5. **Stop.** The orbitals now make the push that makes the orbitals.
:::

::: figure fig:scf-round-trip {fig=q1-13-round-trip width=1}
The circle. A guess makes a push, the push makes new orbitals, and the new orbitals are the next guess. The way out is the question at the bottom.
:::

::: definition def:scf-self-consistent (Self-consistent) {concept=self-consistent-field lean="none: a word for the end of a circle"}
A cloud is **self-consistent** if the orbitals that you compute in its push give the same cloud back. The push of such a cloud is the **self-consistent field**.
:::

The words are from Douglas Hartree, who went this way for atoms in 1927 [@wikipediahartreefock2026]. "Field" is the push and pull that an electron feels. "Self-consistent" says that the end fits to itself. It does not say that the end is right.

In @fig:scf-walk-the-circle you can walk the circle for $\ce{HeH+}$, one step at a time. Look at how the numbers change: the second round changes much, the third a little, and from the fifth on you see nothing any more.

::: figure fig:scf-walk-the-circle {fig=q1-13-walk-the-circle width=1 interactive=walk-the-circle}
Six rounds for $\ce{HeH+}$. Left: how many of the two electrons are at the helium. Right: the energy. On a screen you take each step yourself, and you can choose where the electrons are at the start.
:::

**When do you stop?** That depends on what you want to know. Say how large an error you can live with, and stop when a whole round changes less than that. Two things help you here.

- Do not look at the energy only. Near the end the energy moves much less than the cloud. You know the reason from Chapter 7: at the lowest place a small error in the function costs only its square in the energy.
- A small change in one round is not a promise. If each round removes nine tenths of the error, the rest is small. If each round removes one tenth, a small change can hide a long way.

## When the circle swings {#sec:scf-swing}

Does the walk always end? No. Pull the two atoms of $\ce{H2}$ apart to 5 bohr, and start with a cloud that is a little lopsided: 1.10 electrons on the left atom and 0.90 on the right. What will the next orbital do? It avoids the crowded side. So it leans to the right, and by more than the first one leaned to the left: 0.84 on the left. The next one leans back, still more. After eight rounds nearly both electrons jump from one side to the other in each round (@fig:scf-swing).

::: figure fig:scf-swing {fig=q1-13-a-round-trip-that-swings width=1}
Hydrogen at 5 bohr. Orange: each round takes the new cloud as it is, and the walk swings more and more. Blue: each round takes half of the old cloud and half of the new one. The walk comes to rest at one electron on each atom.
:::

At this distance the two functions hardly touch, so nothing holds the orbital in the middle, and the push has it all its own way. Each round answers the last one too strongly. A driver who turns the wheel too far has the same trouble.

The cure is just as old. Turn the wheel only half way: put half of the old cloud and half of the new one into the next round. This is called *mixing*. In the figure it turns a walk that runs away into one that is done after five rounds. Programs do something cleverer. They look at several of the last rounds and guess where the walk is going. But a program that prints "not converged" tells you the same as the orange line, and mixing is the first thing to try.

One more warning belongs here. When the walk comes to rest, the orbitals fit to themselves. This makes the energy *flat* in every direction, as at the bottom of a valley. But a pass between two mountains is flat too. A computer that has found one place at rest has not shown that there is no lower one (@exr:scf-three-starts).

::: check chk:scf-circle
1. In @alg:scf-round-trip, which step has the error of the method in it, and which steps only have errors of the arithmetic?
2. @fig:scf-check-stop has the rounds of a calculation. You want the energy to 1 kJ/mol, which is 0.0004 $E_\mathrm{h}$. After which round do you stop? And if you want the electrons at the helium to 0.001?
3. How many rounds does the hydrogen atom need?
4. The two atoms of a molecule are equal. The start has 1.3 electrons on the left atom and 0.7 on the right. After one round there are 0.9 on the left. Do you expect a quiet end?
:::

::: figure fig:scf-check-stop {fig=q1-13-check-stop width=0.95}
For question 2 of @chk:scf-circle. The rounds for $\ce{HeH+}$: the energy with the nuclei, and the number of electrons at the helium.
:::
