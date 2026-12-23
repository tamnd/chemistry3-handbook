---
title: The raw file stays
---

We still have a file with 13 damaged times. We know what they should be. The fastest way would be to open the file, take out 13 points by hand and save it. It would take three minutes. Why should you not do it?

## One way only {#sec:fil-raw-stays}

Think of what you would have afterwards. The file looks fine. Nobody can see that it was ever broken, and nobody can see that you changed it. If your guess about the points was wrong, there is no way back. If your finger slipped on line 137 and took out a digit, you will never know. In a notebook you would draw one line through the wrong number, so that it can still be read (@sec:nbk-strike). A file has no such line. When you save, the old one is gone.

::: law law:fil-raw-stays (The raw file stays) {lean="none: a rule for good work, not a mathematical statement"}
Raw data are never overwritten. Each change is made by a program that reads the raw file and writes a new one.
:::

::: figure fig:fil-one-way-street {fig=f5-03-one-way-street width=1}
Two folders and a program between them. The arrow goes one way. If you delete the clean folder, one command brings it back.
:::

What do you win? The program is the list of all that you did, in a language without "about" and "as usual". You can run it again. When you find a mistake in it, you mend the program and not 133 lines. You can show it to a friend, who may see what you did not. And the raw file is still there, exactly as it came.

It helps to take away your own right to write. Every computer lets you mark a file or a folder as "read only". Do it on the day the data arrive. Our programs open a raw file with `os.Open`, which can read and nothing else.

## The rule for the points {#sec:fil-rule}

Now write down the repair. In words: if a time has two points, keep the first and take out the second. In Go:

```go file=examples/F5/cmd/03-mend/main.go region=point
// mendTime takes the second point out of a time such as 1.091.667. It says if it did so.
func mendTime(field string) (string, bool) {
    if strings.Count(field, ".") != 2 {
        return field, false
    }
    minutes, rest, _ := strings.Cut(field, ".")
    return minutes + "." + strings.ReplaceAll(rest, ".", ""), true
}
```

`strings.Count` counts how often a sign is in a text. `strings.Cut` cuts a text at the first place where the sign stands and gives the piece before, the piece behind and whether the sign was there. We do not need the third answer, because we have counted, so it goes to `_`, the name for "I do not want it".

The function gives back two things, the field and whether it was changed. A repair that does not count itself is a repair that hides.

And here is what happens with each line of the file:

```go file=examples/F5/cmd/03-mend/main.go region=line
        switch {
        case !inTable && fields[0] == "min":
            inTable = true
        case !inTable, fields[0] == "final":
            head = append(head, "# raw: "+line)
        case strings.Trim(line, "; ") == "":
            left++
        default:
            time, changed := mendTime(fields[0])
            if changed {
                mended++
            }
            rows = append(rows, time+";"+fields[1])
        }
```

You know `switch` from @sec:fil-packing. This one has a condition in each case, and the first that is true is taken. Where a case has two conditions, the comma between them means "or". Until the line with `min` comes, everything is head, and the head is not thrown away. Each line of it goes into the new file with `# raw:` in front. The last line, `final;0,217`, is no reading, so it goes there as well. A line without any number is left out and counted. All others are readings.

## Prove it {#sec:fil-mended}

How do we know that the guess about the points was right? We were not there. But the file has a structure, and a wrong repair would break it. There is a reading each half second. So after the repair each step must be 0.5 s, from the first line to the last:

```go file=examples/F5/cmd/03-mend/main.go region=steps
    for i := 1; i < len(minutes); i++ {
        step := 60 * (minutes[i] - minutes[i-1])
        if step < 0.4999 || step > 0.5001 {
            return "", fmt.Errorf("row %d: the step is %.4f s, and 0.5 s was expected",
                i+1, step)
        }
    }
    return fmt.Sprintf("# checked: %d rows, and each step is 0.5 s", len(minutes)), nil
```

If a single step does not fit, the program writes no table at all. Two limits stand in the condition and not `step != 0.5`, since the file has the times rounded to six places, and a number such as 0.008333 min is not exactly half a second.

Run it, and send the output into a new file. The sign `>` does that. It means "write into this file, and make it new":

```text
$ go run ./F5/cmd/03-mend ../data/F5/frere-raw/raw/vo201.csv > vo201-clean.csv
```

Be careful with this sign. If the name behind it is the name of the raw file, the raw file is empty before the program has read one line. This is one more reason to make the raw folder read-only. The new file begins so:

```text
# made by 03-mend from vo201.csv
# raw: Title;pvo201
# raw: Operator;
# raw: Ordinate ;min
# raw: Abscissa ;A
# raw: Date;08-12-20 18:27
# raw:  ;
# raw: Sample;Start
# raw: Sample 1;0.000000
# raw:  ;
# raw: final;0,217
# renamed: min is now time_min, Sample 1 is now absorbance
# mended: the second point was taken out of the times, and there were 13 of them
# left out: lines without a number: 1
# checked: 133 rows, and each step is 0.5 s
time_min;absorbance
0.000000;0.0534
0.008333;0.0547
```

Fifteen lines tell a stranger everything: where the numbers come from, what the old file said, what was changed and how often, and what was checked. The date is still `08-12-20`. We do not know its order, so we did not touch it.

::: figure fig:fil-mended-list {fig=f5-03-mended-list width=1}
The three raw files and what the program did to each. Every file ends at another time, and in each of them all steps are half a second.
:::

In all three files there are 76 damaged times among 436. In each file they begin at the first time of one minute or more, and none is before it. That is a second sign that the guess is right. A slip of the hand does not know when a minute is over.

Now `table.Read` takes the clean file, and the first calculation of our own with it is the mean of the absorbance, 0.1134 in 133 rows. More will come in Chapter 5.

::: misconception mis:fil-small-repair (Such a small repair needs no program)
*The idea:* it is one point too many. A program for one point is silly.

*What is true:* for one point in one file it may take longer, and you may do it by hand, if you do it in a *copy* and write into its head what you did. But repairs come in families. This one came in three files, with 13, 40 and 23 times. By the third file the hand is tired and the program is not (@sec:fil-mended).
:::

And sometimes no repair is allowed. When a value looks wrong and nothing in the file says what it should be, it stays as it is, and you write a remark beside it. The structure told us where the point belongs. It would not have told us that a reading of 0.0972 should be 0.0927. "It would lie better on the curve" is no reason. How to deal with such a point is the story of @sec:fil-odd-one and of a whole chapter of statistics later.

::: figure fig:fil-check-raw {fig=f5-03-check-raw width=1}
For the check: four steps on the way from a raw file to a result. One of them breaks the rule.
:::

::: check chk:the-raw-file-stays
1. Which step in @fig:fil-check-raw breaks @law:fil-raw-stays? What could go wrong later because of it?
2. What would our program do with the time `12.091.667`? And what would it do with the time `1.091.667.5`?
3. Why does the program count what it left out, though it was only one empty line?
4. A friend deleted your folder with the clean files. Is this a bad day?
:::
