---
title: A program is a recipe
---

There is an old custom among people who learn a new computer language. The first program prints the words "hello, world" and does nothing else. The custom comes from a text on the language B by Brian Kernighan, written in 1972, and his book on the language C made it famous [@wikipediahelloworld2026]. We keep the custom and change the words. Our first program says hello to water, and it tells us something that we can check.

## Five lines for water {#sec:hlo-five-lines}

What would you write on a card, if a friend had to compute the molar mass of water and could do nothing but follow your card? Perhaps this: the substance is water. Hydrogen has 1.008. Oxygen has 15.999. Take the hydrogen two times and add the oxygen. Write down the result. That is a recipe, and that is a program. @fig:hlo-five-lines has the five sentences beside the five lines that say the same in Go.

::: figure fig:hlo-five-lines {fig=f5-01-five-lines width=1}
The recipe in words and in Go, line by line. The sign `:=` means: put what stands on the right into a box, and write the name on the left on this box.
:::

Here is the whole program. The first three lines are the same in nearly every program of this chapter.

```go file=examples/F5/cmd/01-water/main.go region=whole
package main

import "fmt"

func main() {
    name := "H2O"
    hydrogen := 1.008
    oxygen := 15.999
    mass := 2*hydrogen + oxygen
    fmt.Println(name, mass, "g/mol")
}
```

The line `package main` says that this text is a program that you can start. With `import "fmt"` you fetch a box of tools that others have written, here the tools for printing. The work stands between the curly brackets after `func main()`, and the computer does it from the top to the bottom. The star is the sign for times. `Println` prints what stands in its brackets, with a space between the parts, and then goes to a new line.

The whole program is in the folder `examples/F5/cmd/01-water` of the repository of this book. To run it you need the Go tools, which are free, and a window in which you can type commands. The page for beginners shows both [@gostart2026]. Go to the folder `examples` and type the first line. The second line is what comes back:

```text
$ go run ./F5/cmd/01-water
H2O 18.015 g/mol
```

::: example ex:hlo-water (The first run, checked by hand)
The program says 18.015. Should you believe it? Do the recipe on paper: $2 \times 1.008 = 2.016$, and $2.016 + 15.999 = 18.015$. The two agree.

This check looks silly for water. Keep it all the same. You know now that the program can multiply and add in the order that you meant. When the formula has forty atoms, you will want to know that.
:::

What happens between the text and the line that comes out? @fig:hlo-from-text shows it. The processor in your computer does not understand Go. A second program, the *compiler*, reads your text, checks it against the rules of the language and turns it into numbers that the machine can follow. The command `go run` does both: it calls the compiler, and then it starts the result.

::: figure fig:hlo-from-text {fig=f5-01-from-text-to-run width=1}
From a text to a line on the screen. If a rule of the language is broken, the compiler stops here and says so. Then nothing runs.
:::

## Change it {#sec:hlo-change-it}

The best way to understand a program is to change it a little and to say first what will happen. Take carbon dioxide. Which lines must change? The text, one of the two masses, and the sum. The rest stays. @fig:hlo-change shows both programs side by side.

::: figure fig:hlo-change {fig=f5-01-change-one-number width=1}
From water to carbon dioxide. Only the marked characters are new. The program prints 44.009 g/mol.
:::

Before you run it, compute: $12.011 + 2 \times 15.999 = 44.009$. The program prints `CO2 44.009 g/mol`. Notice that the name `hydrogen` had to go. The program would run just as well with the box still called `hydrogen` and 12.011 in it. The compiler does not mind. The next person who reads it does mind, and that person is often you.

## A box with a name {#sec:hlo-box}

A box with a name is called a *variable*, because you can put something new into it later. In Go each box has a kind, and the kind never changes. @fig:hlo-box shows three of them.

::: figure fig:hlo-box {fig=f5-01-box-with-a-name width=1}
Three boxes of three kinds. A number with a decimal point is a `float64`, a whole number is an `int`, a text is a `string`.
:::

You do not have to name the kind. Go looks at what you put in first: `n := 2` makes an `int`, `oxygen := 15.999` makes a `float64`, and `text := "H2O"` makes a `string`. To make a new box you write `:=`. To put something new into an old box you write `=` alone.

This line looks strange when you see it for the first time:

```text
n = n + 1
```

As an equation it is nonsense, since no number is one larger than itself. But it is no equation. It is an order, and you read it from right to left: take what is in the box `n`, add 1, put the result back into the box `n`. If 2 was in it, 3 is in it now.

::: pitfall pit:hlo-whole-numbers (Seven divided by two)
What does `7/2` give? In Go it is 3. Both numbers are of the kind `int`, so the answer is an `int` too, and what stands behind the decimal point is thrown away. The specification of the language says so [@gospec2026]. Write `7.0/2`, and it is 3.5.

No message warns you. A chemist who divides 7 g by 2 mL in this way gets a density that is wrong by a seventh. In this book masses, volumes and times are `float64`, and only things that you can count are `int`: atoms, characters, steps.
:::

The two kinds do not mix by themselves. If `atoms` is an `int` and `oxygen` is a `float64`, then `atoms*oxygen` is refused. You must say that you mean it: `float64(atoms)*oxygen`. A bare number, like the 2 in our sum, has no box and no kind yet, and it fits itself to its neighbour.

## Break it {#sec:hlo-break-it}

You learn more from a broken program than from a good one, as long as you broke it on purpose. We broke ours three times. Guess each time what happens, and then read on.

*First, a line is missing.* We take away the line with the mass of oxygen. The compiler stops:

```text
a/main.go:8:23: undefined: oxygen
```

We keep the broken copies in the folders `a` and `b`. The compiler names the file, the line and the place in the line, and then what it did not find. Nothing is printed, no mass, no half of a mass.

*Second, a box that nobody uses.* We write one line more, `carbon := 12.011`, and use it nowhere:

```text
b/main.go:9:2: declared and not used: carbon
```

Is that a fault? The program could run. But a box that is filled and never opened is often a sign that you wrote one name and meant another. So Go does not let it pass.

*Third, we forget the 2.* The fourth line is now `mass := hydrogen + oxygen`:

```text
H2O 17.007 g/mol
```

This is the dangerous one. No message, no red line, only a number with three neat decimals beside the formula of water. The compiler knows the rules of Go. It has no idea what water is. Whether the sum is the right sum is your part of the work.

::: figure fig:hlo-check-prints {fig=f5-01-check-what-prints width=1}
For the check: four short programs. Text stands between quotation marks. With two texts the sign `+` writes the second one behind the first.
:::

::: check chk:a-program-is-a-recipe
1. What does each of the four programs in @fig:hlo-check-prints print?
2. Which lines of the first program would you change for methane, $\ce{CH4}$, and what comes out?
3. A friend writes `atoms := 2` and `hydrogen := 1.008`, and then `mass := atoms * hydrogen`. The compiler refuses it. Which kinds do the two boxes have, and how does she mend the line?
4. The compiler finds no fault in a program. What do you know now, and what do you not know?
:::

Our program knows the formula of water only as a text to print. The 2 in the sum came from you. Next the program shall find it by itself.
