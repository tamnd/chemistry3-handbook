---
title: The pile of open brackets
---

Pull the strip of $\ce{Ca(OH)2}$ through the slit again, and this time keep a sheet of paper beside it. When a symbol comes, you write it down. Calcium, one. Then the bracket opens. Oxygen, one. Hydrogen, one. The bracket closes, and a 2 appears. Now you must double the oxygen and the hydrogen, and *not* the calcium. But all three stand on the same sheet, one under the other. Which of them came after the bracket?

You need two sheets. That is the whole idea of this section.

::: figure fig:hlo-two-looks {fig=f5-01-what-you-see width=1}
Your look at the label, and the look of the program after four characters. The O already lies in a list of its own.
:::

## A list for each bracket {#sec:hlo-pile}

When a bracket opens, take a fresh sheet and put it on top of the old one. Write only on the top sheet. When the bracket closes, take the top sheet off, and add what is on it to the sheet below, as many times as the number says. @fig:hlo-pile-grows does it with $\ce{Al2(SO4)3}$. We draw the sheets as saucers, because in the lab you will do it with real ones.

::: figure fig:hlo-pile-grows {fig=f5-01-pile-grows width=1}
The pile for $\ce{Al2(SO4)3}$ in six pictures. Under each stands what was read. The bracket puts a saucer on top, and the closing bracket takes it away.
:::

Try the next two steps yourself before you read them. The fifth picture has Al 2 below, and S 1 and O 4 on top. Now `)3` comes. The top list goes away, and three times S 1 and O 4 go into the list below: S 3 and O 12. The answer is Al 2, S 3, O 12.

::: definition def:hlo-stack (Stack) {lean="none: a definition, with nothing to prove"}
A *stack* is a pile on which you put things only on the top and take them only from the top. What was put down last is taken away first.
:::

The idea is older than most computers. Alan Turing described it in 1946 and used the words "bury" and "unbury". In 1955 Klaus Samelson and Friedrich Bauer in Munich had the same idea and called the thing a cellar [@wikipediastackdatatype2026]. None of them thought of chemistry. But each had to finish something inside before he could go on with what was outside, and a bracket asks for the same.

Now the rules. They are for one group, a formula without a dot. Somebody who knows no chemistry can follow them.

::: algorithm alg:hlo-parse (Atoms from a formula)
1. Begin with one empty list. It lies at the bottom of the pile.
2. *Capital letter:* if a small letter stands behind it, take it too. That is a symbol.
3. *Digits behind a symbol or behind a closing bracket:* read them all as one number. If there is no digit, the number is 1.
4. *Symbol with its number:* add it to the top list.
5. *Opening bracket:* put a new, empty list on top.
6. *Closing bracket:* take the top list off, and add it to the list below as many times as its number says.
:::

When the formula is over, one list is left, and this list is the answer. A program that reads a text by such rules and says how its parts belong together is called a **parser**.

::: figure fig:hlo-railway {fig=f5-01-railway width=1}
The rules as a railway. Each character sets the switch, and each track leads back to the next character.
:::

::: figure fig:hlo-run-the-pile {fig=f5-01-run-the-pile width=1 interactive=run-the-pile}
$\ce{Ca(OH)2}$ after five characters. The program has met the H, and it does not know yet that it counts two. On the site you go forwards and backwards through three formulas.
:::

## Seven characters, two answers {#sec:hlo-two-answers}

::: example ex:hlo-calcium-hydroxide (The label from the shelf)
Follow the rules with $\ce{Ca(OH)2}$. The top list stands on the right.

| Read | Rule | The pile, from below to the top |
| ---- | -- | ------------------------ |
| nothing | 1 | empty |
| `Ca` | 2, 3, 4 | Ca 1 |
| `(` | 5 | Ca 1 / empty |
| `O` | 2, 3, 4 | Ca 1 / O 1 |
| `H` | 2, 3, 4 | Ca 1 / O 1, H 1 |
| `)2` | 3, 6 | Ca 1, O 2, H 2 |

So the mass is $40.078 + 2 \times 15.999 + 2 \times 1.008 = \qty{74.092}{g/mol}$.
:::

Now think of a person who writes this program without a pile, in a hurry. His rule is: a number counts for the atom before it. That is true in $\ce{H2O}$, in $\ce{CO2}$ and in sugar. So he tests it with these three, and it works. In $\ce{Ca(OH)2}$ the atom before the 2 is the hydrogen. His program finds Ca 1, O 1, H 2 and prints 58.093 g/mol.

::: figure fig:hlo-last-atom {fig=f5-01-last-atom-only width=1}
Two rules for one number. The masses of both answers are drawn with one scale. The wrong bar lacks one oxygen atom, 15.999 g for each mole.
:::

Look at the two numbers without the figure: 58.093 and 74.092. Both have five digits. Both have the right unit. Nothing in the wrong one looks wrong.

::: misconception mis:hlo-it-runs (It runs, so it is right)
*The idea:* the program ran to its end and printed a number. If there were a mistake, the computer would have found it.

*What is true:* the compiler finds what breaks the rules of the language. The rule "a number counts for the atom before it" breaks no rule of Go. It breaks a rule of chemistry, and only a person, or a test that a person wrote, can find that (@sec:hlo-two-answers). A weighed portion that rests on 58.093 has 22 percent less calcium hydroxide than planned. Chapter 2 is about tests that catch such numbers.
:::

