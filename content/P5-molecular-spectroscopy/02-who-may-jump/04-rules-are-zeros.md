---
title: Rules Are Zeros
---

A transition dipole that is zero closes a door. For most pairs of states you can see the zero without computing. You need the drawing of two functions and one question: is there for each piece above the line an equal piece below it?

::: definition def:jmp-selection-rule (Selection rule)
A **selection rule** says for which pairs of states the transition dipole is not zero. A line that keeps the rule is called *allowed*. A line that breaks it is called *forbidden*, and this means only: its transition dipole is zero *in the model for which the rule was made*.
:::

The last words are important. The next section lives on them.

## Left and right {#sec:jmp-odd-even}

Put the zero of the place in the middle. A function is *even* when it is the same on the left and on the right. It is *odd* when it is the same with the other sign. The place $x$ itself is odd: minus on the left and plus on the right.

Products follow the rule of signs. Even times even is even, odd times odd is even, and even times odd is odd. An odd product has as much area below as above, and its area is zero. For the three factors this gives:

| Lower state | Place | Upper state | Product | Area |
| --------------- | ---------- | --------------- | --------------- | --------------- |
| even | odd | even | odd | zero |
| odd | odd | odd | odd | zero |
| even | odd | odd | even | in general not zero |
| odd | odd | even | even | in general not zero |

::: rule rule:jmp-parity (Even goes to odd) {evidence=lab:jmp-ten-squares lean="none: a rule about integrals; the box is worked out in the text"}
In a system that is the same on the left and on the right, light joins only an even state with an odd one.
:::

In the box the states 1, 3 and 5 are even and the states 2, 4 and 6 are odd. So the door is open from 1 to 2, 4 and 6, and closed to 3 and 5. @fig:jmp-odd-even shows six products. No number was needed.

::: figure fig:jmp-odd-even {fig=p5-02-odd-and-even width=1}
Six products of lower state, place and upper state in a box. Where the two shaded parts cancel, the door is closed.
:::

The rule holds for each molecule with a middle, and for atoms. The cloud of 1s is even. So is 2s, and so is 3d. The cloud of 2p is odd. A hydrogen atom goes from 1s to 2p with light, but not to 2s and not to 3d. For more kinds of symmetry than one mirror F7 has the full method, with a table for each shape (@prop:see-zero-unless). It is the same thought: a product that must change its sign has the area zero.

"In general not zero" is a careful word. Symmetry can close a door. It cannot promise that an open door is wide. From 1 to 4 it is open, and we found a line that is 156 times weaker.

## One step of the spring {#sec:jmp-one-step}

Parity lets the spring go from state 0 to 1, 3, 5 and so on. But the spring is stricter. Take the bell of its lowest state and multiply it by the place. What you get is a hill on one side and a valley on the other. This is state 1, up to a number. *Exactly* state 1, and nothing else is in it. So its area with state 3 is zero, because different states are at right angles.

