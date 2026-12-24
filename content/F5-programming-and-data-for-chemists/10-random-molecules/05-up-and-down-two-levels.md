---
title: Up and down two levels
---

A molecule can be on one of two levels. The lower one is the more comfortable, and between them is a gap of energy. The molecules around it push it now and then, so it is sometimes up and mostly down. What share of its time is it up?

There is a formula for this, the law of Boltzmann (@der:cha-boltzmann). For a moment, forget it. We let the molecule find the answer with dice.

::: figure fig:rnd-stair {fig=f5-10-two-steps-of-a-stair width=1}
Two levels with the gap $\Delta E$ between them. The way down is always open. The way up is open only sometimes, and the less often, the larger the gap.
:::

## A rule for each move {#sec:rnd-metropolis}

In 1953 five people at Los Alamos had one of the first computers and a question about the molecules in a liquid [@metropolis1953]. They needed a rule that moves molecules by chance and still gives a hot liquid more energy than a cold one. Their rule fits into two lines, and it bears the name of the first of them, Nicholas Metropolis.

::: law law:rnd-metropolis (The rule of Metropolis) {lean="none: a rule for a program; what follows from it is the derivation of the balance"}
Try a move that is chosen by chance, so that the way back is tried as often as the way there. If the energy falls or stays the same, keep the move. If the energy rises by $\Delta E$, keep the move with the chance

$$ \mathrm{e}^{-\Delta E/k_\mathrm{B}T} $$

and otherwise stay where you are. In both cases count the place where you are now.
:::

This is the **Metropolis rule**. The dice are needed only for the way up. You draw a number between 0 and 1, and if it is smaller than $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$, you go.

::: figure fig:rnd-accept {fig=f5-10-accept-or-stay width=1}
The rule as a way with two forks. A move down is kept without any dice. A move up asks the dice. All ways end at the same place: count where you are.
:::

Two letters may be new. $T$ is the temperature in kelvin. $k_\mathrm{B}$ is the constant of Boltzmann, and $k_\mathrm{B}T$ is an energy: about as much as one push from a neighbour brings at this temperature. What matters is only the gap compared with $k_\mathrm{B}T$. If the gap is one $k_\mathrm{B}T$, the chance to go up is $\mathrm{e}^{-1} = 0.368$. If it is five, the chance is 0.0067.

The letter $k$ in the last sections was a rate constant, and $k_\mathrm{B}$ is another thing. They share a letter and nothing else.

Do six moves by hand, with a gap of one $k_\mathrm{B}T$ and the numbers of the seed 10. The molecule begins on the lower level.

| Move | Tries to go | Number | Under 0.368? | Now it is | Count |
| ---- | ---- | ---- | ---- | ---- | ---- |
| 1 | up | 0.785 | no | down | down once more |
| 2 | up | 0.059 | yes | up | up |
| 3 | down | none | | down | down |
| 4 | up | 0.148 | yes | up | up |
| 5 | down | none | | down | down |
| 6 | up | 0.831 | no | down | down once more |

Two of six counts are up. Look at moves 1 and 6. Nothing moved, and still they count.

::: figure fig:rnd-stay {fig=f5-10-stay-counts-too width=1}
The first twenty moves as a line in time. A refused move makes the line go straight on, and the place is counted once more. If you leave the refused moves out, up and down take turns, and each has one half.
:::

```go file=examples/F5/dice/dice.go region=levels
// Levels lets one molecule move between two levels, with the rule of Metropolis.
// The gap is the energy between them, divided by kT. It gives the share of the
// moves after which the molecule is on the upper level.
func Levels(gap float64, moves int, r *rand.Rand) float64 {
    level, up := 0, 0
    for i := 0; i < moves; i++ {
        next := 1 - level
        climb := float64(next-level) * gap
        if climb <= 0 || r.Float64() < math.Exp(-climb) {
            level = next
        }
        up = up + level
    }
    return float64(up) / float64(moves)
}
```

The levels are called 0 and 1, so `1 - level` is always the other one. The sign `||` means "or": the program looks at the dice only when the move goes up. The line `up = up + level` comes after the choice and stands outside of it. This is the place where a refused move is counted.

```go file=examples/F5/cmd/10-levels/main.go region=share
    for moves := 100; moves <= 1000000; moves = moves * 10 {
        fmt.Printf("%7d moves: %.4f\n", moves, dice.Levels(1, moves, dice.New(seed)))
    }
```

```text
$ go run ./F5/cmd/10-levels
seed 10
    100 moves: 0.2600
   1000 moves: 0.2700
  10000 moves: 0.2718
 100000 moves: 0.2713
1000000 moves: 0.2693
...
```

