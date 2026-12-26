---
title: One line that you type
---

In 2023 three people in Liège wrote a paper with a friendly message: you do not need the first seconds of a reaction to measure an enzyme. One reading in the middle of the run is enough, if you use the right law [@frere2023]. They showed it with 18 runs of their own, and they put all 18 on the web. So we do not have to believe them. We can make their figure again.

## The figure that we want {#sec:onc-paper}

The enzyme opens a yellow dye, and the solution turns red. You know the runs from @sec:cur-eighteen-runs, and the law from P4. The authors take from each run only what has happened after 48.9 seconds. Then they draw this one number in three ways.

::: figure fig:onc-paper {fig=f5-13-figure-of-the-paper width=1}
The three plots of the paper, made again from the open readings. A: the mean rate against the dye at the start. B: the same numbers on a straight line. C: the law of the whole run. Each dot is one run. Data: Frère, Verlaine and Matagne 2023 [@frere2023].
:::

Look at plot A in @fig:onc-paper. If you read $K_\mathrm{M}$ from the bent curve, as people do with first rates, you get 49 µmol/L. This is too much, because a mean over 49 seconds is not a first rate. Half of the dye was gone by then in the smallest runs. In plot C the law of the whole run is used, and from the same 18 dots come 29 µmol/L. That is the message of the paper in two numbers.

We want more. The authors measured each run for a minute or longer, two readings in each second, and used only a few of them. Our program fits the law to all the readings that we have.

::: figure fig:onc-eighteen {fig=f5-13-eighteen-runs width=1}
All 18 runs and one pair of constants. The dots are readings, each second one is drawn. The curves are the law of the whole run with $K_\mathrm{M} = 30.2$ µmol/L and $V = 33.0$ µmol/L in a minute. Data: Frère, Verlaine and Matagne 2023 [@frere2023].
:::

## One dot by hand {#sec:onc-one-dot}

Before a program makes 18 dots, make one with a pencil. Take run 403. Three lines of the files are enough.

- After all the dye had reacted, the absorbance was 0.427. The first reading was 0.0970. One micromole of reacted dye in a litre changes the absorbance by 0.015. So the dye at the start was $(0.427 - 0.0970)/0.015 = 22.00$ µmol/L.
- At 48 seconds the absorbance was 0.2387, and at 51 seconds 0.2460. We need it at 48.9 seconds, three tenths of the way: $0.2387 + 0.3 \times 0.0073 = 0.2409$. So $(0.427 - 0.2409)/0.015 = 12.41$ µmol/L of the dye were left.
- In 48.9 seconds, which are 0.815 minutes, 9.59 µmol/L have reacted. The mean rate is $9.59/0.815 = 11.77$ µmol/L in a minute.
- For plot C we also need $\ln(22.00/12.41)/0.815 = 0.703$ per minute.

That is the whole computation of the paper for one run. The rest is seventeen times the same, two lines through dots, and patience. A program has patience.

```go file=examples/F5/rebuild/runs.go region=read
for i, name := range ends[0] {
    run := Run{Name: name}
    for j, owner := range readings[0] {
        if owner != name {
            continue
        }
        dye := (ends[1][i] - readings[2][j]) / perMicromole
        if len(run.Dye) == 0 {
            run.Start, run.Line = dye, j+2 // line 1 has the names
        }
        run.Times = append(run.Times, readings[1][j])
        run.Dye = append(run.Dye, dye)
    }
    runs = append(runs, run)
}
```

For each run it goes through all readings and keeps those with the right name. `ends` has the names and the last absorbances, `readings` has the names, the times and the absorbances. The first reading of a run is also its start. And there is one word more than the computation needs: `run.Line` keeps the line of the file. Why? Because somebody will put a finger on a dot and ask: where is this from?

::: figure fig:onc-follow {fig=f5-13-follow-one-point width=1 interactive=follow-one-point}
The way back from one dot: the plot, the line in our table, the reading, and its line in the file. On the site you choose the dot. Data: Frère, Verlaine and Matagne 2023 [@frere2023].
:::

