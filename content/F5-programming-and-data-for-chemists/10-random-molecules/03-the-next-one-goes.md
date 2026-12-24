---
title: The next one goes
---

In the last half-hour of our cell almost nothing happened. The program still threw its dice, minute after minute, and nearly always for nothing. A person who watches a kettle does better. She does not ask each second whether it boils. She asks: how long do I have to wait?

## Thirty clocks {#sec:rnd-clocks}

Think of 30 copies with an alarm clock each. Nobody knows when a clock will ring, but on average it rings after the time $1/k$. For a half-life of ten minutes this is $\qty{10}{min}/\ln 2 = \qty{14.4}{min}$. That is longer than the half-life, because a few clocks ring late.

Now you do not wait for one certain clock. You wait for the *first* of them. With thirty clocks something rings soon.

::: figure fig:rnd-next {fig=f5-10-who-goes-next width=1}
Thirty copies with their clocks. We do not ask which one rings. We ask when the first one rings, and then there are 29 left.
:::

::: derivation der:rnd-waiting-time (The wait for the next event) {lean="none: a step in words from the chance for one copy to the chance for all"}
*Step 1.* One copy is still there after the time $t$ with the chance e$^{-kt}$.

*Step 2.* Nothing at all has happened after the time $t$ if every one of the $N$ copies is still there. They act on their own, so the chances multiply. The chance that nothing has happened is

$$ \left(\mathrm{e}^{-kt}\right)^N = \mathrm{e}^{-Nkt}. $$

*Step 3.* This is the law of one copy that has the rate constant $Nk$. The mean wait of one copy is $1/k$. So the mean wait for the next event is

$$ \text{mean wait} = \frac{1}{N k}. $$

*Step 4.* To draw one wait, draw a number $u$ between 0 and 1 and let $1 - u$ be the chance that nothing has happened yet: $\mathrm{e}^{-Nkt} = 1 - u$. Then

$$ t = \frac{-\ln(1 - u)}{N k}. $$

We take $1 - u$ and not $u$, because the dice can give 0 but never 1, and the logarithm of 0 does not exist.
:::

With 30 copies the mean wait is $\qty{14.4}{min}/30 = \qty{0.48}{min}$, about half a minute. With 3 copies it is 4.8 minutes, and the last copy lets you wait 14.4 minutes on average.

::: figure fig:rnd-waits {fig=f5-10-waits-get-longer width=1}
The mean wait for the next event, against the number of copies that are left. With many copies something happens all the time, and the last two take about as long as the first twenty-four together.
:::

## From event to event {#sec:rnd-events}

::: algorithm alg:rnd-next (Copies from event to event)
1. Set the clock to zero.
2. Draw a number $u$ between 0 and 1.
3. Work out the wait $-\ln(1-u)/(Nk)$, with $N$ the number of copies that are left.
4. Move the clock on by the wait. One copy goes at this moment.
5. If copies are left, go back to step 2.
:::

Do the first three events by hand, with the first three numbers of the seed 10. The rate constant is $k = \qty{0.0693}{min^{-1}}$.

| Copies left | $u$ | $-\ln(1-u)$ | Wait in min | Clock in min |
| ---- | ---- | ---- | ---- | ---- |
| 30 | 0.7850 | 1.537 | 0.739 | 0.74 |
| 29 | 0.0593 | 0.0611 | 0.030 | 0.77 |
| 28 | 0.1476 | 0.160 | 0.082 | 0.85 |

Three copies have gone in the first minute. Two of them went nearly together. That looks like a cause, and it is chance.

```go file=examples/F5/dice/dice.go region=decay
// Decay gives the time at which each of n copies goes, in the order in which they
// go. The rate constant k is for one copy, and the times are in the unit of 1/k.
func Decay(n int, k float64, r *rand.Rand) []float64 {
    times := []float64{}
    t := 0.0
    for n > 0 {
        wait := -math.Log(1-r.Float64()) / (float64(n) * k)
        t = t + wait
        times = append(times, t)
        n = n - 1
    }
    return times
}
```

The line with `wait` is step 3. The function gives back the times in their order, and there is one for each copy. It has no length of a step, so nobody can choose a bad one. Of what we said about $k\,\Delta t$ in @sec:rnd-chance-in-a-step, nothing is left to worry about.

```text
$ go run ./F5/cmd/10-last
seed 10
one cell, minutes: 0.7 0.8 0.9 1.8 2.1 2.5 3.2 4.3 4.9 6.7 6.8 7.3 8.2 9.5 10.6
11.2 11.8 11.8 12.0 13.3 13.4 13.4 16.7 19.4 27.4 32.3 32.7 33.8 34.1 93.1
1000 cells: half of the copies gone after 9.73 min, spread 2.58
1000 cells: the last copy gone after 57.1 min, spread 18.6
```

