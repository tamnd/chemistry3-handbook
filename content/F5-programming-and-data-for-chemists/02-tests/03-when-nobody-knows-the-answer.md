---
title: When nobody knows the answer
---

A test needs an answer that is known from elsewhere. For the mass of sugar you can take a pencil. But you will write programs because nobody knows the answer yet. What do you compare with then?

You never know nothing. You do not know the number, but you know things *about* the number. You know what may not change, and where the answer must end up, and what has to be twice as large if something else is twice as large. Each of these is a test.

## Four questions {#sec:tst-four-questions}

::: figure fig:tst-four {fig=f5-02-four-questions width=1}
Four questions for a program without a table of answers. Each one gives tests.
:::

You can put the four questions of @fig:tst-four to every program of this volume, and we shall do so. This section takes them one after the other. People who test programs for biology have the same trouble, and they have written about it: they do not ask if one answer is right, but if two answers fit together [@chen2009].

## What must stay the same? {#sec:tst-same}

No reaction makes or destroys an atom (@law:eqp-conservation). So whatever a program does with an equation, the atoms before and after must agree. Our parser can count both sides. It has no list of right equations, and it does not need one.

First we need a box for one substance with the number that stands before it. Then we add the atoms of a whole side:

```go file=examples/F5/equation/equation.go region=atoms
// Part is one substance of an equation, with the number that stands before it.
type Part struct {
    N    int
    Text string
}

// Atoms counts the atoms of all parts of one side.
func Atoms(parts []Part) (map[string]int, error) {
    total := map[string]int{}
    for _, part := range parts {
        atoms, err := formula.Parse(part.Text)
        if err != nil {
            return nil, err
        }
        for name, count := range atoms {
            total[name] = total[name] + part.N*count
        }
    }
    return total, nil
}
```

The parser of Chapter 1 does the reading. The inner round takes each element of one substance, multiplies its count by the number in front and adds it to the list of the side.

::: example ex:tst-atoms-stay (Propane and four oxygen molecules)
In a gas cooker propane burns. A list of equations, typed by somebody late at night, has this one:

<!-- chb:allow Q002 the text shows an equation that is not balanced -->
$$\ce{C3H8 + 4 O2 -> 3 CO2 + 4 H2O}$$

Do it by hand first. On the left there are 3 C, 8 H and $4 \times 2 = 8$ O. On the right there are 3 C, $4 \times 2 = 8$ H and $3 \times 2 + 4 = 10$ O. The program says the same:

```text
$ go run ./F5/cmd/02-atoms
before map[C:3 H:8 O:8]
after  map[C:3 H:8 O:10]
```

Two oxygen atoms come from nowhere (@fig:tst-atoms). The equation needs $\ce{5 O2}$. Nobody had to look up the right equation, and nobody had to know that it is about propane.
:::

::: figure fig:tst-atoms {fig=f5-02-atoms-in-atoms-out width=1}
The atoms of both sides, sorted. The two with a ring have no partner on the left.
:::

The charge must stay the same as well, and in a table of balancing it has its own row (@sec:bal-charge-row). The shares of all the forms of an acid must add up to 1. When a solution is diluted, the amount of the dissolved substance stays. Look for such a sum in every problem (@def:bal-conserved). If your program follows a reaction for a thousand steps, let it add up the atoms after each step.

There is another thing that must stay the same: the answer, when you change something that *should not matter*. The parts of a formula have no first and no last. So the mass of $\ce{Ca(OH)2}$ may not depend on where you begin to add.

::: figure fig:tst-order {fig=f5-02-order-does-not-matter width=1}
The same five atoms, added from the front and from the back. The last digits differ, and they are allowed to.
:::

Does it? @fig:tst-order has the two sums, and they are not equal. They differ in the sixteenth digit. You know now what this is, and what to do: ask if they are near. If they differed in the third digit, you would have found a mistake.

## What must change, and how? {#sec:tst-change}

Put a formula into brackets and write a 2 behind it. The text `(C2H5OH)2` must have twice as many atoms of each kind as `C2H5OH`. You do not need the mass of alcohol to ask this. You ask the program twice, and compare its two answers with each other.

