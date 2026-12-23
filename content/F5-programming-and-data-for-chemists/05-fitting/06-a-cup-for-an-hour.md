---
title: A cup for an hour
---

A cup of warm water on a table does nothing at all, and that makes it a good patient. It cools for an hour, and you only have to look at it from time to time. Everybody knows the curve that it should follow. A warm thing loses heat faster when it is much warmer than the room, so the difference to the room falls like a decay. Isaac Newton had this thought. Does your cup know it?

## The cup {#sec:cur-the-cup}

**Not yet tested by a person.** The numbers further down are computed, and nobody has done this lab yet. If you do it, your cup is worth more than our table.

:::: lab lab:cur-cup-for-an-hour (A cup for an hour) {kind=activity kit=kitchen,measuring adult=true materials="warm-water 250 mL, water, thermometer 1 piece"}

This lab is for everybody from ten years on. You need warm water from the tap, not above 50 °C, a heavy cup that does not tip over, a kitchen thermometer with a metal probe and a display, a tray, a clock, paper and a pencil. It takes an hour and a quarter, and most of it is waiting.

::: safety

- **Water:** not above 50 °C, because hotter water burns the skin. It comes from the tap, with no kettle, no cooker and no flame. An adult fills the cup, and the thermometer goes in before any hand does.
- **Small child:** no child under six is in the room, except with an adult who watches only the child.
- **Cup:** it stands on the tray and not at the edge of the table. If it breaks, an adult picks up the pieces with thick gloves or with a brush and a pan. Nobody walks there with bare feet until it is done.
- **Computer and cable:** they stay on another table, because water and electricity do not go together.
- **Thermometer:** one with a metal probe, because glass can break in the cup, and never one with mercury. The lid of its battery stays closed. Afterwards it goes where no small child can reach it. A battery that is swallowed can do severe damage within two hours [@poisoncontrolbattery2026]. Call the emergency number at once, and do not make the person throw up.
- **Throw away:** the water goes into the sink. Nobody drinks it.
- **If something goes wrong:** hold a burn under cool running water for 20 minutes, and ask a doctor if it is large or has blisters [@nhsburns2026].

:::

**Get ready.**

1. Find the emergency number of your country and write it here before you begin: ______
2. Put the thermometer beside the empty cup for ten minutes. What it shows is the temperature of the room. Write it down.
3. Draw a table with two columns, time in minutes and temperature in °C. Write the times first: each half minute up to 5, then each two minutes up to 60.
4. Put the cup on the tray, away from sun, wind and heater. The adult begins with the cold tap and turns it warmer little by little. The adult holds only the end of the probe in the water, and fills the cup when it shows between 40 and 50 °C.

**Measure.**

5. Put the probe into the middle of the water, and lean it against the rim so that it stands by itself. Start the clock.
6. Read the temperature at each time of your table. Before each reading, stir once round with the probe, always in the same way.
7. Do not blow, do not add water, and do not move the cup. If you miss a time, leave the box empty. Do not fill it in later from memory.
8. At the end read the temperature of the room once more.

::::

::: figure fig:cur-lab-cup {fig=f5-05-lab-cup width=1}
The table of the lab: the cup on its tray with the probe in it, the clock, and the paper with the times already written down.
:::

**Fit it.** Type your two columns into a file like `examples/F5/data/05-cup.csv`, with `t_min,temp_C` in the first line. Then write the temperature of your room into the program `05-cup` and give it the name of your file. It fits three models.

```go file=examples/F5/cmd/05-cup/main.go region=models
known := func(p []float64, t float64) float64 {
    return room + p[0]*math.Exp(-p[1]*t)
}
free := func(p []float64, t float64) float64 {
    return p[2] + p[0]*math.Exp(-p[1]*t)
}
second := func(p []float64, t float64) float64 {
    return room + p[0]*math.Exp(-p[1]*t) + p[2]*math.Exp(-p[3]*t)
}
```

The first one is Newton's cup: the room is known, and one constant does it all. In the second one the program may choose the temperature of the end. The third one has a second, faster loss for the first minutes.

If you have no computer, do it with a pencil. Take the difference to the room for each reading, find its logarithm, and plot it against time. Hold a ruler against the last forty minutes. Do the first five minutes lie on the same line?

**What we expect.** Our table is computed for a room of 21 °C and a cup that begins at 46 °C. It is not measured. In its first minutes some heat goes into the cold wall of the cup, and the warm water loses more than Newton's share, because it steams. For such a table the program prints:

```text
$ go run ./F5/cmd/05-cup
room known   22.7 ± 0.2  0.0187 ± 0.0004  typical miss 0.57
room free    18 ± 0.6  0.0296 ± 0.002  26.2 ± 0.7  typical miss 0.44
second loss  21.6 ± 0.05  0.0171 ± 8e-05  3.33 ± 0.07  0.524 ± 0.02  typical miss 0.07
```

::: figure fig:cur-lab-two-laws {fig=f5-05-lab-cup-two-laws width=1}
A computed cup. Left the temperatures with Newton's curve, right the logarithm of the difference to the room. The line bends in the first minutes. Not measured.
:::

Read the second row with care. The program found a better fit when it was allowed to choose the end, and it chose a room of 26.2 °C. Your thermometer says 21. So the model has bent a number that you know, to hide a fault that it cannot name. The ± of 0.7 gives no warning. This is a good reason to hold a number fixed when you have measured it.

The third row misses by less than a tenth of a degree, which is less than a kitchen thermometer can show. But even this is not the whole truth, because the table was computed with another law than the model has. The model is good enough for these data. That is all a fit can say.

