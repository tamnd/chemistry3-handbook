---
title: Nearly the same
---

Atoms are counted, and a count is right or wrong. Most numbers in chemistry are not counted. They are measured or computed, and they have decimals. For them the question "is it equal?" turns out to be the wrong one.

## Is a tenth and two tenths equal to three tenths? {#sec:tst-equal}

You wrote down a prediction at the beginning. Here is the program.

::: example ex:tst-tenths (Three tenths)

```go file=examples/F5/cmd/02-tenths/main.go region=tenths
a, b, c := 0.1, 0.2, 0.3
fmt.Println(a+b == c)
fmt.Println(a + b - c)
```

We run it, and it prints two lines:

```text
false
5.551115123125783e-17
```

The first line says that the sum is not 0.3. The second line says by how much. The `e-17` at the end means "times $10^{-17}$", so the sum is too large by $5.6 \times 10^{-17}$. Is that much? If 0.3 were the way from here to the moon, the sum would miss the moon by 70 nanometres. That is a thousandth of the thickness of a hair.
:::

The program did not make a mistake in adding. The mistake was there before, when you typed 0.1. A person writes numbers with tenths, hundredths and thousandths. The machine has only halves, quarters, eighths and so on, and it either takes such a piece or leaves it. Try to build one tenth from them (@fig:tst-binary). One sixteenth is 0.0625. Add 1/32, and you have 0.09375. The next piece that fits is 1/256. You come closer and closer, and you never arrive. It is the same trouble as with one third in our own way of writing: 0.333 and so on, without an end.

::: figure fig:tst-binary {fig=f5-02-tenth-in-binary width=1}
One tenth from halves of halves. A box with 1 is a piece that is taken, a box with 0 is left out.
:::

Somewhere the machine must stop. A `float64` keeps 53 of these places, counted from the first piece that is taken. This is about 16 digits in our way of writing. So 0.1, 0.2 and 0.3 are all a little off, each in its own way, and the three small faults do not cancel.

::: definition def:tst-rounding-error (Rounding error) {lean="none: a definition, with nothing to prove"}
A **rounding error** is the difference between a number and the nearest number that the machine can keep.
:::

It is not a mistake of yours, and no better program removes it. It is a property of the box.

There is a trap in our example, and it catches people who want to show it to a friend. Type the numbers without boxes:

```go file=examples/F5/cmd/02-tenths/main.go region=constants
fmt.Println(0.1+0.2 == 0.3)
```

This prints `true`. Numbers that you type as they stand are *constants* in Go. The compiler works with them exactly, like a person with fractions, before the program runs [@gospec2026]. Only when a number goes into a box is it cut to 53 places. So a test with bare numbers can be green, while the same sum in a real program would not be.

## The gaps grow {#sec:tst-gaps}

How far apart are two neighbours in the machine? It depends on where you look. With 53 places the step to the next number is always about the same *share* of the number, and so it is wider for large numbers. @fig:tst-gaps shows a small machine with only four places, in which you can see it.

::: figure fig:tst-gaps {fig=f5-02-gaps-between-numbers width=1}
All the numbers from 1 to 16 that a machine with four binary places can keep. Below are the steps of the machine on your table.
:::

After 1 the next number is $2.2 \times 10^{-16}$ further on. After 1000 the step is $1.1 \times 10^{-13}$. After $10^{16}$ it is 2, and the odd numbers are gone. If you have ten thousand million million and add 1, nothing happens. Do it ten times, and still nothing has happened.

One such error is nothing to a chemist. But errors are added, too. Let us put a tenth into a box ten times:

```go file=examples/F5/cmd/02-tenths/main.go region=loop
sum := 0.0
for i := 0; i < 10; i = i + 1 {
    sum = sum + 0.1
}
fmt.Println(sum, sum == 1)
```

```text
0.9999999999999999 false
```

A program that waits in such a round until `sum` is equal to 1 waits for ever. It sees 0.9999999999999999, then 1.0999999999999999, and it goes on. Do not write a clock like this. Count the steps with an `int`, and compute the time from the number of the step.

::: figure fig:tst-add-tenth {fig=f5-02-add-a-tenth width=1}
How far the sum is from the truth, when 0.1 is added up to 1000 times. The line bends where the sum passes 16 and 64. The gaps between the numbers of the machine become wider there, and each addition is rounded in a new way.
:::

After a thousand steps the sum is too small by $1.4 \times 10^{-12}$. The error grows slowly, and not even steadily. We cannot know it beforehand without doing the sum. What we do know is its size.

## Near enough {#sec:tst-near}

So we stop asking whether two numbers are equal. We ask whether they are near.

::: definition def:tst-near (Near) {lean="none: a definition, with nothing to prove"}
A number *got* is near a number *want*, if $|\text{got} - \text{want}| \le s \times |\text{want}|$. The number $s$ is a share, and it is called the relative **tolerance**: the difference that you accept. You fix it before you look at the answer.
:::

In Go it is one line. The function `math.Abs` gives a number without its sign:

```go file=examples/F5/near/near.go region=near
// Near says if got is as close to want as the share of want allows.
func Near(got, want, share float64) bool {
    return math.Abs(got-want) <= share*math.Abs(want)
}
```

