---
title: The jump
---

Pure water is the simplest liquid that we have, and it carries a riddle. It splits a little, $\ce{H2O <=> H+ + OH-}$, and the ions join again (@der:pro-water in P2). Everybody knew how *many* ions there are. How *fast* they come and go nobody knew.

## Three pushes {#sec:jum-three-pushes}

What can you push a mixture with? Anything that moves its equilibrium, if you can change it suddenly.

::: figure fig:jum-three-ways-of-a-push {fig=p4-13-three-ways-of-a-push width=1}
Three pushes. Heat moves an equilibrium that takes up or gives off heat. Pressure moves one whose volume changes. A strong electric field pulls ions apart. Under each push stands what the reaction must have, so that the push works.
:::

- **Temperature.** The liquid gets a few degrees warmer in about a millionth of a second. This is the *temperature jump*. The equilibrium moves if the reaction has a heat (@der:far-van-t-hoff in P2).
- **Pressure.** A pressure falls suddenly. The equilibrium moves if the two sides have different volumes.
- **Field.** A strong electric field makes a weak electrolyte split a little more. When the field goes away, the ions join again.

Eigen used all three, and before them a fourth one: sound. A sound wave is a pressure that goes up and down, and if a reaction is about as fast as the sound swings, it takes some of its energy. Sea water swallows sound in this way because of the magnesium sulfate in it, and in Göttingen Eigen, Tamm and Kurtze found out why [@eigen1967].

::: figure fig:jum-eigen-in-gottingen {fig=p4-13-eigen-in-gottingen width=1}
A story in three pictures. A sound that dies too soon in sea water. A reaction that is as fast as the sound. And the question what a single push would do. After [@eigen1967].
:::

"Immeasurably fast" had been the word in the textbook of his own teacher. In 1967 he got half of the Nobel Prize, and he put these two words into the title of his lecture.

## What you see {#sec:jum-what-you-see}

@fig:jum-jump-in-a-cell shows the idea of a jump. Light goes through a small cell and falls on a detector. The cell gets warm at one blow. The colour cannot change at once, for the molecules need their time. The detector writes a curve, and the curve is an exponential with the time $\tau$.

::: figure fig:jum-jump-in-a-cell {fig=p4-13-jump-in-a-cell width=1}
The idea of a temperature jump: a small cell, a sudden warmth, a light and a detector. This is a drawing of the idea and not of an instrument.
:::

::: figure fig:jum-trace-of-a-jump {fig=p4-13-trace-of-a-jump width=1}
A record, computed with noise. At time zero the temperature jumps. The signal runs to its new rest, and after one $\tau$ 37 percent of the way are left. Here $\tau$ is 25 µs.
:::

So a jump needs three things, and @fig:jum-check-jump asks you for them. The equilibrium must *move*. The movement must be *seen*, as a colour, a glow or a current. And there must be enough on *both* sides at rest, for a mixture that has gone to its end by 99.99 percent has nothing to move.

::: figure fig:jum-check-jump {fig=p4-13-check-jump width=1}
For check question 1. Three mixtures at rest, with what is known of each. Which of them give no record in a temperature jump, and why?
:::

## Water {#sec:jum-water}

For water all three are fulfilled, even if the last one looks weak. Warm water has more ions (@fig:jum-warmer-more-ions). From 25 to 50 °C they grow by a factor of 2.3, so by three or four percent for each degree [@iapws2024]. And ions carry a current, so the current tells how many there are.

::: figure fig:jum-warmer-more-ions {fig=p4-13-warmer-more-ions width=1}
The $\ce{H+}$ in pure water against the temperature, and as much $\ce{OH-}$. The line goes up, and this is why a push works. Points computed from Table 3 of [@iapws2024].
:::

In fact Eigen and Leo De Maeyer took a *field* for water, and not a warmth. A strong field pulls some more molecules apart. When the field changes, the ions must find their new amounts. It needed the purest water that anybody could make, because any dirt brings ions of its own [@eigen1967]. The time that they found is the same that a jump would show.

::: example ex:jum-water (From 36 microseconds to the fastest reaction in water)
After the push the ions in pure water at 25 °C go home with $\tau$ = 36 µs. Which rate constant does the meeting of $\ce{H+}$ and $\ce{OH-}$ have?

*The law.* Take $\ce{H+}$ for A, $\ce{OH-}$ for B and water for C. @eq:jum-relaxation says $1/\tau = k_1([\ce{H+}] + [\ce{OH-}]) + k_{-1}$.

*The way back is small.* We leave $k_{-1}$ out and test this at the end.

*The number.* The sum of the ions is $2.0 \times 10^{-7}$ mol/L. So
$$ k_1 = \frac{1}{\qty{36e-6}{s} \times \qty{2.0e-7}{mol/L}} = \qty{1.4e11}{L/(mol.s)}. $$

*The way back.* At rest as many molecules split as ions join. That is $1.4 \times 10^{11} \times (1.0 \times 10^{-7})^2 = \qty{1.4e-3}{mol/(L.s)}$. A litre has 55.3 mol of water, so one molecule splits with $1.4 \times 10^{-3}/55.3 = \qty{2.5e-5}{s^{-1}}$. This is $k_{-1}$. Against $1/\tau$ = 28,000 per second it is nothing, and we were right to leave it out.

*In hours.* One molecule waits on average $1/(2.5 \times 10^{-5})$ = 40,000 s, or 11 hours, until it splits. And when it has, its ions are on their own for less than a tenth of a millisecond.
:::

So the answer to the question on the first page is 40 *microseconds*. If you wrote 40 milliseconds, you were in good company. It is hard to guess that so few ions find each other so soon.

Is this number large? In water two partners that need a proper meeting have a limit near $7.4 \times 10^{9}$. The ions of water are 19 times as fast. Opposite charges pull each other, and this helps a little. The rest is the strange way in which a proton travels: no single proton runs the whole way. Each water molecule in a row hands one on to its neighbour, like a row of people with buckets (@sec:pro-relay in P2). *Each meeting counts*, says Eigen, and the proton goes through a whole chain of hydrogen bonds [@eigen1967].

::: figure fig:jum-water-in-the-jump {fig=p4-13-water-in-the-jump width=1}
Two rhythms in the same water. Left: an oxonium ion and a hydroxide ion are three molecules apart, and the protons between them hop. Right: one water molecule and its clock, which rings about twice a day. A drawing.
:::

Think of both rhythms together. Any one molecule sits quiet for half a day. Yet in a litre $8.4 \times 10^{20}$ of them split in each second, and nobody sees anything. Rest is a busy thing.

## What a push cannot do {#sec:jum-what-a-push-cannot}

A push has a wall too. A reaction that is faster than the push sees only a slow warming, and it follows. With a jump of a millionth of a second you do not see a nanosecond. And a push is good for equilibria only. A reaction that goes to its end does not come to a rest near its old one. For the *hidden* substances of Chapter 6, which are born and die on a one-way road, you need another tool. It is light.

::: check chk:the-jump
1. Look at the three mixtures in @fig:jum-check-jump. Which of them are silent, and why? What would you try with each of these?
2. You add a little acid to water, until the pH is 6. Is $\tau$ longer or shorter than in pure water? By about which factor?
3. The curve of a jump is over in 1 µs, and the warming itself takes 1 µs. What have you measured?
4. Water splits once in 11 hours for each molecule. Why does the return to rest not take 11 hours?
:::
