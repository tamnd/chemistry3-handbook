---
title: Chance from a rule
---

You want 30 molecules to act by chance, and you have a machine that knows no chance. What can you do?

You can do what a child does with a counting rhyme. The rhyme is fixed, and still nobody at the start knows who will be out. So take a rule that is easy to follow and hard to see through.

## Sixteen numbers with a pencil {#sec:rnd-wheel}

Think of a wheel with 16 places, from 0 to 15. You stand on 7. Multiply by 5, and add 3. That is 38. The wheel has only 16 places, so go round twice, which takes away 32, and stop at 6. This is your next number. Now do the same with 6: $5 \times 6 + 3 = 33$, and the rest is 1. Then $5 \times 1 + 3 = 8$. Then 43, and the rest is 11.

::: figure fig:rnd-wheel {fig=f5-10-wheel-of-sixteen width=1}
The wheel with 16 places. Each line goes from a number to the next one, by the rule "times 5, plus 3, keep the rest". The first four steps are strong. The path meets each place once and comes back to 7.
:::

::: algorithm alg:rnd-remainder (The next number)
You need three fixed numbers: a factor $a$, a number $c$ to add, and the size $m$ of the wheel. Begin with any number from 0 to $m - 1$.

1. Multiply the last number by $a$ and add $c$.
2. Divide by $m$. The rest is the next number.
3. If you need a number between 0 and 1, divide the rest by $m$.
4. Go back to step 1 with the new number.
:::

In one line the rule is $x_\mathrm{next} = (a\,x + c) \bmod m$. The short word "mod" means: keep the rest of the division.

::: example ex:rnd-sixteen (Once around the wheel)
With $a = 5$, $c = 3$ and $m = 16$ the rule goes from 7 to

6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4

and then back to 7. Each number from 0 to 15 has come once. Take the last step yourself: $5 \times 4 + 3 = 23$, and the rest is 7. From then on the same row comes again, because the rule knows nothing but the last number.
:::

Would you have guessed that 15 comes after 12? Most people see no order in this row. But there is no luck in it. You can work it out again tomorrow, and a friend in another country gets the same row.

::: definition def:rnd-pseudorandom (Pseudorandom number) {lean="none: a definition, with nothing to prove"}
A **pseudorandom number** comes from a fixed rule and is made to behave like a number drawn by chance. The next number is certain for anybody who knows the rule and where it stands. For everybody else it is as good as a throw.
:::

The rule fits into one line of Go. The sign `%` gives the rest of a division of whole numbers.

```go file=examples/F5/dice/dice.go region=next
// Next gives the number that comes after last: multiply by a, add c, and keep the
// rest of the division by m.
func Next(last, a, c, m int) int {
    return (a*last + c) % m
}
```

A short program goes round the wheel until it meets a number for the second time. The map `seen` remembers where it has been.

```go file=examples/F5/cmd/10-rule/main.go region=round
func round(start, a, c, m int) {
    seen := map[int]bool{}
    number := start
    for !seen[number] {
        fmt.Print(number, " ")
        seen[number] = true
        number = dice.Next(number, a, c, m)
    }
    fmt.Println("and then", number, "again")
}
```

The whole program is in the folder `examples/F5/cmd/10-rule` of the repository of this book, and the functions of this chapter are in `examples/F5/dice`. Run it from the folder `examples`. The first line has our rule. In the second line the factor is 4 in place of 5.

```text
$ go run ./F5/cmd/10-rule
7 6 1 8 11 10 5 12 15 14 9 0 3 2 13 4 and then 7 again
7 15 and then 15 again
```

## Rules that fail {#sec:rnd-bad-rules}

Look at the second line of the output. It breaks after one step. From 7 the rule goes to $4 \times 7 + 3 = 31$, which leaves 15. And from 15 it goes to 63, which leaves 15 again. The wheel is stuck. A program that asks this rule for a chance gets the same number for ever.

::: figure fig:rnd-bad-wheel {fig=f5-10-bad-wheel width=1}
Two rules that look as good as ours. On the left the factor is 4, and every start ends at 15 after two steps at most. On the right the factor is 3 and nothing is added. From 7 the path runs through four places only.
:::

So the three numbers must be chosen with care, and a longer wheel is not enough. The next fault is harder to see. Take a wheel with 256 places, with the same factor 5. It meets all 256 numbers before it begins again. Now use the numbers in pairs, one as the place to the right and the next one as the place upwards, to throw points into a square.

::: figure fig:rnd-planes {fig=f5-10-pairs-in-planes width=1}
256 points in a square, each made of two numbers that follow one another. On the left they come from a wheel with 256 places and the factor 5, and they lie on five lines. On the right they come from the dice of the Go library.
:::

The points on the left stand in line like the trees of an orchard. The reason is in the rule: the second number is five times the first, plus a little, less the rounds. If you had used these points to throw molecules into a box, most of the box could never have been hit. Each number for itself looked fine. The fault was in the pairs.