## The pile in Go {#sec:hlo-pile-in-go}

First we need a list in which each element has its count. A row of numbers will not do, since we want to ask "how many O?" and not "what stands at place 2?". Go has a *map* for this: on the left a name, on the right a number.

::: figure fig:hlo-map {fig=f5-01-map-of-counts width=0.8}
A map with three entries. If you ask for a name that is not in it, the answer is 0.
:::

You write `atoms["O"]` to ask for the number of oxygen atoms, and `atoms["O"] = 12` to put it in. A name that was never put in gives 0, and no error [@gospec2026]. For counting atoms this is just right. There are zero atoms of copper in aluminium sulfate, and the first oxygen can be added to nothing without a special case. Later we will meet a place where the same kindness does harm.

The first function adds one list to another, `n` times. That is the second half of rule 6, and rule 4 as well, if the list has only one symbol in it.

```go file=examples/F5/formula/formula.go region=add
// add puts the atoms of one list into another one, n times.
func add(into, from map[string]int, n int) {
    for name, count := range from {
        into[name] = min(into[name]+n*count, tooMany)
    }
}
```

`for name, count := range from` goes through all entries of a map. It gives them in no fixed order, and here the order does not matter. The word `min` takes the smaller of two numbers. We need it because a person can type $\ce{H999999}$ in brackets in brackets, and at some size a whole number has no more room and jumps below zero. So the counting stops at a million million atoms, and the program says so later.

And here is the parser itself. It is the longest listing of the chapter. Read it with the railway beside you. The word `case` stands at the beginning of each track.

```go file=examples/F5/formula/formula.go region=group
// group reads from place i to the next dot or to the end.
// It gives the atoms and the next place.
func group(signs []rune, i int) (map[string]int, int) {
    pile := []map[string]int{{}} // one list, and it is empty
    for i < len(signs) && !isDot(signs[i]) {
        top := pile[len(pile)-1]
        switch signs[i] {
        case '(': // a new list on the pile
            pile = append(pile, map[string]int{})
            i = i + 1
        case ')': // take the list off, n times into the one under it
            n, next := number(signs, i+1)
            pile = pile[:len(pile)-1]
            add(pile[len(pile)-1], top, n)
            i = next
        default: // a symbol and its number
            name, after := symbol(signs, i)
            n, next := number(signs, after)
            add(top, map[string]int{name: 1}, n)
            i = next
        }
    }
    return pile[0], i
}
```

The pile is a slice of maps. The one at the end of the slice is the top. There are `len(pile)` lists, and the first one has the number 0, so the top has the number `len(pile)-1`. That is the slip of one again, and this time we do it right. `append` puts a list on the pile. `pile[:len(pile)-1]` is the pile without its last list. `default` is the track for everything else.

Follow the line for `)` with $\ce{Ca(OH)2}$. The top list has O 1 and H 1, and the box `top` still holds it after it is off the pile. `number` reads the 2. Then `add` puts O 1 and H 1 two times into the list below. No line of this program says "hydroxide".

A program that calls all of this and prints with three decimals gives:

```text
Ca(OH)2 74.092 g/mol map[Ca:1 H:2 O:2]
```

When a map is printed, the names come in the order of the alphabet.

## Boxes in boxes {#sec:hlo-nested}

What about a bracket inside a bracket? The formula $\ce{((CH3)3Si)2O}$ is one of a silicon compound with two equal halves. We wrote no rule for this case. Do we need one?

::: figure fig:hlo-nested {fig=f5-01-brackets-in-brackets width=1}
Brackets in brackets are boxes in boxes. The inner box counts three times, and the outer one two times.
:::

No. The second bracket puts a third list on the pile. The first closing bracket takes this one off and adds it three times to the list below it, where the silicon will come. The next closing bracket does the same with the 2. In the end there are 6 C, 18 H, 2 Si and 1 O. The rules never say how high the pile may be. A person with a pencil gets tired at the third bracket. The six rules do not.

Why is this right? Because the masses add up in the same way.

::: law law:hlo-sum-of-parts (The sum of the parts) {lean="none: it follows from adding in groups, as the text shows"}
The molar mass of a formula is the sum of the molar masses of its parts. A number behind a bracket multiplies the mass of each part in the bracket.
:::

It is the rule that you know from algebra, $n\,(a + b) = n\,a + n\,b$, and the bracket in a chemical formula obeys it. So you can go two ways and must arrive at the same number: first count all the atoms and then weigh them, or first weigh the group and then multiply. For $\ce{Ca(OH)2}$ the second way gives $40.078 + 2 \times 17.007 = 74.092$. If two ways with different steps give one number, a mistake would have to be made twice to hide.

The law speaks of mass, and of no other property. The volume of a salt is not the sum of the volumes of its parts, and its colour is no sum of colours.

::: figure fig:hlo-check-pile {fig=f5-01-check-pile width=1}
For the check: four states of the pile for $\ce{Mg(OH)2}$. One of them cannot come out of the rules.
:::

::: check chk:the-pile-of-open-brackets
1. Which state in @fig:hlo-check-pile is wrong? Which rule was broken?
2. Do $\ce{(NH4)2CO3}$ with a pencil. How many lists lie on the pile when the C is read?
3. How high does the pile get for $\ce{((CH3)3Si)2O}$, and for a formula without brackets?
4. The rule "a number counts for the atom before it" is wrong. Name two formulas from a kitchen or a school shelf for which it gives the right answer all the same.
:::