With a share of $10^{-12}$ both of our sums are near:

```go file=examples/F5/cmd/02-tenths/main.go region=near
fmt.Println(near.Near(a+b, c, 1e-12), near.Near(sum, 1, 1e-12))
```

It prints `true true`.

Why a share and not a fixed difference? Many programs say "less than $10^{-9}$ apart is equal". @fig:tst-share shows what this does in chemistry, where numbers run from the solubility product of silver chloride to the grams in a tank. For the small number the fixed rule accepts twice as much. For the large number it complains about dust.

::: figure fig:tst-share {fig=f5-02-share-or-size width=1}
Two pairs of numbers, two rules. The large sum came from adding 0.1 a million times.
:::

A share has one weak place. If the wanted number is 0, then the share of it is 0 as well, and only an exact 0 is near. For a wanted zero you must say a size, with a unit: "the charge is zero within $10^{-9}$ mol".

## Which tolerance? {#sec:tst-which}

"Take $10^{-6}$" is what people do. It is better to have a reason, and you find it from two sides.

*From below:* the tolerance must be wider than what is always there. That is the rounding error of the machine, about $10^{-16}$ for one step and perhaps $10^{-13}$ after a long computation. If the wanted number was typed from a table, its own last digit counts as well. The value 249.677 is rounded to three decimals. It can be off by 0.0005, and this is a share of $2 \times 10^{-6}$.

*From above:* the tolerance must be narrower than the smallest mistake that you want to see. In a molar mass that is a lost hydrogen atom. For blue vitriol this is 1.008 of 249.677, a share of $4 \times 10^{-3}$. Two digits that changed places, 249.767 for 249.677, make a share of $3.6 \times 10^{-4}$.

Between $2 \times 10^{-6}$ and $3.6 \times 10^{-4}$ there is room. Anything in the middle will do, and you can say why.

::: figure fig:tst-tolerance {fig=f5-02-set-the-tolerance width=1 interactive=set-the-tolerance}
Five answers for the molar mass of blue vitriol. On the site you move the tolerance, and you see good answers fail on one side and bad ones pass on the other.
:::

::: pitfall pit:tst-widen (The lamp is red, so I widen the tolerance)
Late in the evening a lamp is red, and the numbers look nearly the same. You make the tolerance ten times wider, and the lamp is green. What did you learn? Nothing, and you paid for it with your test.

Find out first where the difference comes from. If it is rounding, you can say so and choose a new tolerance with a new reason. If it is one hydrogen atom, you were about to hide it.
:::

A test of a program is not a test of a measurement. The tolerance of a computed molar mass has nothing to do with your balance. If a weighed mass comes in, you need its uncertainty, and this is the work of the volume on measurement (@sec:rep-spare-digits says how many digits to carry along).

## When the box is too small {#sec:tst-too-large}

An `int` has no rounding error. It is exact up to its end, and then something worse happens.

::: example ex:tst-too-large (The product that turned over)
In how many orders can 21 bottles stand on a shelf? The answer is $1 \times 2 \times 3 \times \dots \times 21$. We let the program multiply, and print from 19 on:

```go file=examples/F5/cmd/02-factorial/main.go region=factorial
product := 1
for n := 1; n <= 22; n = n + 1 {
    product = product * n
    if n >= 19 {
        fmt.Println(n, product)
    }
}
```

```text
19 121645100408832000
20 2432902008176640000
21 -4249290049419214848
22 -1250660718674968576
```

For 20 bottles there are $2.4 \times 10^{18}$ orders. For 21 bottles there are fewer than none. The true value is $5.1 \times 10^{19}$. The largest whole number that fits into 64 bits is about $9.2 \times 10^{18}$, and the rest was cut away without a word.
:::

The rules of Go say that this is no error [@gospec2026]. The number turns over, like the counter in an old car that goes from 99999 to 00000. Here a minus sign gives it away. This was luck. For 23 bottles the program would say 8128291617894825984, with no minus sign, and this looks like any other large number. The true one is 3180 times larger (@fig:tst-turns).

::: figure fig:tst-turns {fig=f5-02-whole-number-turns-over width=1}
The product up to $n$ in a whole number of 64 bits. The last two points are wrong, and the program did not say so.
:::

What helps? A test at the edge (@alg:tst-choose), and a program that refuses what does not fit. The parser of Chapter 1 does this: it takes no number with more than six digits.

::: figure fig:tst-check-near {fig=f5-02-check-near width=1}
For the check: four answers, each with the wanted number, and one rule for all.
:::

::: check chk:nearly-the-same
1. Which of the four pairs in @fig:tst-check-near are near, with a share of one thousandth?
2. Why is `a+b == c` false for 0.1, 0.2 and 0.3, but true for 0.25, 0.5 and 0.75?
3. You test the molar mass of a protein, about 14 000 g/mol. The program may not lose one hydrogen atom. Between which two shares must the tolerance lie, if the wanted number has one decimal?
4. A program counts the molecules in a drop with an `int`. A drop of water has $1.7 \times 10^{21}$ of them. What do you expect?
:::
