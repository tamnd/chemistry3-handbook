---
title: What a pass does not tell you
---

You have the pass, the three proofs hold, and the program prints a height with ten digits. How many of them may you believe? And what do people read out of a pass that is not in it?

## How far to trust it {#sec:sad-trust-it}

Four things can go wrong, and each has its own size.

- *The land is not the true land.* This is the error of the method. At a pass some bonds are half broken, and there the approximations are worst. So a method that is good for valleys need not be good for passes.
- *The set of functions is too small.* {{SETS}}
- *The number means something else.* An energy difference without vibration, one with zero-point energy, and a $\Delta G^\ddagger$ can differ by several kilojoules. A measured rate belongs to the last one, and a measured line to none of them (@sec:sad-barrier-is-not-the-line).
- *It is the wrong pass.* This error has no size. No better method repairs it.

::: figure fig:sad-how-far {fig=q2-05-how-far-to-trust width=1}
Mean errors of computed barriers, computed minus reference, all computed by others (triangles). Local density approximation, black, for 66 barriers in two groups [@shukla2023]. A hybrid functional, blue, for 76 barriers to which it was fitted [@li2025tao]. The red scale turns the error into a factor for the rate at 25 °C.
:::

Look at the direction of the bars in @fig:sad-how-far. All of them point to the left: the computed barriers are too low. The simplest functional, the local density approximation, misses by 84 kJ/mol in one half of the cases and by 49 in the other. That is more than many whole barriers. A hybrid functional mixes in some exchange of Hartree-Fock, and its mean error falls to 5 kJ/mol. With too little of this exchange the barriers stay too low, and with too much they come out too high [@santra2022].

There is a reason for the sign. In a simple functional each electron feels a little of its own charge. It is as if the electron pushed itself away, and it spreads out more than it should. In a half-broken bond the electrons are spread over several atoms anyway, so just there the mistake makes the energy too low. The valleys gain less from it. The pass sinks, and the barrier with it [@shukla2023]. The paper sorted its 66 barriers by the size of this push on itself, and the group with the larger push has the longer bar. More on these recipes stands in @sec:lev-recipes.

What does an error of this size do? A barrier stands in an exponent. The hybrid ωB97X-D misses 898 reference barriers by 6.3 kJ/mol on average, without regard to the sign [@santra2022]. At 25 °C this is a factor of 13 in the rate, up or down. The error of the local density approximation is a factor with eight zeros or more. So a computed barrier is seldom good for a rate, and it is often good for a *comparison*. If two passes look alike, the method makes nearly the same error twice, and most of it falls out of the difference (@exr:sad-two-passes).

## Three sentences to think about {#sec:sad-three-sentences}

::: misconception mis:sad-keep-the-top (The top is a molecule for a short time)
"The transition state is an intermediate with a short life. The computer has found its structure, so it exists." The program does print a structure, with lengths to the last digit, as if somebody had measured it. But there is no moment at which a molecule *is* this structure. It comes over the top with some speed and some swing, a little beside the lowest place. An intermediate lies in a valley, and a small push brings it back (@fig:sad-error-top). Learners mix the two up often, and @mis:pas-pass-in-a-bottle has a study on it. The list of waves settles the question in a second: no minus is an intermediate, one minus is a pass (@sec:sad-read-the-list).
:::

::: figure fig:sad-error-top {fig=q2-05-error-highest-of-the-drawing width=1}
The wrong idea and the right one. Above, somebody reads each bend of the line as a thing with a name of its own, X, Y and Z. Below, the same line with a push: only from the hollow does the ball come back.
:::

::: misconception mis:sad-any-minus (Each minus is a pass)
"The list begins with −20, so this is a transition state." Look at how much ground falls. For a moving mass of 1 u and a way of 50 pm, a hill of 750i falls by 25 kJ/mol, and one of 20i by 0.02 (@fig:sad-error-noise). That is less than the marks at which an optimizer stops. So the sign of such a number hangs on small errors: on a grid, on a stop that came too early, on a direction that is a turn of the whole molecule. Tighten the marks and compute again. If the minus stays, push the molecule along it and see where it goes (@sec:sad-let-it-run). We found no study on this idea.
:::

::: figure fig:sad-error-noise {fig=q2-05-error-any-imaginary-wave width=1}
Two hills with one imaginary wave each, 750i and 20i, drawn to the same scale. Both are parabolas for a moving mass of 1 u.
:::

::: misconception mis:sad-the-pass (The program finds *the* pass)
"I gave it the start and the product, and it found the transition state." It found the pass that was near the guess. There may be a lower one, over which nearly all molecules go, while your fine pass stands empty. A chain that can turn has many ways over one and the same reaction, one for each of its shapes. A program cannot tell you about a pass that nobody has asked for. So try several guesses (@sec:sad-where-to-begin), and say how many they were and how they differed. This idea has no study that we know of.
:::
