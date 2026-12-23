---
title: Make a spectrum
---

Here is a record as a detector would write it, with 1024 numbers. Nobody has told the program what is in it, and we have told you only that it is computed. How many lines can you find?

## One record, three spectra {#sec:fou-lab-spectrum}

**Not yet tested by a person.** The programs are tested, and the numbers below come from them. But nobody has worked through this lab for us yet.

**The question.** You make three spectra: one from the whole record, one from the middle half of it, and one from the whole record with a soft end. Do all three show the same number of lines?

Write down your guess before you begin: whole ____ lines, half ____ lines, soft end ____ lines.

::: lab lab:fou-make-a-spectrum (Make a spectrum) {kind=data data="examples/F5/data/07-three-lines.csv, computed for this book"}

You need a pencil and squared paper, and about an hour. With a computer you can run the program yourself. Without one, take the numbers from the table under the lab.

**The record.** It has no molecule in it and comes from no instrument. We chose some waves, added them, and added noise with a height of about 0.02. The first column is the path difference in micrometres, and the second is the reading. The first lines of the file are:

```text
# computed for the lab of F5, Chapter 7: an interferometer that never existed, three lines and noise
path_um,reading
```

**Your work.**

1. **Plan.** The step is four waves of the red light, $4 \times \qty{632.8}{nm} = \qty{2.5312}{µm}$. Compute the half rate. Up to which wavenumber can you trust the axis?
2. **The length.** The record goes from $-L$ to $L$. Compute $L$ in centimetres. How wide is a line at half height with a hard end, and how wide with the window of Hann?
3. **Three spectra.** Run the program, or take the table. Draw the three spectra above each other on squared paper, from 985 to 1055 per centimetre.
4. **Count.** Mark each place that you take for a line. Next to each mark write "sure" or "not sure".
5. **Look at the feet.** In the first spectrum, where do the numbers between 1020 and 1040 come from? How would you test it?
6. **Decide.** Write one sentence for each spectrum: what it shows and what it hides.

:::

Now to the part of our program that does it. The function `Read` gives back the step and the list of readings, and the program calls `spectrum` three times.

```go file=examples/F5/cmd/07-record/main.go region=three
quarter := len(whole) / 4
spectrum("whole record, hard end", whole, step)
spectrum("half of it, hard end", whole[quarter:3*quarter], step)
spectrum("whole record, soft end", transform.Hann(whole), step)
```

The half is cut out of the middle, so that the burst stays in it. The function `spectrum` turns the number of turns into a wavenumber: $j$ turns in a record of the length $2L$ are $j/2L$ waves in a centimetre.

```go file=examples/F5/cmd/07-record/main.go region=spectrum
// spectrum prints the sizes between 970 and 1070 per centimetre.
// The highest of all is 100. The step is in centimetres.
func spectrum(name string, readings []float64, step float64) {
    fmt.Println(name)
    numbers := transform.Forward(transform.Numbers(readings))
    half := numbers[:len(numbers)/2] // the second half is a mirror
    highest := 0.0
    for _, number := range half {
        highest = max(highest, cmplx.Abs(number))
    }
    length := float64(len(readings)) * step
    for j, number := range half {
        wavenumber := float64(j) / length
        if wavenumber > 970 && wavenumber < 1070 {
            fmt.Printf("%7.1f %6.1f\n", wavenumber, 100*cmplx.Abs(number)/highest)
        }
    }
}
```

This is a part of what it prints, put side by side. The command is `go run ./F5/cmd/07-record F5/data/07-three-lines.csv`.

| Wavenumber, cm⁻¹ | Whole, hard end | Half, hard end | Whole, soft end |
| --: | --: | --: | --: |
| 987.7 | 7.1 | 29.2 | 0.8 |
| 991.5 | 11.4 | | 2.7 |
| 995.4 | 22.6 | 60.4 | 21.7 |
| 999.2 | 89.5 | | 100.0 |
| 1003.1 | 100.0 | 100.0 | 91.2 |
| 1007.0 | 55.7 | | 30.8 |
| 1010.8 | 90.3 | 84.5 | 80.4 |
| 1014.7 | 81.2 | | 91.5 |
| 1018.5 | 18.3 | 59.0 | 20.7 |
| 1022.4 | 8.5 | | 2.5 |
| 1026.3 | 5.1 | 29.1 | 0.5 |
| 1030.1 | 3.1 | | 0.5 |
| 1034.0 | 2.5 | 19.7 | 0.2 |
| 1037.8 | 2.3 | | 1.5 |
| 1041.7 | 1.7 | 12.0 | 2.3 |
| 1045.5 | 0.3 | | 0.8 |
| 1049.4 | 0.3 | 11.8 | 0.1 |
| 1053.3 | 0.4 | | 0.1 |

## What you should find {#sec:fou-lab-answer}

The half rate is $1/(2 \times \qty{2.5312e-4}{cm}) = \qty{1975}{cm^{-1}}$. The record has 1024 steps, 0.259 cm in all, so $L = \qty{0.130}{cm}$. A line is 4.7 per centimetre wide with a hard end and 7.7 with the window of Hann.

*Whole record, hard end:* two lines, near 1003 and near 1011, and slopes on both sides. *Half of the record:* one broad hill. *Whole record, soft end:* two lines, and a third one at 1042 with 2.3 percent of the height, on level ground.

We put three waves into the record. They have 1001, 1013 and 1041 waves per centimetre, and their heights are 1, 0.9 and 0.02. So the third line is real. With a hard end the feet of the two strong lines lie over it, and the numbers sink from 18 to 0.3 without a peak. In the half record even the strong two have run together. Only the soft end shows the third.

How do you know that the small peak is no noise? Look where no line is. Below 900 and above 1100 the third spectrum never gets higher than 0.44 percent, and the peak has 2.3. That is five times as much. For question 5, a longer record would tell: feet move nearer to their line, and a real line stays.

**Look at yourself, too.** Did you mark 1042 in the first spectrum, after you had seen it in the third? It is easy to find a line that one knows. That is why step 4 comes before this page.

**It did not work?** If your program finds the lines near 4000 and not near 1000, you have used the step of one wave of the red light with a file that has every fourth. If the soft spectrum looks worse than the hard one, look whether the weight 1 falls on the middle of the record. If the program stops with a message, it says in which line of the file it could not read a number.

**Change one thing.** Smooth the *record* with a mean of five points, and make the spectrum again. What happens to all the lines? Think about it first: from one reading to the next, a wave with 1000 per centimetre makes a quarter of a turn, and the mean of five points in a row leaves only a fifth of it.
