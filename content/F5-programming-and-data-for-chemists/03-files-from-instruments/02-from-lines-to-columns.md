---
title: From lines to columns
---

You have looked, and you know the file. Now a program must read it, because nobody copies 133 numbers by hand, and because there will be a next file and one after that. The rules that we need are few. But each of them has a trap, and most traps come from being too kind.

## Where one field ends {#sec:fil-separator}

Here is one line: `0,5 1,25`. Is it a table with two numbers? With four? It depends on what you take for the *separator*, the sign that stands between two fields.

::: figure fig:fil-separators {fig=f5-03-one-line-many-readings width=1}
One line of text, cut in three ways. No way breaks a rule. Only one gives what was meant.
:::

Four separators are common: the semicolon, the comma, the tab and the blank. The tab is one single sign that looks on the screen like a gap of many blanks. This is the trap in it. A tab and eight blanks look alike, and for a program they are two different things.

Blanks have a trap of their own. In a table with blanks a gap is no field. If a reading is missing, the fields behind it move one place to the left, and no sign is there to show it. With a semicolon the place stays: in `3;;7` you see that the second field is empty.

::: figure fig:fil-comma-or-point {fig=f5-03-comma-or-point width=1}
The same number as people in different countries write it. Beside it stands what a program does if it expects the other habit.
:::

And then there is the decimal comma. In many countries of Europe, in Vietnam and in much of South America people write 3,14, and in others 3.14. Both are fine. The trouble begins when one file meets the program of another country.

::: example ex:fil-comma (Two numbers or four)
A file has the names `t,A` and the line `0,5,1,25`. Its author has a decimal comma *and* uses the comma as separator.

A reader that cuts at the comma finds four fields: 0, 5, 1 and 25. There are only two names. If it is strict, it stops here. If it takes the first two fields and forgets the rest, it reads a time of 0 and an absorbance of 5, and says nothing.

Can the line be saved? With one line you cannot be sure. `0,5,1,25` can be 0.5 and 1.25. It can also be 0 and 5.1 and 25. With ten lines and a time that grows in equal steps you can. But the honest way is to ask for the file again, with a semicolon.
:::

## Stop at the first line that you do not understand {#sec:fil-stop}

How should a reader behave when a line is strange? You know the answer from @alg:hlo-error. It stops, says the line and the column, says what it found and what it expected, and gives no table at all.

::: figure fig:fil-reader-stops {fig=f5-03-reader-stops width=1}
A strict reader. Each line must answer two questions, and the first "no" ends the reading with a sentence for the person.
:::

Is that not too strict? One bad line among a thousand, and you get nothing? Think of the other way. A kind reader leaves out what it does not understand. In our file it would leave out the last 13 readings. You would get a table with 120 rows and a good-looking curve, and nobody would tell you that the end is gone. A reader that stops costs you a minute. A reader that is silent can cost you the result.

What happens when a program guesses, and guesses in silence, is known from biology. Some genes have short names, such as SEPT2 and MARCH1. A program for tables reads them as days: 2 September and 1 March.

::: figure fig:fil-date-from-a-name {fig=f5-03-date-from-a-name width=1}
A guess in silence. On the left is what was typed, and on the right what the program kept. The names of the genes are gone from the file.
:::

::: misconception mis:fil-spreadsheet-shows (A spreadsheet only shows my data)
*The idea:* I open the file in a program for tables to have a look. Looking changes nothing.

*What is true:* such a program reads each field and decides what it is. If it takes a name for a date, it keeps the date and forgets the name, and when you save, the file is a different one. Ziemann and two colleagues went through the published lists of genes from 3597 papers. In 704 of them, about one in five, they found names that had become dates or other numbers [@ziemann2016]. The authors had not made a mistake in biology. They had opened a file. To look, use an editor for plain text or a program like the one in @sec:fil-six-questions.
:::

## Empty is not zero {#sec:fil-empty}

A person measured five solutions. The third glass fell over, so there is no reading. In the file stands `3;`, with nothing behind the semicolon. What should the program put there?

::: example ex:fil-empty (Five solutions and one gap)
The readings are 0.42, 0.48, nothing, 0.52 and 0.58.

If you leave out the gap, the mean is $(0.42 + 0.48 + 0.52 + 0.58)/4 = 2.00/4 = 0.50$. If you read the gap as zero, it is $2.00/5 = 0.40$. Every one of the four readings lies above 0.40. A mean that is smaller than all that was measured cannot be right, and yet a program that does this gives no warning.
:::

::: figure fig:fil-empty-not-zero {fig=f5-03-empty-is-not-zero width=1}
Four readings and a gap. The blue line is the mean of what was measured, and the orange one the mean with a zero in the gap. The numbers are invented.
:::

A zero is a measurement: somebody looked, and there was nothing (@sec:nbk-zero). An empty field says that nobody looked. Go has a special value for this, `NaN`, which means "not a number". Whatever you add to it, the result is `NaN` again. So a gap that you forget does not hide in the sum. It eats the sum, and you see it.

```go file=examples/F5/table/number.go region=number
// number reads one field. An empty field or the word nan is a gap. A gap is NaN, "not a
// number".
func number(field string) (float64, error) {
    if field == "" || strings.ToLower(field) == "nan" {
        return math.NaN(), nil
    }
    x, err := strconv.ParseFloat(field, 64)
    if err != nil || strings.Trim(field, signs) != "" {
        return 0, fmt.Errorf("found %q, and a number was expected%s", field, ask(field))
    }
    return x, nil
}
```

