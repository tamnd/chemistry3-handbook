---
title: Twenty-four reactions of clean air
---

The air over a meadow seems to be the most boring substance in the world. Nitrogen, oxygen, a little water. But the sun shines on it, and light breaks a few of its molecules. Some of the pieces live for less than a second, and they change everything that people and trees send up. Nobody can write down the curves of these pieces with a pencil. We have a program that takes a list.

## A list from three papers {#sec:mny-air-list}

Two of the papers that we use do one kind of work only. Their authors gather all measurements of a reaction, compare them, and recommend one rate constant [@atkinson2004; @atkinson2006]. The third paper gives the steps that need light, for a clear sky on the first of July at 45 degrees north [@saunders2003]. We chose 24 steps from them. Here are nine:

```text
O3 -> O* + O2 ; sun 6.073e-5 1.743 0.474
NO2 -> NO + O ; sun 1.165e-2 0.244 0.267
O* + H2O -> HO + HO ; 2.2e-10
O + O2 + N2 -> O3 + N2 ; 5.6e-34
HO + CO -> H + CO2 ; 2.1e-13
HO + CH4 -> CH3 + H2O ; 6.4e-15
HO2 + NO -> HO + NO2 ; 8.8e-12
NO + O3 -> NO2 + O2 ; 1.8e-14
HO + NO2 -> HNO3 ; 1.0e-11
```

Read them like a story. Light breaks ozone, and one piece is an oxygen atom with extra energy, written `O*`. Most of these atoms hit nitrogen or oxygen and lose the energy. A few meet a molecule of water, and then there are two HO. This small piece attacks nearly everything that has a hydrogen atom to give, and carbon monoxide too. What it leaves behind reacts with oxygen, and HO comes back by way of $\ce{HO2}$ and NO (@fig:mny-air-network).

::: figure fig:mny-air-network {fig=f5-08-air-as-a-network width=1}
The list as a map. Orange paths need light. The short-lived pieces between two boxes are left out, and so are nitrogen, oxygen and water.
:::

The amounts are now particles in a cubic centimetre, and the constants fit to this unit. A cubic centimetre of air has $2.43 \times 10^{19}$ particles at 25 °C and 1 bar. We start at midnight. For each thousand million particles there are 30 of ozone, 100 of carbon monoxide, 1800 of methane, 0.2 of formaldehyde, HCHO, and 0.1 of $\ce{NO2}$. These are the shares that the third paper takes for the clean air around its model.

It is a computation on what sunlight does to clean air. The chapter has no list for a mixture that can run away, no way to make a gas, and no mixture in a vessel.

## A day with a sun {#sec:mny-air-day}

