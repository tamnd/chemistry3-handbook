---
title: A real record
---

In Aachen a group followed how a sugar with nitrogen loses water and turns into a ring, a furan. For each sample they ran a chromatogram, and in 2023 they put all files on an open server [@fischer2023]. To know how much a peak means they also ran solutions of the furan with a known concentration. Four of these records and one blank are in the folder `data/F5/liquid-chromatogram`. The blank is not pure solvent. It holds the sugar, 1 mg/mL, and no furan.

You know the four concentrations. So you can do what is hardly ever possible: you can test a floor against the truth.

## One peak, three floors {#sec:pks-real-floors}

:::: lab lab:pks-real-record (Three floors on a real record) {kind=data data=F5/liquid-chromatogram}

*The question.* Which floor makes the area follow the concentration?

*The file.* Two columns, the time in minutes and the signal. There are 1408 readings, one every 0.64 s. The file names no unit for the signal, so we call it *counts*, and an area has the unit counts times minutes. For all four standards the peak of the furan comes at 4.93 min. Before it, from 2.2 min on, the solvent gives a signal that is far too large for the detector, and its tail is still there at 5 min (@fig:pks-without-sample).

*Before you compute.* Decide on the limits, with the picture before you: 4.7 and 5.2 min. Which of the three floors will be good, a straight line from foot to foot, a level floor at the right foot, or zero? Write down your guess.

1. Run the program for each of the four files.
2. Divide each area by the concentration in the name of the file, 1.00, 0.50, 0.25 or 0.10 mg/mL.
3. For the right floor all four quotients must be the same. Compare.
4. Run it for the blank. It prints the three areas, and then it stops with a message: there is no peak whose foot it could find.
5. Move the right limit from 5.2 to 5.4 min and do it again. How much does each floor change?

::::

The program reads the file with the package of Chapter 3. The feet of the floor are means of five readings and not one reading.

```go file=examples/F5/cmd/06-record/main.go region=record
left, right := near(x, y, from), near(x, y, to) // means of 5 readings
straight := peaks.Line(from, left, to, right)
names := []string{"straight", "level", "zero"}
for i, floor := range []peaks.Floor{straight, peaks.Level(right), peaks.Level(0)} {
    area, err := peaks.Area(x, y, from, to, floor)
    if err != nil {
        return err
    }
    fmt.Printf("%-8s  area %7.0f\n", names[i], area)
}
```

`near` is left out here. It takes the mean of the five readings around a time. For the smallest standard you should see this:

```text
$ go run ./F5/cmd/06-record ../data/F5/liquid-chromatogram/extract/standard-0.10.csv 4.7 5.2
straight  area   11699
level     area   12902
zero      area   18530
top at 4.93 min, height 117340, asymmetry 1.46
```

One peak, three areas, and the largest is 58 percent above the smallest.

::: figure fig:pks-real-three-floors {fig=f5-06-real-three-floors width=1}
The furan at 0.10 mg/mL, with the three floors. Below, the area divided by the concentration, for all four standards. Data: Fischer and others 2023 [@fischer2023].
:::

## What the four standards say {#sec:pks-real-answer}

| Concentration in mg/mL | straight | level | zero | blank taken off |
| ---- | ---- | ---- | ---- | ---- |
| 1.00 | 124 400 | 125 100 | 131 600 | 124 900 |
| 0.50 | 119 000 | 121 100 | 133 100 | 119 600 |
| 0.25 | 116 700 | 121 200 | 144 800 | 117 900 |
| 0.10 | 117 000 | 129 000 | 185 300 | 117 900 |

These are the areas divided by the concentration, in counts min per mg/mL. For the last column we took the area of the blank with the floor at zero, 6743, away from the area of the sample with the floor at zero.

With the floor at zero the weakest solution seems to give about 40 percent more than the strongest one for each milligram. This is the tail of the solvent. It is nearly the same in each run, about 6700 counts min, and it weighs more when the peak is small. With the straight floor the four numbers lie within about 4 percent of their mean, 119 300. The blank gives nearly the same.

So we have two fair floors that come from different ideas, and they differ by 0.4 to 1 percent. This is a number that you can write beside the area. The straight floor is good here, although it was so bad in the opening. The tail of the solvent is long, and over half a minute it is almost straight. A floor is not good or bad by its kind. It is good or bad *here*.

The strongest solution still gives 4 to 7 percent more than the others. Both fair floors say so, and so it is not the floor. It may be the weighing, the diluting or the detector. The record cannot tell which, and we do not know. For the use of such a line see @sec:cal-read-down.

One more thing. The authors did it in another way. They fitted a bell with a tail to the peak, at another colour of the light. Their method and ours need not give the same areas, and we did not compare them.

**Without a computer.** Take every fourth reading of the weakest standard:

| min | 4.693 | 4.736 | 4.779 | 4.821 | 4.864 | 4.907 | 4.949 |
| -- | -- | -- | -- | -- | -- | -- | -- |
| counts | 16 259 | 15 636 | 15 074 | 15 350 | 32 979 | 106 555 | 120 515 |

| min | 4.992 | 5.035 | 5.077 | 5.120 | 5.163 | 5.205 |
| -- | -- | -- | -- | -- | -- | -- |
| counts | 55 479 | 23 823 | 15 065 | 12 456 | 11 698 | 11 065 |

The step is 0.0427 min. Add the strips above zero, and then take away the floor, one large strip from 16 259 to 11 065. You should come to 18 700 and 11 700. A quarter of the readings gives the same area.

**Change one thing.** Take the limits 4.8 and 5.05 min, where the peak seems to end if you look at the whole record on one screen. The straight floor gives 10 451 now, 11 percent less, for the feet stand on the peak (@sec:pks-foot).
