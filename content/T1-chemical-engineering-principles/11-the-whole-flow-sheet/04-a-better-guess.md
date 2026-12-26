---
title: A better guess
---

Two hundred rounds, because the argon is so slow. But did you not know after two rounds already that each step is 0.975 of the one before? Then why do you walk the whole way? You could calculate where it ends.

In this section you do that, with a ruler.

## The staircase {#sec:wfs-staircase}

::: figure fig:wfs-staircase {fig=t1-11-staircase width=1 interactive=wfs-staircase-slider}
The rounds as a staircase. The steep line is "what comes back is what I guessed". The flat line is what the plant makes of a guess. In the moving version you change the slope of the plant's line.
:::

Draw two lines into one picture (@fig:wfs-staircase). To the right goes your guess, and upwards goes what comes back. The first line is the rule of the plant, $g$. For the reactants it starts at the height 77.2 and climbs by 0.78 for each step to the right. The second line is the one on which both numbers are equal.

Now go one round. From your guess go straight up to the plant's line: that is what comes back. Go across to the line of equal numbers: that makes it your next guess. Up again, across again. You climb a staircase between two lines, and the stairs get smaller. At the top the lines cross, and there is the end: what you put in comes out.

What does the staircase of the argon look like? Its plant line has the slope 0.975, nearly the same as the slope 1 of the other line. The two lines leave each other only a narrow gap. So the stairs are low, there are many of them, and the crossing is far away.

And without a purge? Then the slope is 1. The lines are parallel and never meet. The staircase climbs for ever. This is what you saw in @ex:rec-no-purge: a loop without a way out has no steady end, so no method can find one.

## Jump along the line {#sec:wfs-jump}

Two points are enough for a straight line. And after two rounds you have two points.

::: figure fig:wfs-jump-along-the-line {fig=t1-11-jump-along-the-line width=1}
Two rounds give two points. The line through them crosses the line of equal numbers at the end of all rounds.
:::