The program writes a small table beside its plots, `rates.csv`. It has a line for each dot, and the second number in it is a line of `readings.csv`: there stands the last reading before the 48.9 seconds. For run 403 it says `403,179,22.00,11.77,0.703`. That is the provenance of a dot, in three signs. No figure of a paper that you have seen had this, and it costs nothing.

## Six steps in a row {#sec:onc-chain}

You have written all the parts. They are in the packages of Chapters 3, 4 and 5, with their tests. What is missing is the row.

::: figure fig:onc-chain {fig=f5-13-chain-of-programs width=1}
Six steps, and one command over all of them. Grey is what was measured, blue is a program, and a broken frame is what a program made.
:::

::: algorithm alg:onc-rebuild (One command)
1. Compare the raw files with their checksums. If one does not fit, stop.
2. Delete everything that a program made.
3. Read, compute and draw, always in the same order and with the same seed.
4. Write all results into one folder, and into no other place.
5. Compare the results with their checksums, and say in one sentence how it went.
:::

Step 2 is the one that hurts. Why delete the results, if the program writes over them anyway? Because of the files that it does *not* write over. Last month a plot had the name `hanes.svg`. Today it is called `straight.svg`, and the old one still lies there, with the old constants. In a year somebody takes it for a result. But delete only what stands on your list, name by name. A program that empties a whole folder will one day be given the wrong folder.

```go file=examples/F5/rebuild/write.go region=clear
// Made has the names of all files that this program makes. Each of them can be made again.
var Made = []string{"rates.csv", "rate.svg", "straight.svg", "whole.svg", "table.txt"}

// Clear deletes the files of Made in this folder, and no other file.
func Clear(folder string) error {
    if err := os.MkdirAll(folder, 0o755); err != nil {
        return err
    }
    for _, name := range Made {
        err := os.Remove(folder + "/" + name)
        if err != nil && !errors.Is(err, os.ErrNotExist) {
            return err
        }
    }
    return nil
}
```

`MkdirAll` makes the folder, if it is not there yet. `os.Remove` deletes one file. If the file was not there, this is an error for Go and no trouble for us, so the program goes on.

Some things should be open for a change without a change of the program: where the data are, where the results go, the seed. They are given in the command, each with a name and a minus sign in front. Such a name is called a flag.

```go file=examples/F5/cmd/13-rebuild/main.go region=flags
data := flag.String("data", "../data/P4/frere-enzyme", "the folder with what was measured")
made := flag.String("made", "made", "the folder for what this program makes")
seed := flag.Int("seed", 1921, "the first number of the die")
skip := flag.Int("skip", 0, "how many readings to leave out at the start of each run")
flag.Parse()
```

Each line has the name, the value that holds when you say nothing, and a sentence for people. If you type `-h` as the only word after the command, the program prints these sentences. `flag.Parse` reads what was typed. There is one thing to learn here: `data` is not the text itself but the place where the text will stand. With a star in front, `*data`, you get what stands there.

Now the row.

```go file=examples/F5/cmd/13-rebuild/main.go region=steps
stop(rebuild.Compare(*data, *data+"/SHA256SUMS", "extract/readings.csv", "extract/runs.csv"))
stop(rebuild.Clear(*made))
runs, err := rebuild.Read(*data+"/extract", *skip)
stop(err)
rates, err := rebuild.Rates(runs, 48.9)
stop(err)
uK, uV, err := rebuild.Bags(runs, *seed, 300)
stop(err)
constants, err := rebuild.Constants(runs, rates, uK, uV)
stop(err)
stop(rebuild.Write(*made, rates, constants))
fmt.Print(constants)
stop(rebuild.Compare(*made, "F5/data/13-made.txt", rebuild.Made...))
fmt.Println("5 files made, and all have the checksums of the book")
```

::: figure fig:onc-command {fig=f5-13-the-one-command width=1}
The same lines with a word for each: what goes in, what comes out, and where the program stops if something is wrong.
:::

Read it aloud. Compare, clear, read, rates, bags, constants, write, compare. Behind each word is a function with a test. `stop` does nothing if there is no error. If there is one, it prints the message and ends the program at once, so nothing is built on a broken step.