For the higher states the place makes two. In Q1 you met two operations that go one step up and one step down on the ladder of the spring (@der:vib-ladder). The one was "times $q$, minus the slope", the other "times $q$, plus the slope". Add them. The slope drops out, and "times $q$" stays. So a multiplication by the place is one step up plus one step down:
$$ q\,\psi_v = \sqrt{\tfrac{v+1}{2}}\;\psi_{v+1} + \sqrt{\tfrac v2}\;\psi_{v-1}. $$ {#eq:jmp-spring}

::: figure fig:jmp-spring-steps {fig=p5-02-spring-joins-neighbours width=1}
Left: the bell of the lowest state times the place is state 1. Right: from each rung of the spring the place leads to the next one up and the next one down.
:::

One condition is hidden here. The light does not pull at the place of the bond, but at its dipole. If the dipole grows evenly with the stretch, in a straight line, it is a number plus a multiple of $q$. The number gives nothing, because of the right angles. The multiple gives one step.

::: rule rule:jmp-spring (One step of the spring) {evidence=lab:jmp-how-forbidden lean="none: from the ladder of the spring in Q1 and a straight dipole"}
A spring whose dipole changes in a straight line with its length takes and gives light only with $\Delta v = \pm1$. The size of the grip is the *slope* of the dipole, and not the dipole.
:::

Here is the change of the dipole again, from the first section of this chapter, now as a formula. And there are two weak places in the rule: a bond is not a perfect spring, and its dipole is not a perfect straight line. Chapter 4 measures both.

## One step of the stick {#sec:jmp-one-turn}

For a turning stick the place is a direction. The light has its field along $z$, and the shadow of the dipole on it is $\mu\cos\theta$. Take the lowest state, $J = 0$. It has the same value in all directions. Multiply it by $\cos\theta$. The result is plus above and minus below: it is a state with $J = 1$. Multiply this one by $\cos\theta$, and you have $\cos^2\theta$. This is a constant part, $J = 0$, and a part with $J = 2$, and nothing else. It goes on in this way. The cosine makes one step up plus one step down (@fig:jmp-stick-steps).

::: figure fig:jmp-stick-steps {fig=p5-02-stick-joins-neighbours width=1}
Left: the state with $J = 0$ times the cosine is a state with $J = 1$. Right: the doors of the turning stick. Each number is a value of $J$.
:::

::: rule rule:jmp-stick (One step of the stick) {evidence=lab:vib-co-and-its-lines lean="none: from the shapes of the turning states"}
By turning only, a molecule of two atoms takes and gives light with $\Delta J = \pm1$, and only if it has a dipole at rest.
:::

There is a second way to see it, and it is deeper. A thing that turns has an angular momentum, and it does not change unless somebody from outside changes it. By the door of the dipole a photon brings exactly one unit of angular momentum along. If a molecule swallows it, its own turning must take up this unit (@fig:jmp-one-turn). So $J$ goes up by one or down by one, according to the direction of the unit. It could also stay the same with the arrow turned aside. But for a simple stick the parity closes this door, and from $J = 0$ to $J = 0$ it is closed in any case.

::: figure fig:jmp-one-turn {fig=p5-02-photon-brings-one-turn width=1}
Three ways to add the unit of the photon to the turning of a molecule. The arrows are angular momenta, and their lengths are drawn in a simple way.
:::

The rule is about the photon and not about the kind of jump. When a molecule shakes harder, it must turn differently, too. Chapter 5 makes a whole pattern of lines from this sentence.

## The spin does not turn over {#sec:jmp-spin}

The electric field pulls at the charge of an electron. The spin has no charge, and the field finds nothing on it to pull. In the integral the spins of the two states then stand as a factor of their own. If they are different, they are at right angles, and the factor is zero.

::: rule rule:jmp-spin (The spin stays) {evidence=xp:jmp-calcium-doors lean="none: from the operator of the dipole, which has no spin in it"}
Light changes the place of the electrons and not their spin. A state with paired spins (a singlet) goes to a singlet, and one with two parallel spins (a triplet) to a triplet.
:::

::: figure fig:jmp-spins {fig=p5-02-spins-do-not-turn width=1}
A lowest state with paired spins, and two excited states. The door to the singlet is open. The door to the triplet is closed as long as spin and orbit know nothing of each other.
:::

So a molecule that has come into its lowest triplet cannot fall down with light, or only slowly. It sits in a trap. Chapter 12 is about molecules that glow long after the lamp is off, and this trap is the reason.

## All rules on one page {#sec:jmp-all-rules}

@fig:jmp-rules puts the rules together. Read it from left to right: what jumps, what the rule says, and which area is zero. The rules do not compete. A jump that changes several things must pass all doors at once.

::: figure fig:jmp-rules {fig=p5-02-table-of-rules width=1}
The rules of this chapter, the zero from which each one comes, and the chapters where they work.
:::

::: check chk:jmp-find-the-zero
@fig:jmp-check-zero shows four pairs of functions. None of them has a name, and they do not belong to a box. The place is counted from the middle.

1. Which pairs are joined by light, and which are not?
2. For one pair symmetry does not decide. Which one, and what would you have to do?
:::

::: figure fig:jmp-check-zero {fig=p5-02-check-find-the-zero width=1}
For the question. Four pairs of a lower and an upper function, drawn from invented formulas.
:::
