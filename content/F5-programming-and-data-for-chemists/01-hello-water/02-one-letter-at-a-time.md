---
title: One letter at a time
---

Give a pupil the text `C12H22O11`, and he reads "twelve carbon, twenty-two hydrogen, eleven oxygen". He did two things at once. He cut the text into pieces, and he said what the pieces mean. A program is written more easily if these are two steps. This section does the cutting.

## Five baskets {#sec:hlo-five-baskets}

What can stand in a formula at all? Take any label from the shelf and sort its characters. You need only five baskets, as in @fig:hlo-kinds.

::: figure fig:hlo-kinds {fig=f5-01-kinds-of-characters width=1}
Five kinds of characters, and the work that each kind does in a formula.
:::

To a computer, a character is a number. A long list that all computers share gives a number to each letter of each alphabet. `A` has the number 65, `B` has 66, and `Z` has 90. The capitals stand in a row without a gap, so a program can ask whether a character lies between `A` and `Z`. The small letters have a row of their own, and so have the digits. Go has a kind for such a number and calls it `rune`. One character of a text goes into quotation marks with one stroke: `'A'`.

This is the first listing that is not a whole program. It has four small helpers, one for each question that we will ask.

```go file=examples/F5/formula/signs.go region=kinds
func isCapital(r rune) bool { return 'A' <= r && r <= 'Z' }
func isSmall(r rune) bool   { return 'a' <= r && r <= 'z' }
func isDigit(r rune) bool   { return '0' <= r && r <= '9' }
func isDot(r rune) bool     { return r == '·' || r == '*' }
```

A *function* is a recipe with a name. Between the round brackets stands what goes in, here one character with the name `r`. Behind them stands the kind of what comes out. A `bool` is an answer to a question, yes or no, and Go writes `true` or `false`. The sign `&&` means "and", `||` means "or", and `==` asks whether two things are equal. So `isCapital('H')` is true, and `isCapital('a')` is false.

These functions live in the folder `examples/F5/formula`. The programs that you start are short, and they call the functions from there.

## One atom or two {#sec:hlo-one-or-two}

Now back to the guess. `CO` is carbon monoxide, a gas that kills without a smell. `Co` is cobalt, a grey metal. To you the two texts look different at a glance. The program has to find the difference in one place, at the second character.

::: figure fig:hlo-co-and-co {fig=f5-01-co-and-co width=1}
Two substances and two texts that differ by the size of one letter. In `CO` the second letter begins something new. In `Co` it belongs to the letter before it.
:::

The rule has one sentence: *a capital begins a symbol, and a small letter that follows belongs to it.* The people who made the symbols of the elements chose them in such a way that this is enough (@sec:sym-case). Nobody has to know a table of elements to cut a formula.

::: definition def:hlo-token (Token) {lean="none: a definition, with nothing to prove"}
A **token** is the smallest piece of a text that has a meaning of its own for the program that reads it. In a formula the tokens are the symbols, the whole numbers, the two brackets and the dot.
:::

`CO` has two tokens, `C` and `O`. `Co` has one. And `C12H22O11` has nine characters but six tokens. Now you know why the word is useful: a character is what the program sees, and a token is what it can work with.

Here is the rule in Go. The function gets all the characters of the formula and the place where the symbol begins.

```go file=examples/F5/formula/signs.go region=symbol
// symbol reads the symbol that begins at place i: a capital, and a small letter
// when one follows. It gives the symbol and the next place.
func symbol(signs []rune, i int) (string, int) {
    next := i + 1
    if next < len(signs) && isSmall(signs[next]) {
        next = next + 1
    }
    return string(signs[i:next]), next
}
```

There are some new signs in it, and all of them come again later. `[]rune` is a row of characters, and a row is called a *slice* in Go. `signs[i]` is the character at place `i`. The first place has the number 0, not 1, so the seven characters of $\ce{Ca(OH)2}$ stand at the places 0 to 6. That takes some days to get used to. `len(signs)` is the number of characters. `signs[i:next]` is the part from place `i` up to the place before `next`.

Follow it with `Co`. The symbol begins at place 0, so `next` is 1. There are two characters, and 1 is less than 2, so there is a character at place 1. It is an `o`, a small letter. So `next` becomes 2. The function gives back the text from 0 up to before 2, and that is `Co`, and it gives the place 2, where the reading goes on. With `CO` the character at place 1 is no small letter, and what comes back is `C` and 1.

A function that gives back two things is common in Go. Here the second one is a kind of bookmark. Without it, the next function would not know where to begin.

Look at the question `next < len(signs)` once more. Why is it there? In `H2O` the last symbol is an O, and nothing stands behind it. A program that looks there all the same is stopped in the middle of its run. So we ask first whether there is a next character, and only then what it is. The sign `&&` keeps this order.

## Round and round {#sec:hlo-round}

A formula has many characters, and we do not want to write a line for each. The same work comes back again and again: look, act, go on. @fig:hlo-loop shows this round, and in Go the word for it is `for`.

