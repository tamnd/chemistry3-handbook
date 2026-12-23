---
title: Draw from your own runs
---

Somebody asks how long you need to go to school. You looked at your watch today: 14 minutes and 20 seconds, give or take a second. That is a good watch. But tomorrow it rains, and on Friday the traffic lights are against you. The second is the uncertainty of your watch. It is not the uncertainty of your way to school. Many constants in the literature have the ± of a watch.

## Eighteen runs in one fit {#sec:cur-eighteen-runs}

In P4 you met an enzyme that opens a dye, and the dye turns from yellow to red. Jean-Marie Frère, Olivier Verlaine and André Matagne measured 18 runs, with five amounts of dye, and gave all their readings away [@frere2023]. A run is followed for a minute or a little more, and we have a reading each 3 seconds, 405 in all. Each run obeys the same law with the same two numbers: $K_\mathrm{M}$, the amount of dye at which the enzyme works at half its full rate, and $V$, the full rate (@law:hel-briggs-haldane). For a whole run the law reads

$$ s_0 - s + K_\mathrm{M} \ln\frac{s_0}{s} = V t , $$ {#eq:cur-whole-run}

where $s_0$ is the dye at the start and $s$ the dye that is left. It cannot be solved for $s$ with ordinary signs. So the model is a small program of its own. It gets $K_\mathrm{M}$, $V$ and the number of a reading, looks up the run and the time, and finds $s$ with Newton's method. To the fit this is a model like any other.

```text
$ go run ./F5/cmd/05-enzyme
18 runs, 405 readings
one fit:    K 30.2 ± 0.45   V 0.551 ± 0.004   tied 0.967
```

The starts were 30 and 0.5, and the answer came in less than a second. $K_\mathrm{M} = 30.2 \pm 0.45$ µmol/L, $V = 0.551 \pm 0.004$ µmol/(L s). That is an uncertainty of 1.5 percent for one and of 0.7 percent for the other. The typical miss of a reading is 0.30 µmol/L, and the curves run through the points as if they were painted. Would you print it?

## Where does the ± come from? {#sec:cur-where-from}

The rule of the program is short. It takes the typical miss of the points and divides it by the length of the own slopes of a number. "Length" means the root of the sum of the squares. For a straight line you know this rule from F3 (@der:fit-slope-error). Two things are hidden in it.

- *It uses the points that you gave it, and nothing else.* It looks at how the points dance round the curve.
- *It counts each point as a new and free witness.* 405 readings are 405 witnesses, and with four times as many the ± would be half as large.

But are they free? In one run there is one portion of enzyme. If it was 3 percent too small that day, all the readings of this run are slow, and they are slow *together*. The points lie on a perfect curve, a perfectly wrong one. They do not dance, so the program sees nothing.

We can look. Hold $K_\mathrm{M}$ at 30.2 and fit $V$ for each run by itself.

::: figure fig:cur-within-between {fig=f5-05-within-a-run-between-runs width=1}
The value of $V$ from each of the 18 runs, with $K_\mathrm{M}$ held at 30.2 µmol/L. The narrow band is the ± of the program. Data: Frère and others 2023 [@frere2023].
:::

The 18 values go from 0.497 to 0.585. Their mean is 0.550, and one run differs from the mean by 0.025, which is 4.5 percent. The paper does not say why, and we do not know. It may be the portion of enzyme, the portion of dye, the temperature, the moment of mixing. But it is there, and the program says 0.004 and knows nothing of it.

## Names in a bag {#sec:cur-names-in-a-bag}

How large is the uncertainty then? The honest way would be to do all 18 runs again, and again, a hundred times, and to look how much the answer moves. Nobody will pay for that. Here is a trick that costs nothing. It looks like cheating at first, and it is not.

You have 18 runs. They are the best picture that you have of what runs in this laboratory look like. So write the number of each run on a slip of paper and put the slips into a bag. Draw one, write down its number, *and put it back*. Draw again, 18 times in all. Some runs are drawn twice or three times, and some not at all. Fit the constants to these 18 runs. Then begin again with a full bag.

::: figure fig:cur-draw-again {fig=f5-05-draw-again width=1}
A slip is drawn, noted and put back. After 18 draws you have a new set of runs, and the fit gives new constants. Then the same again.
:::

Why put it back? Without that you would draw the same 18 runs each time, and the answer would never move. With it, each bag is what another week in the same laboratory might have given: a few more of the fast runs, a few less of the slow ones.

Do it once with a small bag, five runs with the lowest amount of dye. Their values of $V$ are 0.582 (run 201), 0.497 (202), 0.528 (203), 0.522 (204) and 0.583 (205). A die has six faces, so a 6 means "throw again". The throws 3, 1, 3, 5, 2 give the values 0.528, 0.582, 0.528, 0.583 and 0.497, with the mean 0.544. The throws 4, 4, 2, 1, 3 give 0.530. After a hundred rounds you see how much a mean of five such runs moves about.

::: definition def:cur-bootstrap (Bootstrap) {lean="none: a definition, with nothing to prove"}
The **bootstrap** finds the uncertainty of a result from the data themselves. It draws a new set of the same size from the old one, puts each piece back after drawing it, computes the result again, and repeats this many times. The scatter of the results is the uncertainty.
:::

The name comes from an old joke about a man who pulls himself up by the straps of his own boots. But the method pulls nothing out of thin air. It uses what the 18 runs know about each other, and the first fit had not used it.

::: algorithm alg:cur-bootstrap (Draw whole runs again)
1. Give each of the $n$ runs a number.
2. Draw a number $n$ times, and put it back each time.
3. Fit the model to the runs that were drawn. A run that came twice counts twice.
4. Write down the constants.
5. Do rules 2 to 4 a few hundred times.
6. Give the standard deviation of the constants as their uncertainty.
:::

One word in the title of the box matters more than all the rest: *whole*. If you put the 405 readings into the bag and not the runs, you treat them as free witnesses again. The result is a small ± as before. Put into the bag what was made anew each time. Here it is the run.

## A die that everybody can check {#sec:cur-a-die}

The program needs a die. This one is a sum on paper: multiply the last number by 16,807, divide by 2,147,483,647, and keep the remainder.

```go file=examples/F5/fit/again.go region=dice
// Dice gives a die for the seed. Each call of the die gives a whole number from 0 to n-1.
// The same seed gives the same numbers again.
func Dice(seed int) func(n int) int {
    state := seed
    return func(n int) int {
        state = state * 16807 % 2147483647
        return state % n
    }
}
```

The function gives back a function, as a scale did in Chapter 4. The die remembers its last number in `state`, and `%` is the remainder of a division. The numbers look like chance, but the same *seed* gives the same row again. This is on purpose. A reader of your report can draw the same bags and must get the same result. In Chapter 10 chance becomes a subject of its own, and there you use the dice that come with Go.

Drawing from the bag is then one round:

```go file=examples/F5/fit/again.go region=draw
// Draw takes n times one of the numbers 0 to n-1 from a bag, and puts it back each time.
func Draw(n int, die func(n int) int) []int {
    drawn := []int{}
    for range n {
        drawn = append(drawn, die(n))
    }
    return drawn
}
```

With the seed 1921 the first bag has the runs 403, 202, 201, 601, 202, 404, 402, 402, 1001, 201, 203, 1002, 604, 203, 1001, 404, 404 and 401. Run 404 came three times. Run 801 did not come at all. Now the program draws 300 bags and fits each of them.

```go file=examples/F5/cmd/05-enzyme/main.go region=bag
die := fit.Dice(1921)
manyK, manyV := []float64{}, []float64{}
for range 300 {
    chosen := []float64{}
    for _, i := range fit.Draw(len(all), die) {
        chosen = append(chosen, all[i])
    }
    again, err := fitRuns(chosen)
    if err != nil {
        fmt.Println(err)
        return
    }
    manyK = append(manyK, again.P[0])
    manyV = append(manyV, again.P[1])
}
_, uK := fit.Scatter(manyK)
_, uV := fit.Scatter(manyV)
```

`all` has the numbers of the 18 runs. `fitRuns` collects the readings of the chosen runs and calls `fit.Fit`. `Scatter` gives the mean and the standard deviation of a list, and the low line says that we do not need the mean.

::: example ex:cur-eighteen-runs (Two uncertainties for one constant)
```text
300 bags:   K ± 2.3   V ± 0.024
bag 1: K 33.8  V 0.601
bag 2: K 27.8  V 0.526
bag 3: K 30.6  V 0.558
bag 4: K 28.5  V 0.533
bag 5: K 29.2  V 0.549
```

The first five bags already tell the story. $K_\mathrm{M}$ goes from 27.8 to 33.8, and the first fit had promised ± 0.45. The bags give ± 2.3 for $K_\mathrm{M}$ and ± 0.024 for $V$. Both are five to six times as large as what the program had printed.
:::

::: figure fig:cur-bag {fig=f5-05-bag-of-runs width=1 interactive=bag-of-runs}
Each dot is one bag: a pair of constants from 18 drawn runs. The cloud is long and thin, because the two numbers are tied. The small cross is what the program had promised. On the site you draw the bags one by one.
:::

Look at the shape of the cloud. A bag with a large $K_\mathrm{M}$ has a large $V$ too. It is the long valley of @fig:cur-valley-of-two, and now the runs themselves walk along it.

So the report says: $K_\mathrm{M} = 30 \pm 2$ µmol/L and $V = 0.55 \pm 0.02$ µmol/(L s), from 18 runs, by drawing whole runs again. The authors of the paper used another way and give $31 \pm 3$ µmol/L [@frere2023]. The two agree. With ± 0.45 an honest reader would have looked for a difference that is not there.

::: figure fig:cur-two-uncertainties {fig=f5-05-two-uncertainties width=1}
The same constant with the ± of the program, with the ± of the bags, and as the authors give it. Data: Frère and others 2023 [@frere2023].
:::

## What the ± does not know {#sec:cur-what-pm-does-not-know}

::: misconception mis:cur-plus-minus (The ± of the program is the uncertainty)
*The idea:* The program computes the uncertainty by a strict rule. So the true value lies in there, or close to it.

*What is true:* The rule asks how well the points of this set fix the numbers of this model, if the model is right and each point is free. It does not see a run that is slow as a whole, a thermometer that shows one degree too much, or a law that does not hold. The ± is the smallest uncertainty that you can have, and the true one is larger. We found no study that says how many people believe the idea. We only know that it stands in many reports. The bags of @sec:cur-a-die show how large the gap can be.
:::

The bag has limits as well. With five runs in it, it gives a rough idea and no more, and with two runs it is useless. It also cannot see what is wrong in *all* the runs. If the instrument reads 10 percent too much every day, each slip in the bag has this mistake on it. Against that only another instrument helps, or a sample whose value is known.

And then there are the digits. A program holds numbers with sixteen of them, and it will print all if you let it: 30.219876543. The first two of them mean something here. The others are the noise of your own arithmetic. *Round the ± to one digit, or to two if it begins with a 1. Then cut the value at the same place.*

::: figure fig:cur-error-digits {fig=f5-05-error-more-digits width=1}
Sixteen digits on the screen, and two that the runs can carry.
:::

::: figure fig:cur-check-uncertainty {fig=f5-05-check-uncertainty width=1}
For the check: a line from an invented report.
:::

::: check chk:draw-from-your-own-runs
1. What is missing in the line of @fig:cur-check-uncertainty? Name two questions that you would ask.
2. You have one run with 1000 readings. Which uncertainty can the program give you, and which can no bag give you?
3. Throws 2, 5, 2, 4, 4 with the five runs of the small bag. Which runs are in the bag, and what is the mean of $V$?
4. A friend draws from the bag without putting the slip back. What does he find for the uncertainty?
:::

You have all the tools now. It is time for a curve of your own, and for one that is more than a hundred years old.
