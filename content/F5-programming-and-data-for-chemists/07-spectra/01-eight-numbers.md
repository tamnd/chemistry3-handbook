---
title: Eight numbers
---

An instrument read a voltage eight times, at equal steps, and here is what it wrote:

$$ \qty{1.5}{} \qquad \qty{0.354}{} \qquad \qty{0}{} \qquad \qty{-0.354}{} \qquad \qty{-1.5}{} \qquad \qty{-0.354}{} \qquad \qty{0}{} \qquad \qty{0.354}{} $$

Somebody tells you that two waves are hidden in it. Which ones? If you draw the points, you see something that goes down and comes up again. It is no clean wave, because the ends are too sharp and the middle is too flat. Looking harder does not help. We need a way to ask.

## Multiply and add {#sec:fou-multiply-and-add}

Ask first: is there a wave in it that makes one turn in the eight readings? Write this wave under the readings, multiply each pair, and add up the eight products. @fig:fou-multiply shows the work.

::: figure fig:fou-multiply {fig=f5-07-multiply-and-add width=1}
The question "one turn?" in three rows. The readings, the wave with one turn, and the products. All eight products are zero or above, and they add up to 4.
:::

The first product is $1.5 \times 1 = 1.5$, the second $0.354 \times 0.707 = 0.25$, and so on. Where the readings go below zero, the wave does so too, and minus times minus is plus. Nothing cancels. The sum is $1.5 + 0.25 + 0 + 0.25 + 1.5 + 0.25 + 0 + 0.25 = 4$.

Now ask for two turns. The wave with two turns is $1, 0, -1, 0, 1, 0, -1, 0$. Only two products are not zero, $1.5 \times 1$ and $-1.5 \times 1$, and the sum is 0. There is no such wave in the readings.

::: example ex:fou-eight (Eight questions, eight answers)
Go on with three turns. The wave is $1, -0.707, 0, 0.707, -1, 0.707, 0, -0.707$. The products are $1.5$, $-0.25$, $0$, $-0.25$, $1.5$, $-0.25$, $0$ and $-0.25$. Their sum is 2.

Do this for 0 turns up to 7 turns, and you get eight answers:

| Turns in the record | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| ------ | - | - | - | - | - | - | - | - |
| Sum | 0 | 4 | 0 | 2 | 0 | 2 | 0 | 4 |

What does a sum of 4 mean? Take a wave of height 1 and multiply it with itself. The squares have the mean one half, so eight of them add up to 4. For $N$ readings a wave of height $h$ gives $hN/2$. So the wave with one turn has the height 1, and the wave with three turns has $2/4 = 0.5$.

Test it. At the first reading both waves are at their top, and $1 + 0.5 = 1.5$. At the second they are at $0.707$ and $0.5 \times (-0.707)$, together $0.354$. It fits.
:::

::: figure fig:fou-eight-readings {fig=f5-07-eight-readings width=1}
The readings go in on the left, and one number for each question comes out on the right. The answers 5, 6 and 7 repeat what 3, 2 and 1 have said.
:::

In @fig:fou-ask-each you can ask for numbers of turns between the whole ones too, and watch how the products cancel or add up.

::: figure fig:fou-ask-each {fig=f5-07-ask-each-frequency width=1 interactive=ask-each-frequency}
The question "three turns?". Some products lie above zero and some below, and 2 is left over. On the site you move a slider from 0 to 4 turns and see the sum for each.
:::

## The hands of a clock {#sec:fou-clock-hands}

Our two waves were kind to us. Both began at their top. A wave that begins a quarter of a turn later would give the sum 0 with our method, although it is there. To catch it we would need a second question for each number of turns, with a wave that begins at zero.

A [[complex-number]] asks both questions at once. Think of an arrow of length 1 that turns, as in @sec:wav-turns-add. Its two shadows are the two waves. So we take each reading as the length of an arrow, turn it, and put all the arrows end to end. @fig:fou-clock shows it for our eight readings.

::: figure fig:fou-clock {fig=f5-07-clock-hands width=1}
Each reading is an arrow. For the question "one turn?" the second arrow is turned by one eighth of a turn, the third by two eighths and so on. A reading below zero points backwards. Put end to end, the eight arrows reach 4. For the question "two turns?" they lead back to the start.
:::

Turning goes the other way round than the wave itself. A wave that turns against the clock is held still by a turn with the clock, and what stands still adds up. That is the sieve of @sec:wav-mean, now with a table in place of a curve.

