---
title: Tables
---

These pages are for the moment when the book lies beside the keyboard and you have forgotten one thing.

## One page of Go {#sec:f5-one-page-of-go}

More than these words you do not need for the volume. @fig:f5-one-page-of-go shows them as you type them.

::: figure fig:f5-one-page-of-go {fig=f5-00-one-page-of-go width=1}
What you write, and what it does. The number on the right is the chapter in which it comes first.
:::

| Ch. | New words of the language |
| :-- | :---------------------------------------------------------------------- |
| 1 | `package`, `import`, `func main`, `fmt.Println`; the kinds `int`, `float64`, `string`, `rune`, `byte`; `for`, `if`, `switch`; a function with two results; a slice and `append`; a map; `error` |
| 2 | a test and its `t`; a table of cases; `struct`; the package `math` |
| 3 | `os.Open`, `os.Args`, `bufio.Scanner`; `strings.Split`, `Fields`, `TrimSpace`; `strconv.ParseFloat`; `math.NaN`; a method |
| 4 | a writer and `fmt.Fprintf`; a function that gives a function |
| 5 | a function that you hand to another function |
| 7 | `complex128`, a number with two parts |
| 8 | a slice of slices, for a table |
| 10 | `math/rand/v2` with a seed that you can write down |
| 11 | a pointer, for "the same molecule and not a copy"; a function that calls itself |
| 12 | `net/http`, `encoding/json`, `time.Sleep` |
| 13 | `crypto/sha256`; a flag behind the name of the program |

Chapters 6 and 9 bring no new word.

## Commands that you type {#sec:f5-commands}

Stand in the folder `examples`. The first column works on all three kinds of computer, as far as the pages of Go say.

| You type | What happens |
| :--------------------------- | :------------------------------------------------- |
| `go version` | the version of your Go; if this fails, nothing else will work |
| `go run ./F5/cmd/01-water` | makes the program in this folder and starts it |
| `go test ./F5/formula` | runs the tests of one folder; `ok` means that no lamp is red |
| `go test ./F5/...` | runs the tests of all folders of the volume; the first time takes minutes |
| `gofmt -l .` | names the files whose spaces and lines are not in the usual form; `gofmt -w` puts them in order |
| Ctrl and C | stops a program that does not end |

## Which wrong number looks right? {#sec:f5-wrong-numbers}

One line from each chapter. The program runs, no message comes, and the number is wrong. The last column is the habit that finds it. If you copy one table from this book, copy this one.

| Ch. | The number that looked right | What was wrong | What catches it |
| :-- | :------------------------- | :------------------------- | :------------------------------- |
| 1 | water has 17.007 g/mol | the 2 of the hydrogen was forgotten | one case by hand (@sec:hlo-break-it) |
| 2 | six tests, and all are green | a 9 was no digit any more | a test at each edge (@sec:tst-survivor) |
| 3 | the mean is 0.40, not 0.50 | an empty field was read as zero | a gap is `NaN`, never 0 (@sec:fil-empty) |
| 4 | the bar is 1.4 times as long, for 102 and 100 | the axis began at 95 | a bar begins at zero (@law:plt-bar-from-zero) |
| 5 | a wave, fitted without a warning | the fit sat in the wrong valley | start at ten places (@sec:cur-ten-starts) |
| 6 | an area of 390.8, not 300.8 mV s | the floor was level, and the true one climbed | draw the floor into the plot (@sec:pks-slope) |
| 7 | a line at 1601 per centimetre | it was the line at 2350, read too seldom | read once more with a finer step (@sec:fou-step) |
| 8 | 0.005567 of A is left, 13 percent too much | the tolerance was too kind | run again with a smaller one (@sec:mny-tolerance) |
| 9 | 3.4 percent of the calcium has a partner, not 7.8 | one constant in a table | a second table (@sec:eqc-two-tables) |
| 10 | half of 30 copies is 15 | one cell is one throw of the dice | a thousand cells and their spread (@sec:rnd-many-cells) |
| 11 | sodium benzoate has no ring | two pieces were counted as one | count the pieces (@sec:gph-two-pieces) |
| 12 | nonane boils at 432.8 K, not 423.8 | two digits changed places | look at its neighbours (@sec:dbs-outlier) |
| 13 | a turnover of 838, not 918 per second | a small change on a Wednesday | a history, and one test at each look (@sec:onc-find-the-day) |

