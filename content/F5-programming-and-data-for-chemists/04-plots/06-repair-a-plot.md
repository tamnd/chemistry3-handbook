---
title: Repair a plot
---

A plot lay in a drawer. Nobody knows who made it. The data behind it are good, they are open, and you have them. Can you save it?

## The plot from the drawer {#sec:plt-drawer}

**Not yet tested by a person.** A program has done the steps on the computer, line by line. The distances for the ruler were computed. No person has searched the plot for faults or drawn the new one on paper for us.

**The question.** How many faults do you find in five minutes, before you read on?

::: figure fig:plt-bad {fig=f5-04-bad-plot-from-the-drawer width=1}
The plot from the drawer. We made it for this book, with faults that you have met in this chapter. The little lines at the curve are invented.
:::

What it should show is a slow and great thing. People collect air in glass flasks on Mauna Loa, a mountain in Hawaii, twice a month since 1991. A laboratory measures how much oxygen there is for each nitrogen [@scripps2026]. When coal, oil and gas burn, they take oxygen, and so there is a little less each year. The unit is *per meg*. −100 per meg means that 100 of each million molecules of oxygen are gone, compared with a tank of air from the 1980s.

Write down your guess before you begin: ______ faults.

:::: lab lab:plt-repair-a-plot (The oxygen of thirty-five years) {kind=data data=scripps-o2-mlo}

1. Take five minutes and a pencil. Write each fault of @fig:plt-bad on a line of its own: what is wrong, and what a person will wrongly believe because of it.
2. Write down the words for both axes, with the unit.
3. Choose the window. Which years, and which numbers? Is there a reason for a zero?
4. Choose the ticks with @alg:plt-ticks, at most 8 for each axis.

**With a computer.**

5. Open `examples/F5/cmd/04-oxygen/main.go` and find these lines. Compare them with your own choice, and put yours in.

```go file=examples/F5/cmd/04-oxygen/main.go region=plot
p := plot.Plot{
    X: years, Y: oxygen,
    XWords: "year", YWords: "change of O₂/N₂, in per meg",
    Left: 1990, Right: 2026, Bottom: -900, Top: 0,
}
```

6. Run the program from the folder `examples`, and open the new file `oxygen.svg` with a browser: `go run ./F5/cmd/04-oxygen ../data/P2/scripps-o2-mlo/extract/yearly.csv > oxygen.svg`.

**On paper, with a ruler.**

5. Take a sheet with squares. Draw the axis of the years 18 cm long, from 1990 to 2026, so that 1 cm is two years. Draw the other axis 18 cm high, from 0 at the top to −900 at the bottom, so that 1 cm is 50 per meg.
6. Put in the eleven points of the table. Compute the first two places yourself with @eq:plt-scale, before you look at the last two columns.

::::

| Year | Oxygen in per meg | From the left, in cm | Below the zero, in cm |
| --: | --: | --: | --: |
| 1994 | −150.7 | 2.0 | 3.0 |
| 1997 | −207.3 | 3.5 | 4.1 |
| 2000 | −252.7 | 5.0 | 5.1 |
| 2003 | −317.3 | 6.5 | 6.3 |
| 2006 | −377.1 | 8.0 | 7.5 |
| 2009 | −438.9 | 9.5 | 8.8 |
| 2012 | −510.7 | 11.0 | 10.2 |
| 2015 | −579.9 | 12.5 | 11.6 |
| 2018 | −668.6 | 14.0 | 13.4 |
| 2021 | −736.0 | 15.5 | 14.7 |
| 2024 | −817.1 | 17.0 | 16.3 |

**What you should find.** We put seven faults into the plot, and @fig:plt-seven has them. If you found an eighth one, all the better.

::: figure fig:plt-seven {fig=f5-04-lab-seven-faults width=1}
The seven faults, what each of them does to the eye, and the repair.
:::

The worst ones are the second and the seventh. Because the axis runs upside down, a loss looks like a gain. And who would guess that fourteen years were left out? Here is the plot after the repair:

::: figure fig:plt-repaired {fig=f5-04-repaired-plot width=1}
The yearly means of all 35 years from 1991 to 2025 at Mauna Loa [@scripps2026]. The source gives no uncertainty for them. In 1991, 1992 and 2023 there are only 7, 9 and 8 months with a measurement, and the source filled the gaps with a smooth curve.
:::

The oxygen falls in each of these years, and it falls faster now than at the beginning. You could not see either in the first plot. Look also at what the caption says. The plot has no little lines, because the source gives no uncertainty, and we do not invent one. And three points rest on fewer months than the others. A caption is the place for what a point cannot show.

**It did not work?** If the program says that a point lies outside the window, it is doing its work: your window leaves out data. Make it wider, or say in the caption what you left out and why. If the browser shows nothing, open `oxygen.svg` as a text. Does the file begin with `<svg`? If it is empty, the program has printed a message on the screen instead. On paper the points should lie on a line that bends a little downwards. If one of them jumps out, compute its place again.

**Change one thing.** Set `Left` to 2005, as in the bad plot, and run the program. It refuses, and names the first point that would be lost: `point 1, x = 1991 and y = -108.5, lies outside the window`. Now think of the program that made the plot in the drawer. What did it say?

## Who has read it? {#sec:plt-second-person}

You made a plot, and you know what it should say. This is why you are the wrong person to judge it. You see what you meant.

Give it to somebody without a word of explanation. Ask three questions: "What do you see? What is on the axes? What are the little lines?" Do not help. Where your friend stops, the plot has a hole. This test costs two minutes, and no program can do it for you.
