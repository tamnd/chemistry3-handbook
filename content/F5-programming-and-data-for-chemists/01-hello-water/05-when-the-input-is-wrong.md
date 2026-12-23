---
title: When the input is wrong
---

Up to now every formula was good. In a stockroom they are not. Somebody types `NaCL` with a heavy finger, somebody forgets a bracket, and somebody else writes `Water`, because it is water. What should the program do?

The worst answer is a number. For `NaCL` a careless program could take the N, the a, the C and the L, find no L in its table, add 0 for it and print the mass of something. The second worst is the word "error".

## A sentence that helps {#sec:hlo-messages}

Put yourself on the other side. You typed 200 labels last night, and now the screen says "invalid input". Which of the 200? And what is wrong with it? @fig:hlo-three-messages shows three messages for the same mistake.

::: figure fig:hlo-three-messages {fig=f5-01-three-messages width=1}
Three messages for the input `NaCL`, and what each one tells: what was found, where it stands, and what was expected.
:::

A good message is short, and it follows a few rules. They are the same for a formula, for a file and for an instrument, and the whole volume keeps them.

::: algorithm alg:hlo-error (What a message has in it)
1. Say *what* was found, letter for letter, in quotation marks.
2. Say *where*, and count from 1, as a person counts.
3. Say what was *expected* in its place.
4. If you have a guess, give it as a question. Never mend the input in silence.
5. After an error, print no result.
:::

::: example ex:hlo-messages (Three bad inputs)
Go through each text with your finger, from the left, and stop at the first character that cannot be right.

In `NaCL` the first three characters are fine. Na is an element, and C is one too. At place 4 stands an L, a capital, so a new symbol begins there. No element has it. In `Ca(OH2` all characters are fine, one by one. The trouble shows only at the end, when a list is left on the pile. But the place that helps you is not the end. It is place 3, where the bracket was opened. In `Water` the first symbol would be `Wa`, and there is no such element.

The program says it like this:

```text
NaCL cannot be read: position 4: found "L", which is no element; did you mean "NaCl"?
Ca(OH2 cannot be read: position 3: this bracket is never closed
Water cannot be read: position 1: found "Wa", which is no element
```

For `Water` it has no question. It tries one small change here too, but `WAter` cannot be read either, and so it keeps silent.
:::

::: figure fig:hlo-finger {fig=f5-01-finger-at-the-fault width=1}
The finger on the first place that cannot be right. Everything before it was read without trouble.
:::

Why `NaCl` in the second half of the message, and as a question? The program tries one small change: it makes the letter at the fault small or large. If the whole formula can be read after that, it offers the result. It does not know what you meant. For `CO` with a small o it would stay silent, because `Co` is a good formula, and there is no fault to find.

::: figure fig:hlo-ask-back {fig=f5-01-ask-back width=1}
Two bad ways to treat a wrong label, and a good one. Only the last one leads to a label that is mended.
:::

The first way in @fig:hlo-ask-back is tempting. The program is almost sure, and the number would be right. But the label in the list stays wrong, and the next program gets it again. And "almost sure" is not good enough, when `Co` and `CO` are both possible.

## An error is a value {#sec:hlo-error-value}

How does a function tell the one who called it that it has failed? In Go it gives back two things: the result, and an `error`. If all went well, the second one is `nil`, which means "nothing here". The one who calls looks at the second thing first:

```text
atoms, err := formula.Parse(text)
if err != nil {
```

The sign `!=` means "is not equal to". So you read the second line as "if there is an error".

Before `Parse` reads a formula, it sends the characters through the function `fault`. This function goes once from the left to the right with the same three tracks as the railway. But it builds no list. It only looks for the first place that cannot be right. Here is the piece for a symbol:

```go file=examples/F5/formula/fault.go region=symbol
// faultInSymbol looks at the symbol at place i and at the number behind it.
func faultInSymbol(signs []rune, i int) (int, error) {
    name, next := symbol(signs, i)
    if !isElement(name) {
        return i, fmt.Errorf("position %d: found %q, which is no element%s",
            i+1, name, hint(signs, i))
    }
    return faultInNumber(signs, next)
}
```

Here the table of the elements is needed for the first time. `fmt.Errorf` makes an error out of a sentence. At `%d` it puts in a whole number, at `%q` a text in quotation marks, and at `%s` a text as it is. The first of the three is `i+1` and not `i`, because the program counts from 0 and you count from 1. The function `hint` makes the question at the end, or nothing.

And this is the piece for a closing bracket:

```go file=examples/F5/formula/fault.go region=close
// faultAtClose looks at a closing bracket. Opened has the places of the open ones.
func faultAtClose(place int, opened []int, empty bool) error {
    if len(opened) == 0 {
        return fmt.Errorf("position %d: found %q, but no bracket is open", place, ")")
    }
    if empty {
        return fmt.Errorf("position %d: found %q, but nothing stands in this bracket", place, ")")
    }
    return nil
}
```

The slice `opened` is a pile again. Each opening bracket puts its place on it, and each closing bracket takes one off. What lies there at the end was never closed, and the pile knows its place.

