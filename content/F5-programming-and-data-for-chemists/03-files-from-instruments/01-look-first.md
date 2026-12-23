---
title: Look first
---

A new file has arrived. You know what to do with a new bottle: you read the label before you open it. With files most people do the opposite. They pour the thing into a program, and when a curve comes out, they are content.

Give the file five minutes instead. You will be surprised how much you see without any science.

## From light to a text {#sec:fil-light-to-text}

What is a file from an instrument? It is easy to say "a table with numbers". But follow one reading on its way.

::: figure fig:fil-from-light {fig=f5-03-from-light-to-text width=1}
The way of one reading. At each arrow something is chosen, rounded or left out, and the file does not say so.
:::

Light falls on a detector and gives a voltage. The voltage becomes a whole number, a count. A program divides two counts and takes a logarithm, and that is the absorbance (@def:sol-absorbance). It rounds this number and writes it as characters: `0`, `.`, `1`, `5`, `9`, `3`. Then come a semicolon, a new line, and perhaps another program, which opens the file, "helps" a little and saves it again.

So a file is no table. It is a long row of characters, exactly as a formula was in Chapter 1. The table is something that *you* make of it, with rules. If you take the wrong rules, you get a table as well, and only the numbers in it are wrong.

## Six questions for a new file {#sec:fil-six-questions}

::: algorithm alg:fil-look-first (Look first)
1. How many lines has the file, and how many did you expect?
2. How do the first ten lines look? Where do the numbers begin?
3. How do the last ten lines look?
4. Which sign stands between the fields, and which one is the decimal sign?
5. What are the smallest and the largest value of each column? Can that be?
6. Which fields are no numbers?
:::

::: figure fig:fil-look-first {fig=f5-03-look-first-list width=1}
The six questions, and the place in the file where each one is answered.
:::

None of them asks for chemistry. But the fifth is where your chemistry comes in. An absorbance of 48 cannot be, a temperature of 49.4 between 46 and 44 is strange, and a run of an hour cannot end after 0.99 minutes.

Now take the file from the front page and do it. A small program saves you the scrolling. It reads the file into a slice of lines:

```go file=examples/F5/cmd/03-look/main.go region=open
    path := os.Args[1]
    file, err := os.Open(path)
    if err != nil {
        fmt.Println(err)
        os.Exit(1)
    }
    all := []string{}
    lines := bufio.NewScanner(file)
    for lines.Scan() {
        all = append(all, lines.Text())
    }
```

Three words are new. `os.Args` is a slice with what you typed when you started the program: `os.Args[0]` is the program itself, and `os.Args[1]` the first word behind it, here the path of a file. `os.Open` opens that file for reading and gives an error if it is not there. And a `bufio.Scanner` hands out a text line by line. Each call of `lines.Scan()` goes on to the next line and says whether there was one, and `lines.Text()` is this line.

Look at the word `Open`. A file that was opened in this way can be read, and it cannot be written. We come back to this in @sec:fil-raw-stays.

The rest of the program counts and compares. This is what it says:

```text
$ go run ./F5/cmd/03-look ../data/F5/frere-raw/raw/vo201.csv
145 lines; the sign between the fields seems to be ";"
   1  Title;pvo201
   2  Operator;
   3  Ordinate ;min
   4  Abscissa ;A
   5  Date;08-12-20 18:27
   6   ;
   7  Sample;Start
   8  Sample 1;0.000000
   9   ;
  10  min;Sample 1
      ...
 136  1.041.667;0.1561
 137  1.050.000;0.1567
 138  1.058.333;0.1572
 139  1.066.667;0.1577
 140  1.075.000;0.1582
 141  1.083.333;0.1588
 142  1.091.667;0.1593
 143  1.100.000;0.1598
 144  ;
 145  final;0,217

column 1: 120 numbers, the smallest is 0.000000 in line 11, the largest 0.991667 in line 130
          fields that are no number: 15, the first is "1.000.000" in line 131
column 2: 133 numbers, the smallest is 0.0534 in line 11, the largest 0.1598 in line 143
          fields that are no number: 2, the first is "" in line 144
```

Cover the next paragraph and look for yourself. How many things in this output would you ask about?