::: figure fig:hlo-loop {fig=f5-01-loop-as-a-round width=0.9}
A round. As long as there is one more character, the program looks at it, acts, and goes on to the next place.
:::

The line `for i < len(signs) {` says: as long as `i` is less than the number of characters, do what stands between the curly brackets, and then ask again. There must be a line inside that makes `i` larger. If you forget it, the program looks at the same character until you lose your patience and stop it.

The first use is a number. How do the characters `2` and `2` become twenty-two? Not by adding them, for that would give four. The first 2 is worth ten times more as soon as a second digit follows. So the rule is: *ten times what you have, plus the new digit*. Do it on paper with 137. You have 0, then 1, then 13, then 137.

::: figure fig:hlo-number {fig=f5-01-number-from-digits width=1}
Two digits become one number. The letter behind them ends it.
:::

```go file=examples/F5/formula/signs.go region=number
// number reads the digits that begin at place i, and gives the number and the next place.
// Where no digit stands, the number is 1.
func number(signs []rune, i int) (int, int) {
    if i == len(signs) || !isDigit(signs[i]) {
        return 1, i
    }
    n := 0
    for i < len(signs) && isDigit(signs[i]) {
        n = 10*n + int(signs[i]-'0')
        i = i + 1
    }
    return n, i
}
```

The first lines are chemistry. In $\ce{H2O}$ no digit stands behind the O, and every chemist reads this as one oxygen atom. So the function says 1 when it finds no digit, and the place does not move. The sign `!` means "not".

The strange piece is `int(signs[i]-'0')`. The character `2` is not the number 2. In the long list it has the number 50, and the character `0` has 48. The digits stand in a row, so $50 - 48 = 2$ is what we want. The word `int` makes an ordinary whole number out of it.

## The whole cut {#sec:hlo-cut}

Now the round, the symbol and the number go together. At each place the program asks which kind of character stands there. A capital: read a symbol. A digit: read a number. Anything else, a bracket or a dot, is a piece of its own.

```go file=examples/F5/formula/signs.go region=cut
// Cut cuts a formula into its pieces: symbols, numbers, and single signs for the rest.
func Cut(text string) []string {
    signs := []rune(text)
    pieces := []string{}
    i := 0
    for i < len(signs) {
        next := i + 1
        switch {
        case isCapital(signs[i]):
            _, next = symbol(signs, i)
        case isDigit(signs[i]):
            _, next = number(signs, i)
        }
        pieces = append(pieces, string(signs[i:next]))
        i = next
    }
    return pieces
}
```

With `[]rune(text)` the text becomes a row of characters. `[]string{}` is a row of texts, and it is still empty. `append` puts one more piece at its end. `switch` goes through its cases from the top and takes the first one that is true. The low line `_` stands for "I do not need this one": here we want only the bookmark, and not the symbol or the number itself.

A short program calls `Cut` with sugar and prints the pieces:

```text
$ go run ./F5/cmd/01-cut
1 C
2 12
3 H
4 22
5 O
6 11
```

::: figure fig:hlo-cut {fig=f5-01-cut-the-formula width=1 interactive=cut-the-formula}
Where the program cuts and where it does not. On the site you set the scissors at each place of four formulas.
:::

## The slip of one {#sec:hlo-slip}

One of the most common mistakes in all programs is to be wrong by one place. Suppose that somebody writes the round like this:

```text
for i < len(signs)-1 {
```

He thinks: the places begin with 0, so the last one is `len(signs)-1`, and there I stop. The first half is true. But "less than" already leaves the end out, and now one place too many is gone. He tries it with sugar, and all six pieces come out. It works! Then somebody types $\ce{H2O}$, and the oxygen is gone.

::: figure fig:hlo-slip {fig=f5-01-slip-of-one width=1}
The slip of one. Sugar ends with a number of two digits. The program begins to read it in time and takes both digits, so the fault does not show.
:::

Why does sugar hide the fault? When the program stands at place 7, it reads the number 11 with both digits, and there the formula ends by itself. With water the last piece has only one character, and the round ends just before it.

One example that works proves very little. You need the small cases and the ones at the edge: a formula with one character, one that ends with a capital, one that ends with a digit. Chapter 2 makes a habit out of this.

::: figure fig:hlo-check-cut {fig=f5-01-check-cut width=0.8}
For the check: a formula with seven characters.
:::

::: check chk:one-letter-at-a-time
1. Cut the formula in @fig:hlo-check-cut into its tokens. How many characters are there, and how many tokens?
2. What does `Cut` make of the texts `NaCl`, `NACL` and `nacl`? No element table is needed.
3. Follow `number` with the digits of $\ce{C60}$. Write down `n` after each round.
4. You take out the question `next < len(signs)` from the function `symbol`. For which of these formulas does the program get into trouble: `CO2`, `CaO`, `NaCl`?
:::

We have the pieces. But the 2 behind the bracket is still only a piece, and nobody has told it what it counts.
