---
title: A spectrum in 53 characters
---

The run of the enzyme came as a table that a person can read. Many spectra come in another dress. Open such a file and you find a few lines with names, and then something like this:

```text
599.860@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P
```

It is no secret writing, and nothing is broken. It is a piece of a spectrum with 53 readings. At the end of this section you can read it with a pencil.

## A file that says what it is {#sec:fil-jcamp}

In the 1980s each maker of instruments had files of his own. A spectrum from one laboratory could not be opened in the next one. In 1988 McDonald and Wilks described a form that any program can read and any person can look at, with nothing in it but plain characters [@mcdonald1988]. It is called **JCAMP-DX**, after the committee behind it, and many programs of instruments can write it to this day.

The first part of such a file is a list of names. Each begins with two signs `##` and ends with `=`, and what stands behind it is the value.

::: figure fig:fil-jcamp-head {fig=f5-03-jcamp-head width=1}
A small file in the form JCAMP-DX. The numbers are the test example of the standard. Title, owner and the unit of x are ours.
:::

Some names are for the person: title, origin, owner. Others are for the program, and they are the ones that matter now. `XUNITS` and `YUNITS` say the units. `FIRSTX`, `LASTX` and `NPOINTS` say where the readings begin, where they end and how many there are. So nobody has to write 53 places x into the file. They have equal steps, and you can compute each one. The posts of the fence come back from @eq:fil-lines:
$$ \Delta x = \frac{x_\text{last} - x_\text{first}}{N - 1} = \frac{\qty{700.158}{} - \qty{599.860}{}}{52} = \qty{1.92881}{}. $$ {#eq:fil-step-x}

And `YFACTOR` is a number by which each y must be multiplied. The file has only whole numbers, because they are short. Here the factor is 0.001, so the whole number 128 means an absorbance of 0.128. Forget the factor, and your spectrum is a thousand times too high. It will still have the right shape, and that is why this fault is so easy to miss.

## Three ways to save a sign {#sec:fil-packing}

Now the packed line. The numbers in it begin with 0, 0, 0, 0, 2, 4, 4, 4, 7, 5, 4, 4, 5. Written with a blank between them, all 53 take 139 characters. The packing uses three ideas.

1. **No blank.** The first digit of a number is written as a letter, and the letter says at the same time "here a new number begins". `A` is a 1, `B` a 2 and so on up to `I` for 9, and `@` is a 0. So `A02` is 102. Small letters are negative: `a02` is −102.
2. **Steps in place of values.** In a spectrum one reading is close to the next one. So write only the step from one to the next. Its first digit has another set of letters: `J` to `R` for 1 to 9, `j` to `r` for −1 to −9, and `%` for 0. So `K5` means "25 more than before".
3. **Count what repeats.** If the same step comes again and again, write it once and then how often. `S` is 1, `T` is 2, up to `Z` for 8, and `s` is 9. The first time counts as well: `T` means "twice in all", so *one* more.

::: figure fig:fil-packed-line {fig=f5-03-packed-line width=1}
The signs of a packed line. The first sign of a piece says what the piece is, and digits behind it belong to the same number.
:::

::: example ex:fil-unpack (A short line by hand)
Read `A02K5J2%j1TL`.

First cut it into pieces. A piece begins at each sign that is no digit: `A02`, `K5`, `J2`, `%`, `j1`, `T`, `L`. Then go through them:

| Piece | It says | Reading |
| ---- | ---- | ---- |
| `A02` | the value 102 | 102 |
| `K5` | a step of +25 | 127 |
| `J2` | a step of +12 | 139 |
| `%` | a step of 0 | 139 |
| `j1` | a step of −11 | 128 |
| `T` | the last step, twice in all | 117 |
| `L` | a step of +3 | 120 |

Seven readings came from twelve characters. The trap is the `T`. If you make two more steps of −11, and not one, you get a reading too many, and all that follow are too low.
:::

::: figure fig:fil-unpack-by-hand {fig=f5-03-unpack-by-hand width=1 interactive=unpack-by-hand}
The line of @ex:fil-unpack, piece by piece. On the site you choose one of three lines and go through it.
:::

Do it once with a pencil before you look at the program. It is a small game with seven moves.

In Go the pieces are a slice, and each piece knows its text, its kind and its number. Then the program does what you did:

```go file=examples/F5/table/pack.go region=unpack
// Unpack gives the values of one packed line. The line begins behind the place x.
func Unpack(line string) ([]int, error) {
    pieces, err := Pieces(line)
    if err != nil {
        return nil, err
    }
    values, y, step := []int{}, 0, 0
    for _, p := range pieces {
        times := 1
        switch p.Kind {
        case "value":
            y, step = p.Number, 0
        case "step":
            step = p.Number
        case "count": // it counts the piece before it, which was made once already
            times = p.Number - 1
        }
        for range times {
            y = y + step
            values = append(values, y)
        }
    }
    return values, nil
}
```

The word `switch` chooses one of several cases. It is shorter than a chain of `if` and `else if`. The line `times = p.Number - 1` is our trap: one step was made already when the piece before was read. The loop `for range times` does something as many times as the number says, and it needs no counter.

## Why steps are short {#sec:fil-differences}

What is won by writing steps? Look at the spectrum. The readings go from 0 up to 128, so many of them need two or three digits. The steps go from −5 to 21, and nearly all of them need one.

::: figure fig:fil-differences-are-small {fig=f5-03-differences-are-small width=1}
Above the 53 readings, below the 52 steps between them, in the same units. A step needs fewer digits than a reading.
:::

::: derivation der:fil-differences (Nothing is lost, and the end is a check) {lean="none: a sum in which each term but two goes away"}
Call the readings $y_1, y_2, \dots, y_N$, and the steps $d_k = y_k - y_{k-1}$, for $k$ from 2 to $N$.

1. Take the first reading and add all steps up to the place $n$:
$$ y_1 + d_2 + d_3 + \dots + d_n = y_1 + (y_2 - y_1) + (y_3 - y_2) + \dots + (y_n - y_{n-1}). $$
2. Each reading in between comes twice, once with a plus and once with a minus. They go away, and only the last one stays:
$$ y_n = y_1 + \sum_{k=2}^{n} d_k. $$ {#eq:fil-sum-of-steps}

So the steps give back each reading. The numbers are whole, and nothing is rounded.

3. Now let one step be wrong by an amount $e$. By @eq:fil-sum-of-steps each reading from this place on is wrong by the same $e$, and so is the last one, $y_N$. If the file says at its end what $y_N$ must be, a wrong step is found.
:::

The spectrum begins with 0, and the sum of all its steps is 128. The last reading is 128. It fits.

::: figure fig:fil-size-of-four-forms {fig=f5-03-size-of-four-forms width=1}
The same 53 readings in four forms. Each idea of the packing makes the line shorter, and the last form has as many characters as there are readings.
:::

One character for each reading: that is luck. In a spectrum with wide hills and little noise the steps are small. With much noise, or with sharp lines, the steps are as long as the readings, and nothing is won. A problem at the end asks where the border lies.

## Read the whole file {#sec:fil-whole-spectrum}

Here is the file, as our program has it:

```go file=examples/F5/cmd/03-unpack/main.go region=standard
const standard = `##TITLE= the test example of the standard
##JCAMP-DX= 4.24
##DATA TYPE= INFRARED SPECTRUM
##ORIGIN= R. S. McDonald and P. A. Wilks, 1988
##OWNER= JCAMP
##XUNITS= 1/CM
##YUNITS= ABSORBANCE
##FIRSTX= 599.860
##LASTX= 700.158
##NPOINTS= 53
##FIRSTY= 0
##XFACTOR= 1.0
##YFACTOR= 0.001
##XYDATA= (X++(Y..Y))
599.860@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P
700.158A28
##END=
`
```

The line behind `XYDATA` tells the reader how the numbers are arranged: the first number of a line is an x, and then come readings y, as many as fit. The last line of data is `700.158A28`. It is a value and no step. We come to it in a moment.

The function `table.Read` looks at the first line. If it begins with `##TITLE=`, the file is a spectrum. The answer is a table as before, with the columns `x` and `y`:

```go file=examples/F5/cmd/03-unpack/main.go region=run
    t, err := table.Read(strings.NewReader(standard))
    stopIf(err)
    x, err := t.Column("x")
    stopIf(err)
    y, err := t.Column("y")
    stopIf(err)
    last := len(y) - 1
    fmt.Println(len(y), "values")
    fmt.Printf("the first: x = %.3f, y = %.3f\n", x[0], y[0])
    fmt.Printf("the last:  x = %.3f, y = %.3f\n", x[last], y[last])
```

```text
$ go run ./F5/cmd/03-unpack
A02K5J2%j1TL
A02  value   102   [102]
K5   step     25   [102 127]
J2   step     12   [102 127 139]
%    step      0   [102 127 139 139]
j1   step    -11   [102 127 139 139 128]
T    count     2   [102 127 139 139 128 117]
L    step      3   [102 127 139 139 128 117 120]
53 values
the first: x = 599.860, y = 0.000
the last:  x = 700.158, y = 0.128
line 16: the check value is 128, but the values before it end with 109; a sign in line 15 is wrong or lost
```

First comes the short line, one piece after the other, so that you can compare it with your pencil. Then the spectrum: 53 values, as `NPOINTS` has promised, and both ends at the right place. What is the last line of the output?

## One lost character {#sec:fil-one-lost}

We took one character out of the packed line, the `1` in `K1`. This piece was a step of 21, and now it is a step of 2.

::: figure fig:fil-one-lost-character {fig=f5-03-one-lost-character width=1}
One character is lost. Left in the packed line, right in the plain numbers, where a 35 became a 5. In the packed line everything behind the place is wrong.
:::

Every reading behind this place is now too low by 19. In the plain form a lost digit spoils one reading and no other. So this is the price of the packing. The packed line is shorter, and it is easier to hurt.

At the front of this chapter you were asked for two things, which loss is easier to mend and which one you notice. The first answer is the plain table. And the second? In the plain table a 5 stands between two 38s in peace, and only a person who looks can find it. The count of the readings is still 53 in both files. The packed file has something that the plain one lacks: the number at its end.

::: figure fig:fil-last-value-checks {fig=f5-03-last-value-checks width=1}
The last line repeats the last reading as a full value. If the steps do not end there, a sign was lost, and the program says so.
:::

The standard asks for this. When a line ends with steps, the next line begins with the last reading once more, written as a value and not as a step. A reader compares the two. In our broken file it finds 109 where 128 must be, and it stops with the last line of the output above. It says "line 15", the line that must be wrong. It cannot say which sign.

Such a number, which carries nothing new and is there only to be compared, is a *check value*. You will meet it in many places. The last digit below the black bars on the back of a book is one, and so is the last digit of a CAS number. It costs a few characters, and it turns a silent fault into a loud one.

::: misconception mis:fil-packed-is-worse (A form that I can read is safer)
*The idea:* I can read the plain table with my own eyes, so it is safer than a packed line.

*What is true:* you can read it, and that is a good thing. But you will not read 4000 numbers. What makes a file safe is a check that a program can make each time: the count of the points, a last value, a sum (@sec:fil-one-lost). A plain table can have these too, and most have none. If you write files, put the number of rows in the head. It is one line, and it finds the most common fault of all, the end that is missing.
:::

::: figure fig:fil-check-unpack {fig=f5-03-check-unpack width=1}
For the check: a packed line with empty boxes for its readings.
:::

::: check chk:a-spectrum-in-53-characters
1. Cut the line of @fig:fil-check-unpack into its pieces, and write the readings into the boxes.
2. A file has `FIRSTX= 400`, `LASTX= 700` and `NPOINTS= 301`. What is the step of x? At which x is the third reading?
3. The factor `YFACTOR` was left out when a spectrum was read. What is wrong with the picture, and what is still right?
4. A sign in the middle of a packed line was lost, and the last value still fits. How can that be? Think of a `%`.
:::