::: definition def:fou-dft (Discrete Fourier transform) {lean="none: a definition, with nothing to prove"}
The **discrete Fourier transform** of the $N$ readings $y_0, y_1, \dots, y_{N-1}$ is the list of the $N$ numbers
$$ Y_j = \sum_{n=0}^{N-1} y_n\,\mathrm{e}^{-\mathrm{i}2\pi jn/N}, \qquad j = 0, 1, \dots, N-1. $$ {#eq:fou-dft}
The number $Y_j$ belongs to the wave that makes $j$ full turns in the whole record. Its length $|Y_j|$ says how much of this wave there is, and its angle says where the wave begins.
:::

It is the [[fourier-transform]] for people who have a table and no curve. Some books put a factor such as $1/N$ in front of the sum. Then all the numbers are smaller, and nothing else changes. Look up which one your program uses before you compare two heights.

## The sum in Go {#sec:fou-forward}

A complex number has a kind of its own in Go, `complex128`. It holds two `float64`, and `complex(3, 4)` puts them in. You may also write `3 + 4i`. Plus and times work as you expect, `real(z)` and `imag(z)` give the two parts, and `cmplx.Abs(z)` from the box `math/cmplx` gives the length, here 5.

First the arrow. It has the length 1, and it points to where the hand stands after `n` steps, when a full turn has `all` steps.

```go file=examples/F5/transform/transform.go region=hand
// hand gives the arrow of length 1 after n steps against the clock.
// One full turn has as many steps as all says.
func hand(n, all int) complex128 {
    angle := 2 * math.Pi * float64(n%all) / float64(all)
    return complex(math.Cos(angle), math.Sin(angle))
}
```

The sign `%` gives what is left after a division. After 11 steps of 8 the hand stands where it stood after 3, and `11%8` is 3.

And now @eq:fou-dft. Two loops do it: the outer one goes through the questions, and the inner one through the readings.

```go file=examples/F5/transform/transform.go region=forward
// Forward gives one number for each frequency: 0 turns, 1 turn, 2 turns
// and so on, in the time of the whole record.
func Forward(y []complex128) []complex128 {
    result := []complex128{}
    for j := range y { // j turns in the whole record
        sum := 0 + 0i
        for n, reading := range y {
            sum += reading * hand(-j*n, len(y))
        }
        result = append(result, sum)
    }
    return result
}
```

Follow the example with one turn, so `j` is 1. For `n` equal to 1 the reading is 0.354, and `hand(-1, 8)` is the arrow one step with the clock, $0.707 - 0.707\,\mathrm{i}$. Their product $0.25 - 0.25\,\mathrm{i}$ goes to the sum. For `n` equal to 7 the product is $0.25 + 0.25\,\mathrm{i}$. The parts with $\mathrm{i}$ cancel, and 0.5 is left, as on paper. The sign `+=` means: add what stands on the right to the box on the left.

The whole program is in the folder `examples/F5/transform` of the repository of this book. A small one calls it with our eight readings:

```go file=examples/F5/cmd/07-eight/main.go region=main
func main() {
    y := []complex128{1.5, 0.354, 0, -0.354, -1.5, -0.354, 0, 0.354}
    numbers := transform.Forward(y)
    readings := transform.Back(numbers)
    for j := range numbers {
        fmt.Printf("%d %6.2f %7.3f\n", j, real(numbers[j]), real(readings[j]))
    }
}
```

```text
$ go run ./F5/cmd/07-eight
0   0.00   1.500
1   4.00   0.354
2  -0.00  -0.000
3   2.00  -0.354
4   0.00  -1.500
5   2.00  -0.354
6   0.00  -0.000
7   4.00   0.354
```

The first column has the question, and the second has our eight answers. A minus sign before a zero is a tiny remainder of rounding, and it means nothing. What is the third one?

## There and back {#sec:fou-there-and-back}

The function `Back` does nearly the same as `Forward`. It turns the other way, against the clock, and in the end it divides by $N$. And there are the readings again, all eight.

::: law law:fou-there-and-back (There and back) {lean="none: a finite sum of turning arrows; the library Mathlib has it for its own form of the transform"}
The readings can be computed from the numbers $Y_j$ without any loss:
$$ y_n = \frac{1}{N}\sum_{j=0}^{N-1} Y_j\,\mathrm{e}^{\mathrm{i}2\pi jn/N}. $$ {#eq:fou-back}
It holds for any $N$ readings, if all of the $N$ numbers are kept.
:::

::: figure fig:fou-there-and-back {fig=f5-07-there-and-back width=1}
Eight readings, eight numbers, eight readings. Nothing is lost on the way there, so nothing is missing on the way back.
:::

Why does it work? Put @eq:fou-dft into @eq:fou-back and ask how much of the reading $y_m$ arrives at the place $n$. It is the mean of $N$ arrows, and each one is turned by $(n-m)/N$ of a turn more than the one before. If $m = n$, all of them point the same way, and the mean is 1. If not, they are spread evenly over full turns, and the mean is 0. So each reading comes home, and no other one comes with it.

This settles a doubt that many people have. The transform adds nothing to the data, and it hides nothing. Eight numbers go in, and the same knowledge comes out in another order. What a spectrum lacks was not in the record, or somebody took it out in another step.

One thing in the table still looks like too much. The answers 5, 6 and 7 are the answers 3, 2 and 1 again. @fig:fou-mirror-half shows this for a longer record.

::: figure fig:fou-mirror-half {fig=f5-07-mirror-half width=0.9}
The lengths $|Y_j|$ for 32 readings of two waves (invented). The right half is the mirror of the left half. Programs show only the left half.
:::

Seven turns with the clock look like one turn against it, if you see only eight positions. For plain readings, without an imaginary part, both are there in equal shares. So 1024 readings give 513 answers that are different, from 0 to 512 turns, and a program shows these. But each of them is an arrow with two numbers in it, so the count comes out right.

## The fast way {#sec:fou-fast-way}

How much work is it? Each of the $N$ questions needs $N$ products. That is 64 for eight readings, and $1024 \times 1024$, about a million, for the record of our spectrometer. Your computer does a million products faster than you can blink. But a record can have a million readings, and then it is a million millions.

There is a shorter way, and you can see it on paper. Split the readings into those with an even place (0, 2, 4, 6) and those with an odd place (1, 3, 5, 7), as in @fig:fou-by-halves. Do a transform with four numbers for each half. Then join them: the number for $j$ is the even one, plus the odd one turned by $j$ steps of eight.

::: figure fig:fou-by-halves {fig=f5-07-fast-by-halves width=1}
Eight numbers become two times four, then four times two. Each level of joining needs eight products.
:::

::: example ex:fou-fast-way (Two halves give the whole)
The even readings are $1.5, 0, -1.5, 0$. Their transform is $0, 3, 0, 3$. The odd readings are $0.354, -0.354, -0.354, 0.354$, and for $j = 1$ their transform is $0.707 + 0.707\,\mathrm{i}$. One step with the clock turns this arrow onto the axis, and it becomes 1. So $Y_1 = 3 + 1 = 4$. For $j = 3$ the odd arrow is turned to $-1$, and $Y_3 = 3 - 1 = 2$. Both agree with @ex:fou-eight.

Where is the gain? Four numbers can be split again into two times two, and those into single numbers. With $N = 8$ there are three levels, because $2 \times 2 \times 2 = 8$, and each level needs 8 products. That makes 24 in place of 64. For $N = 1024$ there are ten levels, and it is $10 \times 1024 = 10{,}240$ in place of 1,048,576. That is a hundred times less.
:::

::: figure fig:fou-work {fig=f5-07-work-against-size width=0.85}
The number of products in the plain way and in the fast way. Both scales go in powers of ten. For a million readings the fast way needs 20 million products and the plain way a million millions.
:::

It is called the [fast Fourier transform]{.idx}. James Cooley and John Tukey published it in 1965, and a part of the reason was the wish to find tests of nuclear bombs in the records of distant sensors. Carl Friedrich Gauss had the idea already in 1805, for the paths of two small planets, and never printed it [@wikipediafastfourier2026]. The fast way gives the same numbers as the slow one. It is no approximation. We keep the slow one in this chapter, because you can read it, and a thousand readings are few.

::: figure fig:fou-check-eight {fig=f5-07-check-eight width=1}
For the check: eight readings of another record. The dots are the readings, and the thin lines only lead the eye.
:::

::: check chk:eight-numbers
1. The readings in @fig:fou-check-eight are $2, 0, -2, 0, 2, 0, -2, 0$. Which number of turns gives a sum that is not zero, and how large is it? How high is the wave?
2. All eight readings are 3. Which of the eight sums is not zero, and what does the question "0 turns?" ask for?
3. A friend gets $|Y_3| = 20$ from 16 readings. Which height has this wave?
4. Why does `Forward` turn with the clock and `Back` against it?
:::

Eight readings of a voltage are a toy. Where in a spectrometer do waves come from that somebody could read one by one?