We find six. The times get a second point from line 131 on. The last line has a decimal *comma*, `0,217`, while all others have a point. Line 144 has a semicolon and nothing else. The operator has no name. The head says "Ordinate" for the minutes and "Abscissa" for the absorbance, and in most books the time is the abscissa. And `08-12-20` can be read as a day in December or in August, or even as the 20th of December 2008. The first two of them would stop a program or fool it. The others stop only a person who thinks.

Notice how the largest time gives it away. A run with 133 readings, one each half second, lasts 66 s, or 1.1 min. The program found 0.991667 as the largest number. So the numbers end too early, and something behind them was not understood.

## Two readings of one time {#sec:fil-two-points}

::: example ex:fil-two-points (What was the time?)
The line says `1.091.667;0.1593`. Three readings are possible, if you take away one point or both.

| Reading | As a number | That would be |
| ---- | ---- | ---- |
| the first point is the decimal point | 1.091667 min | 65.5 s |
| the second one is | 1091.667 min | 18 hours |
| none is | 1091667 min | more than two years |

The file itself decides. The line before says `1.083.333`, the line after `1.100.000`, and the last good line is `0.991667`. With the first reading each step is 0.008333 min, which is 0.5 s, and this is the step of all the 120 good lines before. With the second reading the time would jump by more than 15 hours between two lines. So it was 1.091667 min, or 65.5 s.
:::

How did the second point get in? The file does not say. We can only guess. Many programs for tables write one million as `1.000.000` when they are set to a country that puts a point after each three digits. If somebody opened a file with `1.091667` on such a computer, the program took the point for a separator of thousands, read the number 1,091,667 and wrote it nicely. A time below 1, such as `0.991667`, cannot be read in that way, so it stayed as it was. The guess fits all three files that we looked at. It is still a guess.

What you may do with a guess like this comes in @sec:fil-mended. First, more faults.

## The value that jumps out {#sec:fil-odd-one}

Two points in one number are easy to see. Two digits in the wrong order are not. In the next figure we changed one reading of the same run from 0.0927 to 0.0972, as a tired hand would do it.

::: figure fig:fil-odd-one {fig=f5-03-find-the-odd-one width=1 interactive=find-the-odd-one}
The same column in two windows, on the left all 133 readings and on the right twenty of them. One reading was changed by us. On the site you move the window over the column and make it wider and narrower.
:::

In the left picture a good eye finds a small tooth. In the right one nobody can miss it. The fault is the same, 0.0045. But on the left it is 4 percent of the height of the picture, and on the right about a quarter. So the rule is: look at the whole, and then look again in pieces.

The smallest and the largest value would not have found this one. The changed value lies in the middle of the column. That is why you need both, the six questions and a picture.

## The number of lines {#sec:fil-count-lines}

The most boring of the six questions is often the best one. If you know how long the run was and how often the instrument read, you know how many lines there must be:
$$ N = \frac{t_\text{end} - t_\text{start}}{\Delta t} + 1. $$ {#eq:fil-lines}

Why the 1? Think of a fence. Ten metres with a post at each metre need eleven posts.

::: figure fig:fil-line-count {fig=f5-03-line-count-tells width=1}
A run from 0 to 66.0 s with a reading each 0.5 s wants 133 lines. A copy has 132. The lost line is invented, and the two pictures below look alike.
:::

For our run it is $66.0/0.5 + 1 = 133$, and the file has 133 readings. Good. In the copy of @fig:fil-line-count one line is missing, and a plot does not show it. If a program numbers the readings one after the other and multiplies by half a second, each time behind the gap is too early by 0.5 s.

::: figure fig:fil-check-odd {fig=f5-03-check-odd width=0.8}
For the check: a cup of warm water cools down, with one reading each minute. The file is invented, and it has three faults.
:::

::: check chk:look-first
1. Find the three faults in @fig:fil-check-odd. For each one say which of the six questions finds it.
2. An instrument reads each 2 s for 10 min. How many lines with numbers do you expect?
3. A column has the pressure of the air in hPa. The smallest value is 0 and the largest 1021. What do you ask?
4. Our reader took the time `1.091.667` for "no number". Another one takes it for 1091667. Which of the two is worse for you, and why?
:::