::: theorem thm:wfs-jump (The jump)
Two guesses $x_0$ and $x_1$ came back as $g_0$ and $g_1$. The line through these two points has the slope
$$ q = \frac{g_1 - g_0}{x_1 - x_0} , $$
and if $q$ is not 1, it crosses the line of equal numbers at
$$ x^* = x_1 + \frac{g_1 - x_1}{1 - q} . $$ {#eq:wfs-jump}
If the rule of the plant is a straight line, then $x^*$ is its fixed point, and the jump is exact. The two guesses must be different.
:::

::: lean thm:wfs-jump
**A computer checked this.** Lean checked where the line through two different guesses crosses the line of equal numbers: at $x^*$ and nowhere else, if $q$ is not 1. It also checked that the jump lands on the fixed point when the rule of the plant is a straight line. The rule of a real plant is often bent. Then the jump is only a new guess. It is often a better one, but this proof does not say so.
:::

You know this formula already, in another coat. $g_1 - x_1$ is the change of the last round. The jump says: go this step, and add at once all the steps that would follow. With $q = 0.5$ this makes the step twice as long, and with $q = 0.975$ it makes it 40 times as long.

::: example ex:wfs-jump (Argon in two rounds)
*The question.* From an empty loop the argon comes back as 0.975 mol, and in the second round as 1.925625 mol. Where does it end?

*The two points.* $x_0 = 0$ gave $g_0 = 0.975$. This was the next guess, so $x_1 = 0.975$, and it gave $g_1 = 1.925625$.

*Slope.* $q = (1.925625 - 0.975)/(0.975 - 0) = 0.975$.

*Jump.* $x^* = 0.975 + (1.925625 - 0.975)/(1 - 0.975) = 0.975 + 0.950625/0.025 = 39.0$ mol.

*Check.* One round from 39.0: $0.975 \times (1 + 39.0) = 39.0$. It comes back as it went in.

*Answer.* 39.0 mol after two rounds, and not after two hundred.

*Look back.* Why did we write so many digits? Try it with 0.98 and 1.93, rounded as in the table of @ex:wfs-rounds. Then $q = 0.969$, and the jump lands at 32 mol. With a slope so near to 1 the two lines are nearly parallel, and a hair's breadth at the start moves their crossing by a mile.
:::

For the reactants two rounds are enough as well: 77.22 and 137.45 give 351.0 mol. The same rounded to 77.2 and 137.5 gives 353 mol. Here the rounding does much less, because the slope is 0.78.

People call the jump the method of Wegstein, after the man who described it in a journal in 1958 [@wegstein1958]. We have read only the title of his paper. Programs for flow sheets offered it early, beside the plain rounds [@biegler1996].

## Rounds that swing, and rounds that run away {#sec:wfs-run-away}

Until now every slope was between 0 and 1. Can it be different? Take the two pans of Chapter 8. The steam of the first pan heats the second one, and both together have to boil off 769.2 kg of water in an hour.

::: example ex:wfs-two-pans (Two pans, two ways round)
*The question.* How much water does the first pan boil off? In @ex:enf-two-pans you solved two equations. Now guess.

*Two books.* The water: $m_1 + m_2 = 769.2$. The heat of the second pan, with the numbers put together: $2104.5\,m_1 + 152\,000 = 2357.7\,m_2$.

*First guess.* Each pan does half: $m_1 = 384.6$ kg.

*Way A.* Use the heat first. It gives $m_2 = 407.8$ kg. Then the water gives the next guess, $m_1 = 769.2 - 407.8 = 361.4$ kg. Go on: 382.1, 363.7, 380.1. The guess jumps to and fro, a little less each time. It will settle, but it needs many rounds.

*Way B.* Use the water first. It gives $m_2 = 384.6$ kg. Then the heat gives $m_1 = 358.6$ kg. Go on: 387.7, 355.2, 391.6. It jumps to and fro as well, and each time a little *more*. This way never comes to an end.

*The jump.* Take the first two rounds of the bad way: $x_0 = 384.6$ gave 358.65, and $x_1 = 358.65$ gave 387.72. So
$$ q = \frac{\qty{387.72}{} - \qty{358.65}{}}{\qty{358.65}{} - \qty{384.6}{}} = \qty{-1.12}{} , \qquad x^* = \qty{358.65}{} + \frac{\qty{387.72}{} - \qty{358.65}{}}{1 + \qty{1.12}{}} = \qty{372.4}{kg} . $$

*Answer.* 372.4 kg in the first pan and 396.8 kg in the second. This is the result of Chapter 8, and it came out of rounds that run away.

*Look back.* The two books are the same in both ways. Only the *order* in which you use them is different. So if a table of yours runs away, do not blame the plant. Go round the other way, or jump.
:::

The slope tells you the whole story:

| Slope of the plant's line | What the rounds do |
| ----------------- | -------------------------------------- |
| between 0 and 1 | a staircase that climbs to the end |
| between $-1$ and 0 | a spiral that swings and comes in |
| above 1 | a staircase that runs away |
| below $-1$ | a spiral that runs away |

Between $-1$ and 1 the rounds find the end, and the nearer the slope is to zero, the faster they do it. At 1 there is no end. At $-1$ the guess swings between two numbers for ever.

## When the line is a curve {#sec:wfs-curve}

The jump is exact for a straight line. Is the plant's line straight? (On a bent line the table above still counts near the crossing, with the slope that the line has there.) In our loop it is, because one fifth reacts, however the gas is mixed. In a real reactor argon is in the way: the more argon, the less reacts. Then the line bends.

::: figure fig:wfs-jump-that-misses {fig=t1-11-jump-that-misses width=1}
A plant with a bent line. The jump from the first two rounds lands too far to the right. Rounds from there and a second jump repair it.
:::

For @fig:wfs-jump-that-misses we made such a rule ourselves: the share that reacts is 24 percent, less half the share of argon, and the argon stands at its last value from the start. This is a toy, and no measured reactor. From an empty loop the reactants come back as 87.2 and 154.1 mol. The jump lands at 372.5 mol. The true end is 352.4 mol.

So did the jump fail? Before it, 198 mol were missing. After it, 20 mol are too many. This is not the end, but it is a much better guess. Go two rounds from there, 367.4 and 363.6 mol, and jump again. You land at 352.4 mol. For a curve you do not jump once. You go round, jump, go round, jump.

Two things can go wrong, and it is good to know them before you meet them.

- *The jump lands at nonsense.* If the slope is near 1, the jump is long, and it can end below zero. No pipe carries less than nothing. Early users of the method met this in their programs, and they set limits for the jump [@barchers1975]. When it happens to you, go two more plain rounds and try again.
- *The streams talk to each other.* If the argon changes how much hydrogen reacts, then the line for the hydrogen moves while you climb. Jump only when the ratio of the changes has become steady.

After each jump go one round. It costs you a minute, and it tells you whether you have landed.

::: figure fig:wfs-check-staircase {fig=t1-11-check-staircase width=1}
Check question. Three plants and three starts. In which picture does the guess run away?
:::

::: check chk:wfs-jump
1. Answer the question of @fig:wfs-check-staircase.
2. A guess of 100 comes back as 90, and the guess of 90 comes back as 84. Where is the end?
3. In way A of @ex:wfs-two-pans the slope is $-0.89$. What would the rounds do with a slope of $-0.1$?
4. For a loop without a purge somebody uses @eq:wfs-jump and gets a division by zero. What is the formula trying to tell him?
:::