We broke the long line in two for the page. The fifteenth copy went after 10.6 minutes, so the half was gone close to the half-life. But look at the end. One copy was left at 34 minutes, and it stayed for another hour.

::: figure fig:rnd-no-empty {fig=f5-10-no-empty-steps width=1}
The same molecule with two programs. The first asks at each tick, and an open tick is a question for nothing. The second jumps from event to event. Both use the seed 10, but they use its numbers in different ways, and so they tell different stories.
:::

Both programs are right. The first is easier to change: you can let the cell write new messages while the old ones fall apart. The second is exact and wastes nothing. When there are several reactions, the second way gets a second throw, for the question *which* reaction comes next. Volume P17 begins there.

## When does the last one go? {#sec:rnd-last}

The smooth curve never comes to zero. But a cell does, and it is easy to ask when.

A quick answer would be: when the curve falls below one copy. For 30 copies this is so after $\log_2 30 = 4.91$ half-lives, or 49 minutes. The program says 57. Which is right?

::: example ex:rnd-last-one (The last copy)
The time of the last copy is the sum of all waits. Their means are $1/(30k)$, $1/(29k)$ and so on up to $1/(1k)$. So

$$ \text{mean time of the last} = \frac1k\left(1 + \frac12 + \frac13 + \dots + \frac1{30}\right) = \frac{\qty{3.995}{}}{k}. $$

In half-lives this is $3.995/\ln 2 = 5.76$, and in our cell 57.6 minutes. The thousand cells gave 57.1, with a spread of 18.6. The mean of a thousand such numbers scatters by about $18.6/\sqrt{1000} = 0.6$, so 57.1 fits well.

The same sum, cut off after 15 waits, tells when half of the copies are gone: after $0.677/k$, with a spread of $0.178/k$. The smooth law says $\ln 2/k = 0.693/k$. For 30 copies that is 9.8 minutes in place of 10.0.
:::

The curve falls below one after 49 minutes, and the last copy goes after 58. The two are not the same question. At the moment when the curve stands at one, a cell has one copy *on average*. Some cells have none, and some have three.

::: figure fig:rnd-last {fig=f5-10-time-of-the-last width=1 interactive=time-of-the-last}
The time of the last copy in a thousand cells. The line shows the mean, and the arrow shows where the smooth curve falls below one copy. On the site you choose how many copies a cell has at the start.
:::

Look at the shape of the heap in @fig:rnd-last. It rises fast and has a long tail to the right. A cell in which the last copy lives for 90 minutes is rare, but it came in 55 of the thousand cells. Our first cell with its 93 minutes is of this kind.

## It has waited so long {#sec:rnd-no-memory}

From minute 34 on our cell had one copy only. At minute 80 somebody could say: this copy is now three quarters of an hour older than all others were. It must go any moment.

Must it? Look at the rule. The chance to go in the next minute is 6.7 percent, for a fresh copy and for an old one. There is nothing in the copy that counts the minutes (@sec:dec-no-age). At minute 80 its mean wait is 14.4 minutes, as it was at minute 34 and as it was at the beginning.

::: misconception mis:rnd-due (It has waited long, so it must go soon)
*The idea:* the half-life is ten minutes, and this copy has been here for an hour. It is overdue.

*What is true:* a copy has no memory and no plan (@sec:rnd-no-memory). It is easy to slip here, because the things that we know best do have an age: bread, shoes, people. We have read no study about how many learners think so. @fig:rnd-error-due sets the two pictures side by side. We let the program collect the 459 copies of a thousand cells that were still there after an hour. From then on they lasted 14.3 minutes on average. A fresh copy lasts 14.4.
:::

::: figure fig:rnd-error-due {fig=f5-10-error-due width=1}
The wrong idea on the left: a clock in the molecule runs down, and the hand is near the end. On the right is what the rule says: the same dice at each moment.
:::

This is also why nobody can say *which* copy goes next. All we can give is the chance. With molecules, that is all there is to know.

::: check chk:the-next-one-goes
1. The curve in @fig:rnd-check-wait shows the mean wait against the number of copies left. At which number is the mean wait 2.9 minutes?
2. You have two cells with 30 copies each and look for the first event in any of the two. How long do you wait on average?
3. In one cell the first copy goes after 3 minutes. Is this strange?
4. Why can the time of the last copy be longer than the time at which the curve falls below one?
:::

::: figure fig:rnd-check-wait {fig=f5-10-check-wait width=0.9}
For the first question. The half-life of a copy is 10 minutes.
:::

We have used a thousand cells because a thousand is a round number. Was it enough?