This is a program of a page, and it holds a paper.

## What came out {#sec:onc-came-out}

::: example ex:onc-frere (Figure 2 of a paper of 2023)
You are in the folder `examples`. You type one line, wait a few seconds, and read:

```text
$ go run ./F5/cmd/13-rebuild
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.7 +- 3.6    paper 49 +- 2.7
                       V       37.7 +- 1.5    paper 37 +- 1.3
law after 48.9 s       K_M     29.1 +- 2.0    paper 29 +- 4
                       V       32.3 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     30.2 +- 2.3    paper 31 +- 3
                       V       33.0 +- 1.4    paper 33.2 +- 1.4
                       k_cat    918 +- 39     paper 920 +- 40
5 files made, and all have the checksums of the book
```

The first block is plot A, the second is plot C, and the third uses all readings of all runs. The ± of the third block comes from 300 bags of whole runs (@alg:cur-bootstrap). The turnover is $V$ divided by the enzyme: $33.0/60/0.0006 = 917$. The program divides before it rounds and gets 918.
:::

::: figure fig:onc-ours {fig=f5-13-ours-and-theirs width=1}
The constants of the paper and ours, with their bars. The bars of each pair lie over each other. Data: Frère, Verlaine and Matagne 2023 [@frere2023], and our own fits.
:::

It is a good feeling when somebody else's number comes out of your own machine. Look at @fig:onc-ours, and then be careful with the feeling. The two dots of a pair are close because the same readings lie under both. This is no second measurement. It says that the way from the readings to the constants is as the paper tells it.

And why are they not the same? 48.7 is not 49, and 29.1 with ± 2.0 is not 29 with ± 4. We did three things in another way.

::: figure fig:onc-differently {fig=f5-13-what-we-did-differently width=1}
Three places where our way is not the way of the paper, and how far each of them moves $K_\mathrm{M}$ of plot A.
:::

1. *Five dots or eighteen.* In the figure of the paper the runs with the same amount of dye are one dot, at the amount that was planned: 11.1, 22.1, 35, 52.2 and 64 µmol/L. We draw each run by itself, at the amount that the last reading gives. If you put their five dots into our fit, you get 47.7.
2. *A reading or a line between two.* The authors have two readings in a second. This book keeps each sixth one, so we draw a line from 48 to 51 seconds. If you take the reading at 48 seconds for all runs, you get 48.3, and with the one at 51 seconds 49.7.
3. *What stands behind the ±.* Ours comes from the scatter of the dots, or from the bags. The text of the paper does not say how its own was made, or we did not find it. So nobody can say if 2.7 and 3.6 disagree.

All three are small. They are inside the bars, and none is a mistake. But if you did not know them, you would sit for an evening before the 48.7 and look for a bug that is not there.

## What the machine noticed {#sec:onc-noticed}

Look again at plot C. When we laid our plot beside the printed one, the lines looked the same, and the numbers under them did not. Ours go from 0.38 to 0.93, and their means from 0.40 to 0.86. In the paper the five dots are at 0.32, 0.35, 0.46, 0.58 and 0.70. We read them from the picture with a program. What has happened?

Divide the numbers for the five dots by each other. With their amounts our program finds 0.397, 0.431, 0.565, 0.724 and 0.861. The printed ones are 0.80 to 0.81 of ours. And 48.9 seconds are 0.815 minutes. So it looks as if the logarithm in the printed figure was not yet divided by the time. Also the words on the two axes stand the other way round, while the sentence below the figure has them right.

Does this change a result? No. The line in the picture has a slope of 36.4. With the time it is $36.4 \times 0.815 = 29.6$, and this fits to the 29 in the text. The authors computed the right constant, and somewhere on the way to the picture two small things slipped. We have not asked them, so take it as what we see and not as what they say.

Could it have happened to you? It happens to everybody who draws a figure late in the evening. That is why a figure should come out of the same program that computes the constant. And you can see here what open data are good for. The authors gave away what they had measured, so a stranger can find a slip in a label, and at the same time be sure that the result is safe. Without the data you could only have wondered.