The full program has seventeen messages of this kind, sixteen in the file `examples/F5/formula/fault.go` and one in `Parse`. That is more text than the parser itself. It is often so. The good path is short, and the many ways to be wrong take the room.

## From atoms to a mass {#sec:hlo-mass}

The last step is the easiest. For each element take its mass as many times as the map says, and add. The masses are the standard atomic weights in their short form [@ciaaw2026], as in @def:awt-standard.

```go file=examples/F5/formula/formula.go region=mass
// Mass adds the masses of all atoms, in g/mol. It goes through the elements in the order
// of the periodic table, so that the same atoms always give the same sum.
func Mass(atoms map[string]int) (float64, error) {
    for name := range atoms {
        if !isElement(name) {
            return 0, fmt.Errorf("%q is no element", name)
        }
    }
    mass := 0.0
    for _, name := range Symbols {
        n := atoms[name]
        if n > 0 && weight[name] == 0 { // technetium, for example: all its atoms decay
            return 0, fmt.Errorf("%s has no standard atomic weight", name)
        }
        mass = mass + float64(n)*weight[name]
    }
    return mass, nil
}
```

Here is the place where the kindness of a map would do harm. If you ask `weight` for a name that it does not have, it answers 0, and the sum would simply be too small. So the function asks first.

Why does the order of the elements matter in a sum? In algebra it does not. In a computer a `float64` has room for about 16 digits, and each step is rounded there. A different order can change the last digit. Add up $\ce{Ca(OH)2}$ on a computer, and you can get this:

```text
74.09200000000001
```

The 1 at the end is no chemistry. It comes from the rounding inside the machine. We print three decimals with `fmt.Printf`, where `%.3f` means "a number with three digits after the point", and the stray digit is gone. We print three so that you can compare two sums, and not because the last one is known. The atomic weight of calcium is open by 0.004, and this already puts the third decimal of the mass in doubt (@sec:awt-molar-mass-line).

Now everything goes together. A list of four labels, one round, two questions about an error:

```go file=examples/F5/cmd/01-mass/main.go region=list
texts := []string{"H2O", "Ca(OH)2", "CuSO4·5H2O", "NaCL"}
for _, text := range texts {
    atoms, err := formula.Parse(text)
    if err != nil {
        fmt.Println(text, "cannot be read:", err)
        continue
    }
    mass, err := formula.Mass(atoms)
    if err != nil {
        fmt.Println(text, "cannot be weighed:", err)
        continue
    }
    fmt.Printf("%s %.3f g/mol %v\n", text, mass, atoms)
}
```

`continue` means: this one is done, go on with the next. So one bad label does not stop the other three. In the last line `%v` prints a value of any kind, here the map, and `\n` ends the line.

```text
$ go run ./F5/cmd/01-mass
H2O 18.015 g/mol map[H:2 O:1]
Ca(OH)2 74.092 g/mol map[Ca:1 H:2 O:2]
CuSO4·5H2O 249.677 g/mol map[Cu:1 H:10 O:9 S:1]
NaCL cannot be read: position 4: found "L", which is no element; did you mean "NaCl"?
```

Compare this with the first program. The mass of water has not changed. But the 2 comes from the formula now, and not from you.

## What the program does not know {#sec:hlo-no-chemistry}

Type `He(LiNe)2`, and the program prints 58.243 g/mol. It does not blink. No such substance exists, and none is to be expected, since helium and neon make no bonds with lithium in any bottle.

::: figure fig:hlo-program-sees {fig=f5-01-error-program-sees width=1}
What many people think of the program, and what it does.
:::

::: misconception mis:hlo-it-knows (The computer knows what I mean)
*The idea:* the program understands that OH is a group, that the 2 belongs to it and that a formula must make sense. If I write it a little wrongly, it will know what I want.

*What is true:* it follows the rules that somebody wrote, and nothing else (@sec:hlo-no-chemistry). Roy Pea looked at beginners from primary school to college, and he found the same kinds of mistakes in different computer languages. He traced them to one idea: that somewhere in the language there is a hidden mind that understands what the writer means [@pea1986].

Do the lab in this chapter once as the one with the rules, and you will feel the difference. You must not double the oxygen because you *know* it. You may do it only because rule 6 tells you.
:::

Is this a weakness? It is, and it is also the strength of the thing. A person who has typed 199 labels gets tired and reads what he expects. The program reads the last label in the same way as the first one. It is good at what you are bad at, and you are good at what it cannot do. Give it the rules, and keep the sense for yourself.

::: figure fig:hlo-check-message {fig=f5-01-check-message width=1}
For the check: four answers of four programs to the same wrong label.
:::

::: check chk:when-the-input-is-wrong
1. Order the four answers in @fig:hlo-check-message from the worst to the best. Why is the worst one worse than "error 22"?
2. What will our program say to `Oh`, to `CaOH)2` and to `[Co(NH3)6]Cl3`? Say for each what was found and at which place.
3. In a list stands `NO`, and the writer meant nobelium, whose symbol is No. Does our program help? What would you need to find such a mistake?
4. The function `Mass` gives an error for technetium. A colleague wants 0 there, "so that the list goes through". What do you say?
:::