The last line of the output is left out here. It belongs to @sec:rnd-ladder.

## Why it ends at Boltzmann {#sec:rnd-balance}

::: derivation der:rnd-two-level-balance (The balance of two levels) {lean="none: a short piece of algebra with the balance of moves, which the reader checks with numbers"}
*Step 1.* Think of many molecules that all follow the rule. The share $q$ is up, and the share $1 - q$ is down.

*Step 2.* In one move all that are up go down. That is the share $q$. Of those that are down, the part $b = \mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ goes up. That is the share $(1 - q)\,b$.

*Step 3.* The shares stay the same when as many go up as come down:

$$ (1 - q)\,b = q. $$

*Step 4.* So $q/(1-q) = b$. The upper level and the lower one stand to each other as $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ to 1. This is the law of Boltzmann. Solved for $q$ it says

$$ q = \frac{b}{1 + b} = \frac{1}{1 + \mathrm{e}^{\Delta E/k_\mathrm{B}T}}. $$
:::

::: figure fig:rnd-balance {fig=f5-10-balance-of-moves width=1}
The balance for a gap of one $k_\mathrm{B}T$, with 1000 molecules. Of the 731 that are down, 269 go up, and all the 269 that are up come down.
:::

::: example ex:rnd-two-levels (A gap of one kT)
For $\Delta E = k_\mathrm{B}T$ the formula gives $q = 1/(1 + \mathrm{e}) = 0.2689$. The million moves gave 0.2693.

Now break the rule: keep every move, also each one that goes up. Then the molecule goes up, down, up, down, and the share is 0.500 for any gap and any temperature. The program runs without a complaint, and the number looks reasonable. But it is the answer for a molecule that does not feel the gap at all.
:::

::: figure fig:rnd-always {fig=f5-10-always-accept width=1}
The share of the upper level, while moves are added. The lower line follows the rule and ends at 0.269. The upper line keeps every move and ends at one half.
:::

What happens when it gets warmer? The gap stays, and $k_\mathrm{B}T$ grows. So the gap is worth less, and more moves up are kept. At high temperature the share comes near to one half, and it never goes beyond it.

::: figure fig:rnd-warm {fig=f5-10-warm-the-two-levels width=1 interactive=warm-the-two-levels}
The share of the upper level against the temperature, which is counted in units of the gap. The line is the formula, and the dots are runs of the program with 20,000 moves each. On the site you change the temperature.
:::

## More than two {#sec:rnd-ladder}

For two levels the formula was easier than the program. So why the dice? Because the rule asks for so little. It compares the place where you are with the place where you may go. It never needs the sum over all places, and for a liquid nobody can work out that sum.

Take a ladder with ten steps, each $0.5\,k_\mathrm{B}T$ higher than the one before. A coin says whether the molecule tries to go up or down. A step off the end of the ladder is refused, and the place counts once more. Do not send the molecule inwards in its place: then the move from the end to its neighbour would be tried twice as often as the way back, and the shares would come out wrong. The rest of the rule is the same.

::: figure fig:rnd-ladder {fig=f5-10-ladder-of-levels width=1}
Ten levels with equal gaps of half a $k_\mathrm{B}T$. The bars are the shares after 200,000 moves of the program, and the rings are the law of Boltzmann.
:::

The program `10-levels` prints the ten shares in its last line:

```text
ten levels: 0.394 0.241 0.147 0.089 0.054 0.032 0.020 0.012 0.007 0.004
```

Each step has 0.61 times the share of the step under it, because $\mathrm{e}^{-0.5} = 0.61$ (@sec:cha-ladder). Nobody told the program that. It knows only how to go from one step to the next.

Take care with the scatter. In a walk each place is a neighbour of the last one, so 200,000 moves are not 200,000 trials that know nothing of one another. The law $1/\sqrt n$ still says how the scatter falls, but it begins from a larger number. The safe way is the way of @fig:rnd-fan: run it with several seeds, and look how far the answers lie apart.

::: check chk:up-and-down-two-levels
1. Which of the moves in @fig:rnd-check-metropolis are kept without dice?
2. The gap is $2\,k_\mathrm{B}T$. With what chance is a move up kept, and what share is on the upper level?
3. A program counts only the moves that were kept. Which share does it find for the upper of two levels?
4. Can the rule of Metropolis tell you how *fast* a molecule goes up?
:::

::: figure fig:rnd-check-metropolis {fig=f5-10-check-metropolis width=0.9}
For the first question. Four moves on a ladder with levels that are not equally far apart.
:::

You have followed molecules by the thousand, and you have not touched one. It is time for thirty that you can hold.
