---
title: Differences That Share a Floor
---

You have nineteen lines and three unknown numbers: the middle, $\tilde B_0$ and $\tilde B_1$. One could throw all of them into one large fit. There is a finer way. Take two lines whose arrows have one end in common. Then one of the ladders falls out of the sum.

## Two arrows to one ceiling {#sec:hcl-one-ceiling}

Look at R(0) and P(2). The first molecule goes from $J$ = 0 up to $J$ = 1. The second one goes from $J$ = 2 down to $J$ = 1. Both end on the *same* upper rung (@fig:hcl-ceiling).

::: figure fig:hcl-ceiling {fig=p5-05-pairs-with-one-ceiling width=1}
Two arrows to one upper rung. The arrows differ in length only because they start at different heights. Their difference is the distance between two rungs of the lower ladder.
:::

Think of two people who climb to the same roof, one from the ground and one from a step that is a little higher. The roof may have any height. The difference of their ways is the height of that step.

So the difference of the two lines knows nothing about the upper ladder, and nothing about the middle of the band. It is a piece of the *lower* ladder. In general, R($J-1$) and P($J+1$) both end at $J$.

::: law law:hcl-same-upper (Two lines with the same upper state) {evidence=lab:hcl-one-hundred-twenty-seven lean="none: the derivation is a problem of this chapter"}
For a stiff molecule
$$ \tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1) = 4\tilde B_0\,(J + \tfrac12), \qquad J = 1, 2, 3, \ldots $$ {#eq:hcl-lower-ladder}
The difference belongs to the state $v$ = 0 and to nothing else.
:::

::: example ex:hcl-lower-ladder (The lower ladder from two lines)
R(0) stands at 2906.25 and P(2) at 2843.63 cm⁻¹ [@plyler1960]. How large is $\tilde B_0$?

A guess first. The teeth of the band stand about 20 apart, and this is $2\tilde B$. So the constant is near 10.

The sum. Both lines end at $J$ = 1, so the factor is $4 \times 1.5 = 6$:
$$ \tilde B_0 = \frac{\qty{2906.25}{} - \qty{2843.63}{}}{6} = \frac{\qty{62.62}{}}{6} = \qty{10.437}{}\ \mathrm{cm^{-1}}. $$

*What this means:* two lines are enough for the turning of the lower state, and you did not have to know where the middle is. The factor 6 is the height of the rung $J$ = 2, because $J(J+1)$ is 6 there and 0 on the ground. With all lines and the stretching the constant is 10.441.
:::

## Two arrows from one floor {#sec:hcl-one-floor}

Now turn it over. R(1) and P(1) both start at $J$ = 1. One goes up to $J$ = 2, the other one down to $J$ = 0. What is left in the difference is a piece of the *upper* ladder (@fig:hcl-floor).

::: figure fig:hcl-floor {fig=p5-05-pairs-with-one-floor width=1}
Two arrows from one lower rung. Their difference is the distance between two rungs of the upper ladder.
:::

::: law law:hcl-same-lower (Two lines with the same lower state) {evidence=lab:hcl-one-hundred-twenty-seven lean="none: the derivation is a problem of this chapter"}
For a stiff molecule
$$ \tilde\nu_\mathrm{R}(J) - \tilde\nu_\mathrm{P}(J) = 4\tilde B_1\,(J + \tfrac12), \qquad J = 1, 2, 3, \ldots $$ {#eq:hcl-upper-ladder}
The difference belongs to the state $v$ = 1 and to nothing else.
:::

::: example ex:hcl-upper-ladder (The upper ladder from two lines)
R(1) stands at 2925.91 and P(1) at 2865.10 cm⁻¹ [@plyler1960]. How large is $\tilde B_1$?

A guess first. The bond is a little longer in the upper state. So the constant must be a little *smaller* than 10.437.

The sum:
$$ \tilde B_1 = \frac{\qty{2925.91}{} - \qty{2865.10}{}}{6} = \frac{\qty{60.81}{}}{6} = \qty{10.135}{}\ \mathrm{cm^{-1}}. $$

*What this means:* the constant is smaller by 3 percent. So the moment of inertia is larger by 3 percent, and the bond is longer by one and a half percent. You have just measured how much a bond grows when it shakes one step more.
:::

You can keep both rules apart with one question: *which end do the two arrows share?* What they share falls out. What they do not share is what you see. The two arrows share the ceiling, and you see the floor. They share the floor, and you see the ceiling.

## All pairs together {#sec:hcl-all-pairs}

One pair uses two lines and leaves the other seventeen lying. Take all pairs. The first law gives nine differences, the second one eight. Plot them against $J + \tfrac12$. By the two laws each set must lie on a straight line through zero, and its slope is four times the constant (@fig:hcl-straight).

::: figure fig:hcl-straight {fig=p5-05-differences-on-a-line width=1}
The measured differences of H³⁵Cl. The filled points belong to the lower ladder, the open ones to the upper ladder. The two lines have the slopes $4\tilde B_0$ and $4\tilde B_1$. All points come from the lines of 1960 [@plyler1960].
:::

Two lines, two slopes. The lower ladder has the steeper one. A picture like this is a strong test. If one line had a wrong number, its point would jump out by 20 or 40 cm⁻¹, and you would see it from the other end of the room.

But is the line straight? Your eye says yes. Do not ask the eye, ask the rest. Take the line $4\tilde B_0(J + \tfrac12)$ away from the points and enlarge what is left (@fig:hcl-bend).

::: figure fig:hcl-bend {fig=p5-05-slopes-that-bend width=1}
What is left when the straight line is taken away. If the molecule were stiff, all points would lie at zero. They fall, slowly first and then fast. The curve is $-8\tilde D(J+\tfrac12)^3$.
:::

The points bend down. At $J$ = 9 the difference is 3.6 cm⁻¹ too small, and the lines are good to 0.02. This is the stretching of Chapter 3: a fast molecule is pulled longer, so its upper rungs lie lower than those of a stiff stick. With the term of the stretching, $-\tilde DJ^2(J+1)^2$, in both ladders, the difference becomes
$$ \tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1) = (4\tilde B_0 - 6\tilde D)(J + \tfrac12) - 8\tilde D\,(J+\tfrac12)^3 . $$ {#eq:hcl-bent}
Divide by $4(J + \tfrac12)$, and you have a straight line again, this time against $(J+\tfrac12)^2$. Where it starts, you read $\tilde B_0$, less a tiny $\tfrac32\tilde D$ that is smaller than 0.001 cm⁻¹. From its slope, $-2\tilde D$, you read the stretching. The data lab does this with a pencil.

All nineteen lines together give, by least squares,
$$ \tilde B_0 = \qty{10.441}{}, \quad \tilde B_1 = \qty{10.137}{}, \quad \tilde D = \qty{5.3e-4}{}, \quad \tilde\nu_0 = \qty{2885.98}{}\ \mathrm{cm^{-1}}. $$
With these four numbers no line is wrong by more than 0.006 cm⁻¹. Four numbers instead of nineteen: that is what it means to understand a band.

::: check chk:hcl-which-pair
@fig:hcl-check-pair shows three pairs of lines of hydrogen chloride.

1. In which pair do the two arrows share a rung? Is it an upper or a lower one?
2. What does the difference of this pair tell you, and how many times $\tilde B$ is it?
3. You want to know the *other* ladder. Which partner must R(3) have then?
:::

::: figure fig:hcl-check-pair {fig=p5-05-check-which-pair width=1}
For @chk:hcl-which-pair. Three pairs, their places and their differences, in cm⁻¹. The places are measured [@plyler1960].
:::