This gives you tests by the dozen, for nothing. Take any formula at all, even one that you have never seen. Twice the bracket means twice the mass. A `·H2O` at the end means 18.015 more. If the program ever says something else, one of the two answers is wrong, although you do not know which.

In a program for gases, twice the amount at the same temperature and pressure has twice the volume. In a program for light, twice the concentration has twice the absorbance. Such rules are the first thing that you learn about a subject. Here they work for you.

## Where do I know the answer? {#sec:tst-limit}

Vinegar acid can give away a proton. How large is the share that still has it? With the $\mathrm{p}K_\mathrm{a}$ of the acid and the pH, one line does it. The function `math.Pow(10, x)` is ten to the power $x$:

```go file=examples/F5/acid/acid.go region=share
// Share gives the share of a weak acid that still has its proton, from 0 to 1.
func Share(pH, pKa float64) float64 {
    return 1 / (1 + math.Pow(10, pH-pKa))
}
```

Is it right? Could the minus sign be the other way round? You have no table for pH 5.03. But look at the ends. In a strong acid there are protons everywhere, and each molecule keeps its own. The share must be 1. In a strong base it must be 0. And there is one place in the middle that you know: where pH and $\mathrm{p}K_\mathrm{a}$ are equal, half of the molecules have the proton (@eq:buf-ratio). One unit further on, one part is left for ten that have lost it, and this is 1/11.

::: figure fig:tst-limit {fig=f5-02-limit-as-a-test width=1}
The share for vinegar acid, with $\mathrm{p}K_\mathrm{a}$ = 4.76. At the four rings you know the answer without the program.
:::

The program gives 0.500000 at pH 4.76 and 0.090909 at pH 5.76. Turn the minus sign round in your head: the middle stays the same, and it is 1/2 in both cases. The ends change places. So the test in the middle, which looks so nice, does not see a wrong sign. The tests at the ends do.

A place where the answer is known is called a *limit* when you come to it by making something as large or as small as you can. Ask: what if the time is zero? What if there is no salt? What if the bottle is huge?

## Is there a second way? {#sec:tst-second}

A medicine leaves the blood, and half of it is gone after 5 hours (@def:fas-half-life). How much is left after 12 hours? You can count half-lives: 12 hours are 2.4 of them, so $0.5^{2.4}$ is left. Or you can go through the rate constant: $k = \ln 2/(5\ \mathrm{h})$, and $\mathrm{e}^{-kt}$ is left. The numbers are invented. Here are both ways in one round:

```go file=examples/F5/cmd/02-limits/main.go region=ways
halfLife := 5.0 // hours
for _, time := range []float64{0, 5, 10, 12} {
    first := math.Pow(0.5, time/halfLife)
    second := math.Exp(-math.Log(2) * time / halfLife)
    fmt.Printf("%4.0f h  %.6f  %.6f  %v\n", time, first, second, near.Near(first, second, 1e-12))
}
```

```text
   0 h  1.000000  1.000000  true
   5 h  0.500000  0.500000  true
  10 h  0.250000  0.250000  true
  12 h  0.189465  0.189465  true
```

The first three lines you know without a program: all, a half, a quarter. The fourth you do not know. But two ways that share only the 5 and the 12 agree on it (@fig:tst-two-ways).

::: figure fig:tst-two-ways {fig=f5-02-two-ways-one-number width=1}
From one question to one number, on two ways. A slip on one of them would show.
:::

How good is this test? It is as good as the two ways are different. If both programs take the half-life from the same line of the same file, and 5 should have been 6, they will agree perfectly on a wrong number. Two students who copied from each other are not two witnesses.

::: figure fig:tst-check-same {fig=f5-02-check-invariant width=1}
For the check: a solution is filled up with water, and four things that a program could compare.
:::

::: check chk:when-nobody-knows-the-answer
1. What must stay the same in @fig:tst-check-same? Compute the new concentration from it.
2. A program for the share of an acid is tested only where pH is equal to $\mathrm{p}K_\mathrm{a}$. Which mistake can hide?
3. Write down one test of the second kind, "what must change, and how", for a program that gives the molar mass of a hydrate.
4. Two programs give the same wrong boiling point. How can this be?
:::
