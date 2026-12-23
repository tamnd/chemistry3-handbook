---
title: The clock as a mechanism
---

What did P2 leave on the table? Let us look before we add anything.

::: figure fig:clo-where-we-left-it {fig=p4-15-where-we-left-it width=1}
What we know of the clock from P2, Chapter 6, and what stayed open.
:::

Two reactions run in the glass. The slow one makes iodine from iodide and peroxide (@rxn:fas-slow-step). The fast one takes each iodine molecule away and gives the iodide back (@rxn:fas-fast-step). So the iodide stays the same during the wait. Of the peroxide little is used, because there is far more of it than of vitamin C. Both concentrations stand nearly still, and so does the rate. The wait is
$$ t_\mathrm{s} = \frac{c_0 - b_0}{r}, $$ {#eq:clo-wait}
with the vitamin C $c_0$ and the iodine molecules $b_0$ at the start.

This is a gift. In most of this volume a rate was a slope that you had to pull out of a curve. Here the glass does it for you. *One time is one rate.* If a change makes the time twice as long, it has halved the rate.

## The hidden one {#sec:clo-hidden}

The slow reaction is $\ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O}$. Read from left to right, it says that five particles meet. You know since Chapter 4 what to think of that. It is a sum and not a step.

What does the first step look like? Chemists have proposed for a long time that one iodide ion meets one molecule of peroxide and takes an oxygen atom from it. This gives $\ce{HOI}$, hypoiodous acid. It is iodine with an OH group on it, and it lives for a short time.

::: figure fig:clo-steps {fig=p4-15-hidden-hoi width=1}
The steps of the clock in frames. Upper row: iodide takes an oxygen atom from the peroxide, and $\ce{HOI}$ and $\ce{OH-}$ appear; then a second iodide ion makes iodine of the $\ce{HOI}$, and a second $\ce{OH-}$ is left. Lower row: another molecule of peroxide meets the $\ce{HOI}$ first and turns it back into iodide. Oxygen goes off, and the $\ce{H+}$ of this step makes water with the $\ce{OH-}$ of the first. A drawing of the counts, not of the shapes.
:::

::: mechanism mech:clo-fork (The clock with a fork) {reaction=rxn:fas-slow-step intermediates="HOI"}
The making, with the constant $k_2$. Iodide takes an oxygen atom from the peroxide.
$$ \ce{I- + H2O2 -> HOI + OH-} $$
The way forward, with $k_3$. A second iodide ion makes a molecule of iodine.
$$ \ce{HOI + I- -> I2 + OH-} $$
The way back, with $k_4$. A second molecule of peroxide turns the $\ce{HOI}$ into iodide again.
$$ \ce{HOI + H2O2 -> I- + O2 + H2O + H+} $$
The ions $\ce{H+}$ and $\ce{OH-}$ find each other at once. They get no constant of their own. The evidence for the list is the rate law of 2025, which fits its first two steps [@alsaleh2025]. Neither group saw the $\ce{HOI}$ itself.
:::

The numbers 2, 3 and 4 are those of the paper of 2025 [@alsaleh2025]. Its number 1 is the fast step with the vitamin C, and we keep that one in words.

## A fork in the road {#sec:clo-fork}

Look at $\ce{HOI}$. It is made in one way and lost in two. If the next partner that it meets is an iodide ion, the way goes *forward*: an iodine molecule is made, and it takes one vitamin C with it. If the next partner is a peroxide molecule, the way goes *back*: the iodide returns, nothing has happened to the vitamin C, and a little oxygen leaves the glass.

::: figure fig:clo-two-partners {fig=p4-15-two-partners-for-one width=1}
The fork. The width of each road is the number of molecules that take it, here for three that go forward and one that goes back.
:::