Look down the last column. Nowhere does it say "be careful". Care gets tired in the evening, and a second way to the same number does not.

## Masses of the volume {#sec:f5-masses}

In g/mol, from the short values of the standard atomic weights [@ciaaw2026]. The parser of Chapter 1 gives the sums, and you can use them to test your own.

| Formula | $M$ in g/mol | What it tests |
| :------------------- | ------------: | :--------------------------------- |
| $\ce{H2O}$ | 18.015 | the first program |
| $\ce{NaCl}$ | 58.44 | a symbol with two letters |
| $\ce{C12H22O11}$ | 342.297 | a number with two digits |
| $\ce{CH3COOH}$ | 60.052 | the same element more than once |
| $\ce{Ca(OH)2}$ | 74.092 | a bracket |
| $\ce{Al2(SO4)3}$ | 342.132 | a number inside a bracket |
| $\ce{CuSO4.5H2O}$ | 249.677 | a dot, with a number before the group |
| $\ce{KAl(SO4)2.12H2O}$ | 474.372 | everything at once |

## The numbers of a bell {#sec:f5-bell}

For a peak of Gauss with the height $h$ and the width $\sigma$ (@sec:pks-limits). Its area is 2.5066 $h\sigma$, and its width at half height is 2.3548 $\sigma$. The last column is for a floor that is drawn straight from foot to foot: it cuts off a little at the bottom too.

| Limits | Part of the area inside, true floor | With a floor from foot to foot |
| :----------- | -----------------: | -----------------: |
| ±2 $\sigma$ | 95.4 percent | 73.9 percent |
| ±2.5 $\sigma$ | 98.8 percent | 90.0 percent |
| ±3 $\sigma$ | 99.7 percent | 97.1 percent |

## If you must do it in Python {#sec:f5-python}

Many laboratories work in Python. The ideas of this book do not care about the language, and the first program looks like this:

```text
name = "H2O"
hydrogen = 1.008
oxygen = 15.999
mass = 2*hydrogen + oxygen
print(name, mass, "g/mol")
```

It prints `H2O 18.015 g/mol`, the same as ours. We ran it with Python 3.14.8, and also every other line of Python on this page. This is what changes, and where it bites:

| | Go | Python |
| :---------------- | :------------------------------ | :------------------------------ |
| the kind of a box | fixed; two kinds do not mix | not written; a box may get another kind later |
| seven by two | `7/2` is 3, `7.0/2` is 3.5 | `7/2` is 3.5, and `7//2` is 3 |
| minus seven by two | `-7/2` is −3 | `-7//2` is −4 |
| the rest of −7 by 10 | `-7%10` is −7 | `-7 % 10` is 3 |
| 2.5 to a whole number | `math.Round(2.5)` is 3 | `round(2.5)` is 2 |
| a key that is not in the map | gives 0; the second result says so | the program stops with `KeyError` |
| the dot of copper sulfate | `len` counts 11 bytes | `len` counts 10 characters |
| a number that is too large for an `int` | turns negative, without a word | grows as long as it must |
| what belongs to a loop | stands between `{` and `}` | stands further to the right |
| a wrong name | the compiler finds it before anything runs | is found when the line is reached, perhaps after an hour |

Some things are the same in both, and so are their traps. A `float64` of Go is a `float` of Python, and $0.1 + 0.2$ is not equal to 0.3 in either of them. For `near` of Chapter 2 there is `math.isclose`. A slice of Go is a list of Python, and in both a second name for it is no copy: change `y[0]`, and `x[0]` has changed too.

The last line of the table is the reason for our choice. In Python a slip of the finger can wait in a line that is seldom used. So the tests of Chapter 2 are worth even more there. And a beginner in Python soon meets large packages that fit a curve or integrate a peak in one line. Use them, for they are good. After this book you know what to ask them: where did you start, which floor did you draw, how large is your step?
