---
title: Letters that get lost
---

David Meltzer gave written questions about heat and work to 653 students of physics, and he talked with 32 more. Many knew what a quantity of state is. But they used the idea too widely, for heat and for work as well [@meltzer2004]. The second box below is about this. The other four are mistakes that this chapter invites, and not a list from a study. Answer the question in each box before you read on.

::: misconception mis:var-decoration (The small letter is not decoration)
Two students stand at the line $y = 1.4x$ of @sec:var-aslant and ask how the sum of squares changes with $B$. One finds $+2189$ and the other $-859$, in mg s. Both have computed $\frac{\partial Q}{\partial B}$. Who made the mistake?

Nobody. The first held $A$, and the second held $C$. It is the same line, the same sum and the same $B$, and the two slopes do not even have the same sign (@fig:var-decoration). Without the small letter you do not know whether you should make $B$ larger or smaller. When a book leaves it out, look for the sentence that says what is held. If there is none, the slope has no meaning yet.
:::

::: figure fig:var-decoration {fig=f1-06-decoration width=0.8}
Two cuts through one point. The dashed pieces have the slopes at $B = \qty{1.4}{s/mg}$. With $A$ held the sum climbs there, and with $C$ held it falls.
:::

::: misconception mis:var-round-trip (After a round trip the work is not zero)
A gas goes round the loop of @fig:var-loop and is back in its first state. A student says: "Pressure, volume and temperature are the same as before. So nothing has happened, and the work is zero." Which part of the sentence is true?

The first one. All quantities of state are back, and the internal energy is one of them. But work is not a quantity that the gas *has*. It is something that passed through the wall on the way, and so is heat. In the loop they do not vanish. They cancel each other: the work that went out is the heat that came in. In the study a large majority of the students in the interviews thought that the work or the heat of such a round is zero [@meltzer2004]. Every engine shows the opposite, for its gas or its water comes back to the same state in each round (@sec:var-loop).
:::

::: misconception mis:var-cancel (The three steps do not cancel)
Somebody writes the three slopes of @eq:var-cyclic in a row and strikes out $\partial p$ against $\partial p$, $\partial T$ against $\partial T$ and $\partial V$ against $\partial V$. What is left is 1. But the numbers in @fig:var-three-slopes give $-1$. Where is the mistake?

In the first stroke. One $\partial p$ is the change of the pressure in a locked vessel, and the other is the change in a bath with a moving piston. They have the same name and are two different numbers. You may cancel only when the same thing is held in both slopes, as in $\left(\frac{\partial V}{\partial T}\right)_p \left(\frac{\partial T}{\partial V}\right)_p = 1$ (@sec:var-cyclic).
:::

::: misconception mis:var-cv-only-locked ($C_V$ is not only for locked vessels)
One mole of argon is warmed by 10 K under a free piston. By how much does its internal energy grow? "I cannot use $C_V$," says a student, "for the volume does change."

He can. The answer is $\qty{12.47}{J/K} \times \qty{10}{K} = \qty{124.7}{J}$. The letter $V$ tells how the slope was measured, and not where it may be used. The total change of $U$ has two parts, and for an ideal gas the part from the volume is zero (@sec:var-two-capacities). So $C_V\,\mathrm{d}T$ is the change of $U$ on every way. What you may not do is call it the *heat*. The heat is 207.9 J here. For a real gas or for water the second part is not zero, and then you have to add it.
:::

::: misconception mis:var-flat-lowest (Two zeros do not make a lowest point)
A computer moves the atoms of a molecule until all slopes of the energy are zero. Has it found a stable molecule?

Perhaps. It can also stand on a pass, and there the smallest push sends the molecule down on one side or on the other. Even a look along the axes does not decide it, since $x^2 + y^2 - 3xy$ climbs along both and falls between them. You have to look at how the slopes change, with $a$, $b$ and $c$ as in @thm:var-bowl-or-pass (@sec:var-pass).
:::

Most of these boxes have one cure. Before you compute a slope, say one sentence aloud: "I change this, and I hold that."