How many take which road? Each partner counts with its concentration times its constant. For each $\ce{HOI}$ that goes forward, the number that goes back is
$$ x = \frac{k_4\,[\ce{H2O2}]}{k_3\,[\ce{I-}]}. $$ {#eq:clo-x}

A careful reader finds a third partner in the glass. Could the vitamin C not take the $\ce{HOI}$ itself? It could. That meeting would cost one vitamin C and give the iodide back, so for the vitamin C it counts like a step forward. If nearly all $\ce{HOI}$ goes forward anyway, no wait changes by it. We leave it out.

Keep the number $x$. The whole chapter hangs on it. If $x$ is 0.01, one in a hundred turns back, and you will never notice. If it is 100, nearly all turn back. The share that goes forward is $1/(1 + x)$.

## Five lines once more {#sec:clo-derive}

Before you read the derivation, take a sheet and do it. You have the steps. Write the balance of $\ce{HOI}$, set it to zero, solve, and put it in. It takes five lines.

::: derivation der:clo-whole-law (The whole law of the clock) {lean="none: a balance of a hidden substance and four steps of algebra"}
*One.* The rates of the three steps are $k_2[\ce{I-}][\ce{H2O2}]$, $k_3[\ce{HOI}][\ce{I-}]$ and $k_4[\ce{HOI}][\ce{H2O2}]$.

*Two.* The balance of the hidden one has one gain and two losses. In the steady state they are equal:
$$ k_2[\ce{I-}][\ce{H2O2}] = k_3[\ce{HOI}][\ce{I-}] + k_4[\ce{HOI}][\ce{H2O2}]. $$

*Three.* Solve for the hidden one:
$$ [\ce{HOI}] = \frac{k_2[\ce{I-}][\ce{H2O2}]}{k_3[\ce{I-}] + k_4[\ce{H2O2}]}. $$

*Four.* Iodine is made in the second step only, so $r = k_3[\ce{HOI}][\ce{I-}]$.

*Five.* Put line three into line four:
$$ r = \frac{k_2k_3\,[\ce{I-}]^2\,[\ce{H2O2}]}{k_3[\ce{I-}] + k_4[\ce{H2O2}]}. $$ {#eq:clo-whole-law}
:::

::: figure fig:clo-derive {fig=p4-15-derive-the-whole-law width=1}
The five moves of @der:clo-whole-law, with one move in each line.
:::

::: law law:clo-whole-law (The whole law of the clock) {lean="none: it follows from three steps and one assumption, see the derivation"}
If the clock has the steps of @mech:clo-fork, and $\ce{HOI}$ is in a steady state, then
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}] \times \frac{1}{1 + x}, \qquad x = \frac{k_4[\ce{H2O2}]}{k_3[\ce{I-}]}. $$ {#eq:clo-share-law}
In words: the meetings that make $\ce{HOI}$, times the share that does not turn back.
:::

Compare the last sentence with @sec:nev-five-lines. It is the same sentence. $\ce{N2O5}$ in Chapter 6 opened and closed again, and here $\ce{HOI}$ is made and sent back. The chain of Chapter 10 had a fork as well, where the hydrogen atom chose between bromine and hydrogen bromide. Three reactions that have nothing to do with each other, and one form: *a sum below the line means that a hidden substance has a choice*.

Is the steady state fair here? It is when $\ce{HOI}$ is lost much faster than the glass changes. The numbers that we shall find in @sec:clo-outside say that it lives for a small part of a second. The glass waits for minutes. So it is fair.

One more word on the way back, because it is easy to miss. The equation of the third step makes oxygen from the peroxide, and the iodide comes out as it went in. That is a catalyst at work. P2 saw it in Chapter 7: iodide takes peroxide apart, and the glass foams. In the clock the same path is a leak. Remember the oxygen. It will be a witness later.

::: check chk:the-clock-as-a-mechanism
1. @fig:clo-check-fork shows the fork of one glass. You put in twice as much iodide and leave the rest. Which drawing shows the fork now, A, B or C?
2. In a glass $x$ = 3. Which share of the $\ce{HOI}$ becomes iodine? How many molecules of $\ce{HOI}$ must be made for one molecule of $\ce{I2}$?
3. Somebody makes $k_2$ twice as large and changes nothing else. What happens to $x$, and what to the wait?
:::

::: figure fig:clo-check-fork {fig=p4-15-check-the-fork width=1}
For question 1. Left, the fork before the change, with equal roads. The widths are shares of the same number of $\ce{HOI}$, before and after.
:::