`strconv.ParseFloat` turns a text into a number, or it gives an error. We are a bit stricter than this function, since it would also read words such as `Inf`. Therefore the second question looks if the field has any other signs than those of a number. The function `ask` writes the question at the end of the message, if there is a good one to ask.

## A table with a name on each column {#sec:fil-columns}

In the file the numbers of one *row* stand together. For a calculation you nearly always need a *column*: all times, or all readings. So the reader turns the thing around.

::: figure fig:fil-columns {fig=f5-03-columns-in-memory width=1}
Rows in the file, columns in the program. Each column has its name, and a gap keeps its place.
:::

```go file=examples/F5/table/table.go region=table
// Table is a table in memory: what stood above it, the names, and the numbers.
type Table struct {
    Head    []string             // the lines before the names, as they are
    Names   []string             // the names of the columns, from the left
    Columns map[string][]float64 // the numbers of each column, from the top
}

// Column gives the numbers of the column with this name.
func (t Table) Column(name string) ([]float64, error) {
    numbers, found := t.Columns[name]
    if !found {
        return nil, fmt.Errorf("there is no column %q; the names are %q", name, t.Names)
    }
    return numbers, nil
}
```

The second function has something new in front of its name: `(t Table)`. It is a **method**, a function that belongs to a kind of value. You call it with a dot, `t.Column("absorbance")`, as you would say "the column absorbance *of* the table t". If the name is not there, you get an error with the names that do exist. A map would have given an empty slice, without a word (@sec:hlo-pile-in-go).

Now the reading. Lines with a `#` in front are the head, the next line has the names, and all others are rows. The first line of names also tells which separator to use:

```go file=examples/F5/table/table.go region=cut
// separator looks for the sign that stands between the names of the columns.
func separator(names string) string {
    for _, sign := range []string{";", "\t", ","} {
        if strings.Contains(names, sign) {
            return sign
        }
    }
    return " " // one blank or many
}

// cut gives the fields of a line.
func cut(line, between string) []string {
    if between == " " {
        return strings.Fields(line)
    }
    fields := strings.Split(line, between)
    for i := range fields {
        fields[i] = strings.TrimSpace(fields[i])
    }
    return fields
}
```

`strings.Contains` asks if a text has another one in it, `strings.Split` cuts a text at each separator, `strings.Fields` cuts at blanks and treats many blanks as one, and `strings.TrimSpace` takes away blanks at both ends. The word `for i := range fields` counts through the places of the slice, so that each field can be put back at its own place.

And this is the piece that keeps the promise of @sec:fil-stop. Each row must have as many fields as there are names, and each field must be a number or a gap:

```go file=examples/F5/table/table.go region=row
// addRow adds the fields of line n to the columns.
func (t Table) addRow(n int, fields []string, between string) error {
    if len(fields) != len(t.Names) {
        return fmt.Errorf("line %d: found %d fields, and there are %d names%s",
            n, len(fields), len(t.Names), whyFields(fields, len(t.Names), between))
    }
    for i, field := range fields {
        x, err := number(field)
        if err != nil {
            return fmt.Errorf("line %d, column %d: %v", n, i+1, err)
        }
        name := t.Names[i]
        t.Columns[name] = append(t.Columns[name], x)
    }
    return nil
}
```

From here on we also write `n++` for `n = n + 1`, as everybody does in Go. The message says "line" and "column" and counts both from 1. The whole package is in `examples/F5/table`.

Try it on four files, each with one trouble. The first line is our cup from @fig:fil-check-odd:

```text
03-ten-lines.csv cannot be read: line 8, column 2: found "42,9", and a number was expected; is this a decimal comma?
03-gap.csv absorbance: 5 rows, 1 gaps, mean 0.5000
03-comma.csv cannot be read: line 3, column 1: found "0,0", and a number was expected; is this a decimal comma?
03-blanks.txt cannot be read: line 4: found 2 fields, and there are 3 names
```

It finds one of the three faults of the cup. The other two, 49.4 for 44.9 and the time 7 twice, are good numbers in a good place. For the reader they are fine. You found them by looking, and that is why you look *first*.

Here is how the mean goes around a gap. The question `math.IsNaN(x)` is needed because `NaN` is not equal to anything, not even to itself.

```go file=examples/F5/table/table.go region=mean
// Mean gives the mean of the numbers that are there, and how many are missing.
func Mean(numbers []float64) (float64, int) {
    sum := 0.0
    gaps := 0
    for _, x := range numbers {
        if math.IsNaN(x) {
            gaps++
            continue
        }
        sum = sum + x
    }
    return sum / float64(len(numbers)-gaps), gaps
}
```

It gives back the mean *and* the number of gaps. A mean that hides how many readings it had is half a result.

::: figure fig:fil-check-separator {fig=f5-03-check-separator width=1}
For the check: four pieces of files. An arrow stands for a tab, and a small dot for a blank.
:::

::: check chk:from-lines-to-columns
1. Which sign is the separator in each piece of @fig:fil-check-separator, and which one is the decimal sign?
2. In the last row of C and in the last row of D a reading is missing. In which of the two can a program still know which one? How would you write the row of D with a semicolon?
3. A colleague's reader puts 0 for each empty field, "so that the program does not stop". For which column of a lab notebook would that do the most harm?
4. Our reader says that a file cannot be read, and it is the file of a friend. Write the two sentences that you send to the friend.
:::