**Three questions for your own curve.** Does the line of logarithms bend at the start, and for how many minutes? Which room does your program choose, when it may? And what is left over, a mess or a bow?

**It did not work?** If the temperature jumps up and down, the water was not stirred in the same way each time. If it falls much faster than ours, look for a draught or for a thin cup of metal. If it stands still for the first readings, the thermometer is slow: wait half a minute after you put it in, and begin then.

**Change one thing.** Do it again with the same safety box, and the adult fills the cup again. This time put a saucer on the cup, and leave a gap for the probe. Which of the constants changes more, the slow one or the fast one? Say your guess first.

## Your first constant {#sec:cur-your-first-constant}

In 1921 Farrington Daniels and Elmer Johnston published a table. A gas, dinitrogen pentoxide, falls apart into other gases at 55 °C, and the pressure in a closed bulb rises [@daniels1921]. The gas follows the law of the first order over almost the whole way. You have seen this run in P4. Now you take its constant out of the table with your own program.

::: lab lab:cur-your-first-constant (Your first constant from a real table) {kind=data data=daniels-johnston-1921}
**A lab on paper.** You work with numbers that were printed in 1921, and with nothing else. You need a calculator, or the program `05-pressure`.

1. The program first opens the file of the handbook, `data/P2/daniels-johnston-1921/extract/run-26.csv`, and stops. Read its message, and say what it wants from you.

```text
$ go run ./F5/cmd/05-pressure
../data/P2/daniels-johnston-1921/extract/run-26.csv: line 18, column 1: found "inf", and a number was expected
16 readings
```

2. The last line of that file has the pressure for the time "infinite", 331.3 mmHg. It belongs to the end of the reaction and is no reading at a time. So the program takes a copy without this line, `examples/F5/data/05-run-26.csv`, and holds the number apart. How many readings are left?
3. The column in the file is the pressure $p$ of the gas that has already reacted. What is left is $331.3 - p$. At 7 minutes $p$ is 151.9 mmHg, and at 8 minutes 168.0. Half of 331.3 is 165.7. Read the half-life from this, and compute a starting value for $k$.
4. The program fits the line of logarithms and the curve. Compare the two constants.

```text
line of logarithms: k 0.0900, uncertainty 0.0003 per minute
curve:              k 0.0914, uncertainty 0.0002 per minute
largest miss of the curve: -0.8 mmHg
```

5. The authors give 0.00150 per second at this temperature. Turn it into a constant per minute. Which of your two values is closer?
:::

Here is the part that shows both fits. The two starting values of the curve come from question 3.

```go file=examples/F5/cmd/05-pressure/main.go region=two
left, logs := []float64{}, []float64{}
for _, p := range gone {
    left = append(left, atStart-p)
    logs = append(logs, math.Log(atStart-p))
}
straight := func(p []float64, t float64) float64 { return p[0] - p[1]*t }
fading := func(p []float64, t float64) float64 { return p[0] * math.Exp(-p[1]*t) }
line, err := fit.Fit(straight, t, logs, []float64{5.8, 0.09})
if err != nil {
    fmt.Println(err)
    return
}
curve, err := fit.Fit(fading, t, left, []float64{331, 0.09})
if err != nil {
    fmt.Println(err)
    return
}
```

**What you should find.** There are 16 readings. The half-life is about 7.9 minutes on the clock of the table, so $k$ begins near 0.09. The line gives $0.0900 \pm 0.0003$ per minute and the curve $0.0914 \pm 0.0002$. The authors' constant is $0.00150 \times 60 = 0.0900$ per minute, the same as the line.

So who is right? The two values differ by about four times their common uncertainty, and yet they come from the same 16 numbers. Neither ± is wrong. Each one answers its own question, and the question was: how well do the points fix the number, *if all points are free and all errors are alike*? The line of logarithms believes this of the logarithms, and the curve believes it of the pressures. Both cannot be true.

There is more to know about these points, and an honest report says it. The authors drew a smooth curve through their readings by hand and took the pressures of this table from the curve. So the points dance less than real readings would, and each ± is too small. The 331.3 mmHg at the start is not a reading either. They computed it from the pressure at the end. If it is wrong by 1 mmHg, the curve gives 0.0922 or 0.0905 in place of 0.0914. This one number moves the constant more than all the scatter of the points. A free end gives $0.0923 \pm 0.0003$, with an end of $330.2 \pm 0.3$ mmHg.

What would you write into your notebook? We would write $k = 0.091 \pm 0.001$ per minute at 55 °C, with one sentence on the end pressure. P4 tells the rest of this story (@ex:hon-four-ways).

## Six questions to a fit {#sec:cur-six-questions}

You will read many more fits than you make. Most of them stand in papers and reports, as a number with a ± and a curve with some points. These six questions fit on a card.

1. Which model, and how many free numbers?
2. Where did the walk start, and did other starts end at the same place?
3. What is left over: a mess or a shape?
4. How large is the typical miss, and how exact is a reading?
5. Which numbers were held fixed, and which are tied to each other?
6. What does the ± contain: the points of one run, or many runs?

::: check chk:a-cup-for-an-hour
1. The program in the lab chose a room of 26.2 °C. Why is this no reason to buy a new thermometer?
2. In the first five minutes you read each half minute, and later each two minutes. Why not each two minutes from the start?
3. For run 26 the ± of the line of logarithms and the ± of the curve do not overlap. Give one reason.
4. A report says: "$k = 0.0914 \pm 0.0002$ per minute, $r^2 = 0.99997$." Which of the six questions have no answer yet?
:::
