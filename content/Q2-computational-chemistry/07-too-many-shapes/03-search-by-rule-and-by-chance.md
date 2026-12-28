---
title: Search by rule and by chance
---

An optimizer goes downhill. It never climbs over a pass to look at the next valley. So the shape that you get is decided by the shape that you began with. To find other shapes you must begin at other places. This section asks where, how many times, and when you may stop.

## One start, one shape {#sec:cnf-one-start}

::: definition def:cnf-search (Conformer search) {concept=conformer-search lean="none: a name for a way of working"}
A **conformer search** starts an optimizer from many shapes of one molecule, throws away the results that are equal, and returns a list of the different valleys with their energies.
:::

We have done it for alanine, the molecule of the opening. A program made 100 starts by chance. The force field MMFF94 took each of them to the bottom of its valley.

::: figure fig:cnf-one-start {fig=q2-07-one-start-one-shape width=1}
One hundred starts of alanine and where they ended. Each dot is one start, and the height is the energy of its valley by MMFF94. Computed here with RDKit.
:::

The 100 starts ended in six valleys. Three of them were reached 24 times each, and the rarest one six times. With a single start you would have got one of the six, and no message that there are others. The program has told no lie. It has answered the question that it was asked: "Which valley is at the foot of *this* slope?"

## A grid or a lottery {#sec:cnf-grid}

There are two ways to choose the starts.

*By rule.* You go through all combinations of angles. For alanine we have made a list of 36 in @sec:cnf-three-choices. Nothing is forgotten, as long as your list of angles is good. But the number grows as $3^n$, and at ten bonds the way ends.

*By chance.* You draw the angles, or the places of the atoms, by a lottery. You can stop at any time, also with a long chain. But you never know for certain that you have everything.

::: figure fig:cnf-rule-chance {fig=q2-07-rule-or-chance width=1}
Two angles of a molecule as the two sides of a map. On the left, starts on a grid. On the right, the same number of starts by chance: some lie close together, and there are holes. Each valley collects the starts of its own basin. Drawing.
:::

A third way walks. It starts from a shape that it has, gives the molecule a push, optimizes, and goes on from there. The program CREST does this with GFN2-xTB. It lets the molecule move and pushes it away from every shape that it has already seen [@pracht2020]. This is the tool for ten bonds and more.

Now look at what our two lists found.

| | starts | different valleys (MMFF94) | the two lowest valleys |
|---|---|---|---|
| by chance | 100 | 6 | not found |
| by rule | 36 | 11 | found |

The lottery has missed five of eleven valleys, and among them the two that are lowest for this force field. How can this be, with so many tries?

It was no fair lottery. RDKit draws with a table of preferred angles, and the table comes from crystals [@riniker2015]. For the acid group this table has a clear opinion. In all 100 starts the hydrogen of the $\ce{OH}$ stood on the side of the double-bonded oxygen. The five missing valleys have it on the other side. The optimizer cannot turn it over, because a hill is between the two sides.

And the missing side is no mistake of the force field. One of the two shapes that the microwaves saw in 2004 has its hydrogen there [@blanco2004]. **A search with a thousand such tries would never have shown it.**

## The chance to miss one {#sec:cnf-missed}

For a fair lottery one can say how safe the list is.