## Break it {#sec:onc-break-it}

A program that only ever says "all is well" may be blind. So we break it, three times.

*Another seed.* The die begins at another place, so the bags are others. The results go into a folder of their own, so that ours stay as they are.

```text
$ go run ./F5/cmd/13-rebuild -seed 7 -made made/seed7
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.7 +- 3.6    paper 49 +- 2.7
                       V       37.7 +- 1.5    paper 37 +- 1.3
law after 48.9 s       K_M     29.1 +- 2.0    paper 29 +- 4
                       V       32.3 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     30.2 +- 2.2    paper 31 +- 3
                       V       33.0 +- 1.4    paper 33.2 +- 1.4
                       k_cat    918 +- 39     paper 920 +- 40
made/seed7/table.txt: its checksum begins with 36620501, and this is not in F5/data/13-made.txt; is it another version?
```

Search for the change. It is one digit: 2.3 has become 2.2. All constants are the same, because the die has nothing to do with them, and an uncertainty from 300 bags is itself a little uncertain. The four other files passed the comparison. The table did not, and the program says so. This is what a seed is for: not to make the number better, but to make it the same.

*One digit in the readings.* You have seen this in @sec:onc-list. The program stops before the first step.

*Another choice.* Leave out the first reading of each run, with the clock set back.

```text
$ go run ./F5/cmd/13-rebuild -skip 1 -made made/skip1
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.4 +- 3.6    paper 49 +- 2.7
                       V       37.5 +- 1.6    paper 37 +- 1.3
law after 48.9 s       K_M     28.6 +- 1.9    paper 29 +- 4
                       V       32.0 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     29.8 +- 2.3    paper 31 +- 3
                       V       32.8 +- 1.4    paper 33.2 +- 1.4
                       k_cat    911 +- 40     paper 920 +- 40
made/skip1/rates.csv: its checksum begins with d3d10791, and this is not in F5/data/13-made.txt; is it another version?
```

With this choice four of the five files come out different, since each run now starts at another reading. The program stops at the first one that it finds. It does not say that your choice is bad. It says that this is not the table of the book, and it leaves the thinking to you.

## The same, or true? {#sec:onc-same-or-true}

One word needs a warning. People say a result is *reproducible*, and they mean different things. In F3 it has a number: other hands, other laboratories, the same method, and how far the results scatter (@def:man-reproducibility). Here it is much less. The same files, the same command, the same output. In this chapter we say *rebuild* for it. A rebuild needs an evening and no enzyme.

::: misconception mis:onc-rebuilt-is-true (Everybody can rebuild it, so it is right)
*The idea:* The command runs on each computer, and all checksums fit. So the result is right.

*What is true:* A wrong analysis can be rebuilt perfectly. If the factor 0.015 were wrong, each stranger would get the same wrong turnover, with a green sentence at the end. The program of @sec:onc-find-the-day that printed 838 did so faithfully each time. What a rebuild gives you is not the truth but a chance to look for it: everybody can now see the 0.015 and ask where it comes from.
:::

So a rebuild is the first rung of a ladder. Above it somebody takes the same readings and analyses them in his own way. Still higher somebody mixes the enzyme again. On each rung you learn something that the one below could not tell you. But without the first rung you never know what you disagree about.

::: figure fig:onc-check-chain {fig=f5-13-check-chain width=1}
For the check: another chain, for a melting curve. Each arrow means that the file on the right is made from the ones on the left. It is invented.
:::

::: check chk:one-line-that-you-type
1. Look at @fig:onc-check-chain. The label on an axis of the plot is wrong, and you mend the program that draws. Which files must be made again? And if you change the baseline?
2. Compute the dot of run 403 for plot B: the start divided by the rate. What is its unit?
3. Somebody says: "Deleting the results first is a waste. I only make again what has changed." Name one danger, and one case in which he is right.
4. Your rebuilt constant is 30.2, and the paper has 31. Is something wrong? Which number do you need before you answer?
:::

It runs, on this computer. You know already what that is worth.