Five constants change with the hour. The word `sun` in the list says so, and the three numbers behind it are $l$, $m$ and $n$ in the formula of the paper:
$$ k = l\, x^m\, \mathrm{e}^{-n/x}. $$ {#eq:mny-sun}
Here $x$ says how high the sun stands. It is 1 when the sun is overhead and 0 at the horizon. In the evening $x$ gets small, $n/x$ gets large, and the light fades fast because its way through the air is long.

```go file=examples/F5/network/rate.go region=light
// Light gives the same list for a sun that stands high (1, overhead) or low (near 0).
// At 0 and below the horizon no step gets light.
func (n Network) Light(high float64) Network {
    k := make([]float64, len(n.K))
    copy(k, n.K)
    for j, s := range n.Sun {
        if len(s) == 3 && high > 0 {
            k[j] = s[0] * math.Pow(high, s[1]) * math.Exp(-s[2]/high)
        }
    }
    n.K = k
    return n
}
```

`Rates` and `Slopes` stay as they are. Every five minutes the program puts the sun in a new place, makes the constants for it, and goes on with the length of the step that it had found. The tolerance is $10^{-4}$.

```text
go run ./F5/cmd/08-air
```

```text
hour       O3       NO      NO2       HO      HO2     HCHO
   0 7.29e+11 0.00e+00 2.43e+09 0.00e+00 0.00e+00 4.86e+09
   3 7.29e+11 0.00e+00 2.43e+09 0.00e+00 0.00e+00 4.86e+09
   6 7.30e+11 4.37e+08 1.98e+09 7.03e+05 9.19e+07 4.85e+09
   9 7.42e+11 5.29e+08 1.34e+09 5.48e+06 4.46e+08 7.16e+09
  12 7.50e+11 3.22e+08 7.97e+08 7.08e+06 5.68e+08 7.40e+09
  15 7.46e+11 1.96e+08 5.10e+08 4.34e+06 4.31e+08 6.05e+09
  18 7.43e+11 1.04e+08 4.82e+08 6.36e+05 1.36e+08 5.42e+09
  21 7.43e+11 4.69e-28 5.80e+08 1.11e+02 6.15e+04 5.40e+09
  24 7.43e+11 5.14e-93 5.80e+08 5.64e-03 3.13e+00 5.40e+09
10553 steps, 1103 refused
```

Until sunrise nothing moves. Then light makes NO out of $\ce{NO2}$, and HO follows the sun like a shadow. At noon there are 7 million HO in each cubic centimetre. That sounds like a crowd, but it is one particle in three million million. In the evening HO fades with the light. Formaldehyde, which HO makes out of methane, stays through the night, because nothing in our list takes it in the dark.

::: figure fig:mny-day {fig=f5-08-one-day-in-the-air width=1}
Four of the 23 substances in one computed day. No measurement stands behind these curves.
:::

Look at the NO of the last row: $5 \times 10^{-93}$ in a cubic centimetre. The whole Earth has not enough air to hold one such particle. And our second program, which goes another way through the same list, prints $6 \times 10^{-80}$ in its place. Both are right as far as we asked, for the floor of the tolerance is a millionth of a particle. Below the floor the digits mean nothing, and a concentration loses its meaning even earlier, where less than one particle is left.

::: figure fig:mny-powers {fig=f5-08-twenty-powers-of-ten width=1}
Nineteen substances of the list at noon. From O* to oxygen it is a factor of $10^{20}$.
:::

Why did we need all the tools of this chapter? The energy of O* is taken away $7 \times 10^8$ times in a second. So a step of Euler may be no longer than $3 \times 10^{-9}$ s, and one day would take 30 million million steps. Our program tried 11,656 steps, counting those that it refused. That is about 40 for each place of the sun.

## Which number should be better? {#sec:mny-air-weigh}

You can ask the model a question that you cannot ask the air. What if *this* constant were 10 percent larger? The program `08-weigh` makes one constant after the other larger by a tenth, and computes the morning again for each.

::: figure fig:mny-which {fig=f5-08-which-step-matters width=1 interactive=which-step-matters}
How HO at noon answers when one constant grows by 10 percent. On the website you choose the step and see ozone and formaldehyde too.
:::

A few steps carry nearly everything (@fig:mny-which). Step 1 is the light on ozone, and step 8 is O* with water. With 10 percent more of either, there is over 5 percent more HO. Seven steps change it by less than a tenth of a percent, although some of them are among the fastest. H meets oxygen so quickly that a tenth more speed is of no use: each H goes this way in any case. A fast step that has no rival does not decide anything. A chemist who reads this figure knows which constant to measure again.

## What no test can see {#sec:mny-air-blind}

Does the list lose atoms? @law:mny-atoms-stay gives a test that needs no run at all. For each step the program counts the atoms on both sides, with the reader for formulas from Chapter 1:

```go file=examples/F5/network/air.go region=atoms
// Atoms counts the atoms that step j makes out of nothing (more than zero)
// or loses (less than zero).
// A balanced step gives an empty map.
func (n Network) Atoms(j int) (map[string]float64, error) {
    sum := map[string]float64{}
    for i, change := range n.Change[j] {
        if change == 0 {
            continue
        }
        name := strings.TrimRight(n.Names[i], "*") // O* is an O
        atoms, err := formula.Parse(name)
        if err != nil {
            return nil, fmt.Errorf("step %d, %s: %w", j+1, name, err)
        }
        for element, count := range atoms {
            sum[element] += change * float64(count)
            if sum[element] == 0 {
                delete(sum, element)
            }
        }
    }
    return sum, nil
}
```

```text
go run ./F5/cmd/08-atoms ../data/F5/clean-air-24/extract/steps.txt
```

```text
24 of 24 steps are balanced
```

**Break it.** In step 18, `CH3O2 + NO -> CH3O + NO2`, strike out the $\ce{NO2}$. The day still runs, all curves are smooth, and no amount is negative. But add up the nitrogen in the traces (@fig:mny-atoms). In the run with the fault it melts away through the morning, and by ten o'clock 95 percent of it is gone. This is the fault that a test with atoms finds. It would never find a wrong constant.

::: figure fig:mny-atoms {fig=f5-08-atoms-counted width=1}
All nitrogen atoms in the traces, with the balanced list and with the list that forgets one $\ce{NO2}$.
:::

And there is a fault that no test finds, whatever you do with the program.

::: misconception mis:mny-model-is-air (The model shows what happens)
The curves of @sec:mny-air-day look like a measurement. All atoms stay, a second program with another method gives the same numbers, and the constants are the best ones we have. So this is what happens in the air?

::: figure fig:mny-only-list {fig=f5-08-model-knows-only-its-list width=1}
A step that nobody wrote leaves no trace in the output.
:::

It is what would happen if there were only these 24 steps. We left out the rain, the wind, the ground and all that trees give off. We left out every larger molecule with carbon, and the way in which HO itself takes ozone. The third paper is about a list with thousands of steps. No sum and no tolerance tells you what is missing. For this you must go out and measure. Where the air disagrees with the list, there is something to find.

We read no study about this idea. Ask yourself how often you have seen it.
:::

::: figure fig:mny-check-air {fig=f5-08-check-air width=1}
For the check: three of the substances from the table, each divided by its own greatest value.
:::

::: check chk:twenty-four-reactions-of-clean-air
1. P, Q and R in @fig:mny-check-air are NO, HO and HCHO. Which is which? Give a reason for each.
2. The sun stands at $x = 0.5$. How large is the constant of `NO2 -> NO + O`, and how long does a typical $\ce{NO2}$ live in this light?
3. Someone doubles the constant of `HO + CO` by mistake. Which of our tests finds it?
4. Name one thing that you would have to add to the list before you compare it with the air of a city.
:::