::: law law:cnf-missed (The chance to miss a shape) {lean="none: a product of independent chances"}
One try finds a certain shape with the probability $p$. Then $n$ independent tries all miss it with the probability
$$ (1-p)^n. $$ {#eq:cnf-missed}
:::

::: example ex:cnf-missed (Is sixty enough?)
*A shape is found by one try in twenty. How probable is it that 60 tries miss it? How many tries bring this down to 1 percent?*

*Sixty tries.* $(1 - 0.05)^{60} = 0.046$. In one search of 22 the shape is not in the list.

*For 1 percent.* $n = \ln 0.01/\ln 0.95 = 89.8$. You need 90 tries.

*Read it.* You never know $p$ of a shape that you have not seen. The law says how rare a shape must be to escape you. After 90 tries, a shape with $p$ over 5 percent has been found with a probability of at least 99 percent.
:::

::: figure fig:cnf-got-all {fig=q2-07-have-we-got-all interactive=have-we-got-all width=1}
How many different shapes of alanine were found after each try, for the two lists. On the screen you can go through the tries one by one. Both lines get flat, but at different heights. Computed here with MMFF94.
:::

There is a second sign, and it needs only your own list. Count the shapes that you have seen exactly *once*. Divide by the number of tries. This is a good guess for the probability that the next try brings something new. Alan Turing and I. J. Good found this rule in their work on codes [@wikipediagoodturing2026]. If your list has many shapes with one visit only, go on.

::: example ex:cnf-alanine-starts (What the lottery says about itself)
*In the list by chance the six shapes were seen 24, 24, 24, 14, 8 and 6 times. What does the rule say? And what for the list by rule, where one shape of eleven was seen once?*

*By chance.* No shape was seen only once, so the guess is $0/100$. The next try will bring nothing new.

*By rule.* The guess is $1/36 = 3$ percent. The rule is made for a lottery, so this is only a hint.

*Read it.* The first guess is right. Another hundred tries would probably find the same six. But the list is still wrong, because for the other five $p$ is near zero in this lottery. **A flat curve tells you that this way of searching is finished. It does not tell you that the shapes are finished.** Use two ways that differ, and compare.
:::

## First cheap, then good {#sec:cnf-funnel}

A force field needs a small part of a second for a valley of alanine. A functional needs many minutes. So nobody searches with the functional. You search with the cheap method, sort, and give only the best to the next one.

::: figure fig:cnf-funnel {fig=q2-07-funnel-of-methods width=1}
A funnel for alanine. The starts go into the force field, its valleys into GFN2-xTB, and what is left into a functional such as B3LYP-D4. At the narrow end each shape costs far more than at the wide end. Drawing. The numbers of the starts and of the valleys are those of our own search.
:::

Between two steps the list changes in two ways. Valleys can join. From the eleven valleys of MMFF94 GFN2-xTB made nine, because two pairs ran together. And the order can change, sometimes completely.

::: figure fig:cnf-order {fig=q2-07-order-changes width=1}
The same shapes of alanine by two methods, with a line for each shape. Left: MMFF94. Right: GFN2-xTB. The energies are counted from the lowest shape of each method. Computed here.
:::

Look at the lines that cross. The lowest shape of GFN2-xTB is number 4 in the force field, and there it lies 17.3 kJ/mol over the bottom. The two lowest shapes of the force field lie at 10.3 and 12.6 kJ/mol in GFN2-xTB. In shares this is a different molecule. By MMFF94 99.8 percent of alanine has the hydrogen of the acid group on the far side. By GFN2-xTB it is less than 2 percent.

So how much of the list goes on to the next step? You keep all shapes in a *window of energy* over the lowest one, and the window must be wider than the error of the cheap method.

::: figure fig:cnf-window {fig=q2-07-window-of-energy width=1}
How wide must the first gate be? Each circle is a shape of alanine: its energy by MMFF94 against its energy by GFN2-xTB. With a window of 12 kJ/mol only the two shapes at the left would go on, and the best one would be lost. Computed here.
:::

A window of 12 kJ/mol sounds generous, because it is almost five times $RT$. For alanine it would have thrown away the best shape and kept two others. To keep all shapes within 10 kJ/mol of the best one, the window must have 27 kJ/mol. With only eleven valleys the right choice is to keep them all.

**What is thrown out stays out.** A shape that the first gate has thrown out never comes back. No later method can repair it, as good as it may be. When you read "the most stable conformer was used", ask which method held the gate.

## The same shape, or not? {#sec:cnf-same}

A program compares results with numbers. Two energies are never equal in all decimals, so it needs limits.

::: law law:cnf-same (When two results are one shape) {lean="none: a rule of work with chosen limits"}
Two results of one method are taken as the same shape if their energies and their three rotational constants agree within limits that you state. Mirror images agree in both. To tell them apart, compare the angles with their signs.
:::

Our search took 0.02 kJ/mol and 0.2 percent for the force field. The three rotational constants say how the masses lie around the centre (@def:rgd-rotational-constant). They do not depend on how the molecule is turned, or on the numbers that its atoms have. This is why they are better for this work than a list of coordinates.

::: figure fig:cnf-same-or-not {fig=q2-07-same-or-not width=1}
Three pairs of results, laid over each other. Left: the same shape from two starts. Middle: a mirror image, here the two gauche shapes of butane. Right: another shape.
:::

If the limits are too wide, two shapes become one, and a share is lost. If they are too narrow, one shape is counted twice. Then its share is doubled. The second mistake is easy to make with a sloppy optimizer, because the runs stop at slightly different places.

Two short functions put @law:cnf-missed into code. The second one answers the question of the example.

```go file=examples/Q2/shapes/shapes.go region=missed
// Missed is the probability that a number of tries never ends in a shape
// that one try reaches with the probability p.
func Missed(p float64, tries int) float64 {
    return math.Pow(1-p, float64(tries))
}

// Tries is how many tries push this probability to the limit or lower.
func Tries(p, limit float64) int {
    return int(math.Ceil(math.Log(limit) / math.Log(1-p)))
}
```

::: check chk:cnf-stop
1. @fig:cnf-check-stop has two curves of new shapes against tries. For which molecule would you stop?
2. A search has found 12 shapes in 80 tries, and 8 of them only once. What do you do?
3. Your optimizer has stopped with small forces. A friend says: "So this is the lowest shape." What do you answer?
:::

::: figure fig:cnf-check-stop {fig=q2-07-check-when-to-stop width=1}
For question 1 of @chk:cnf-stop. New shapes against tries for two molecules.
:::