::: pitfall pit:rnd-own-dice (Dice of your own make)
A rule that you invent on a free afternoon nearly always has such a fault, and your results will not tell you. Use the wheel to understand the idea. For real work take the dice of a library that many people have tested.
:::

## A start that you can write down {#sec:rnd-seed}

The library of Go has good dice. They stand in the package `math/rand/v2`, and the kind that we use is called PCG. Its heart is our rule: multiply, add, keep the rest. But its wheel has $2^{128}$ places, a number with 39 digits, and before a number is given out its digits are stirred once more [@goblogchacha2024; @gorand2026]. If you drew a billion numbers each second, you would need far more than the age of the universe to come round.

The dice still need a place to begin.

::: definition def:rnd-seed (Seed) {lean="none: a definition, with nothing to prove"}
The **seed** is the number that sets the place where a pseudorandom row begins. The same rule with the same seed gives the same row.
:::

```go file=examples/F5/dice/dice.go region=seeded
// New gives dice that begin at the seed.
func New(seed uint64) *rand.Rand {
    return rand.New(rand.NewPCG(seed, 0))
}
```

Here is one new word of the language. The type `*rand.Rand` stands for a set of dice, and the star says that all functions that get it throw the *same* dice, so that no number is used twice. We call it `r` and hand it on to each function that needs chance:

```text
r := dice.New(10)
fmt.Println(r.Float64())
```

Each call of `r.Float64()` gives the next number, from 0 up to but not including 1. In all programs of this chapter the seed is 10. That is because this is Chapter 10, and we did not look for a nicer one. The next program prints six numbers for three seeds, and the first two seeds are equal.

```go file=examples/F5/cmd/10-seed/main.go region=seeds
    for _, seed := range []uint64{10, 10, 11} {
        r := dice.New(seed)
        fmt.Print("seed ", seed, ":")
        for i := 0; i < 6; i++ {
            fmt.Printf(" %.4f", r.Float64())
        }
        fmt.Println()
    }
```

```text
$ go run ./F5/cmd/10-seed
seed 10: 0.7850 0.0593 0.1476 0.8311 0.4192 0.4682
seed 10: 0.7850 0.0593 0.1476 0.8311 0.4192 0.4682
seed 11: 0.5345 0.2059 0.0267 0.8158 0.2061 0.5259
```

::: figure fig:rnd-same-seed {fig=f5-10-same-seed-same-story width=1}
Thirty copies of a molecule, followed for an hour with three sets of dice. Two sets have the seed 10, and their stairs lie on one another to the last step. The third has the seed 11 and tells another story of the same molecule.
:::

This is a gift, and not a fault. If your program shows something odd at the 300th molecule, you can go back and look at the 300th molecule again. And if you write the seed beside your result, any person can get your result to the last digit. So a program of this book prints its seed first. The makers of Go give the same advice for tests that use chance: print the seed, so that a test that failed can be run again [@goblogrand2024].

There is one use for which these dice are wrong. Whoever sees some of the numbers can work out the next ones. For passwords and keys a computer needs other dice, and the library says so [@gorand2026].

## Which row is made up? {#sec:rnd-three-rows}

::: figure fig:rnd-three-rows {fig=f5-10-true-coin-or-rule width=1}
Three rows of thirty throws, with a black square for 1 and a white one for 0. One row comes from the good dice with the seed 10: 1 if the number is under one half. One comes from the wheel with 16 places: 1 if the number is odd. One was typed by the writer of this chapter, who tried to look like a coin. Which is which?
:::

Look at the longest piece of equal squares in each row. Row C goes 1, 0, 1, 0 without end, because in our small wheel odd and even numbers take turns. That is the wheel. Row A has nowhere more than two equal squares in a row. It is the one that was made up. Row B has pieces of four, and it looks as if something were wrong with it. It is the row of the good dice.

::: example ex:rnd-runs (Five in a row)
There are $2^{30}$, or 1,073,741,824, different rows of 30 throws, and with a fair coin each has the same chance. How many of them have at least five equal sides in a row somewhere? You need not write them all down. You can count from throw to throw how many rows end with a piece of one, two, three or four equal sides, and drop each row in which a fifth comes.

The count says that 62.6 percent of all rows have a piece of five or more. A piece of four or more is in 90 percent of them. The third answer of the prediction, 60 percent, was the right one.
:::

People who make up chance change sides too often. They feel that after three heads a tail is due. The coin does not feel this, and neither does a molecule. You will meet this feeling again in @sec:rnd-no-memory.

::: check chk:chance-from-a-rule
1. In @fig:rnd-check-rule the rule is "times 5, plus 1, keep the rest of the division by 8", and you stand on 3. What are the next three numbers?
2. How many different numbers can a wheel with $m$ places give before it must begin again?
3. Two people run the same program with the same seed on two computers. One finds 14 copies left, the other 17. What do you conclude?
4. A friend says: "My numbers are random, because I took the clock as the seed." What is random in his row, and what is not?
:::

::: figure fig:rnd-check-rule {fig=f5-10-check-rule width=0.8}
For the first question. The wheel has eight places, and the first number is 3.
:::

Now you have dice. Let us give them to thirty molecules.
