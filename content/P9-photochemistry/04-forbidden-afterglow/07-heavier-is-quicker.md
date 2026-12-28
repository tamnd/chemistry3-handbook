---
title: Heavier Is Quicker
---

In the third section a rule said: *square the ratio of the spin-orbit distances, and you know how much faster a spin turns.* Here you use the rule to predict three afterglows, and then you look at what was measured.

**No person has done this lab yet.** We have computed all numbers.

::: lab lab:aft-heavier-is-quicker (Three squares and two lifetimes) {kind=data data=halogen-levels}

You need paper, a pencil and a calculator. The numbers were measured by others. No lamp and no substance is needed.

**Before you begin.** A phthalimide with bromine at its edge shines for 6.3 ms after the lamp is off, frozen at 77 K [@demangeat2024]. How long will the copy with fluorine shine? Write your forecast here: ______

| Atom at the edge | $\Delta$, cm⁻¹ | $\Delta/\Delta_\mathrm{Br}$ | squared | $k_\mathrm{T}$ by the rule, s⁻¹ | $\tau_\mathrm{T}$ by the rule |
| --- | ---: | --- | --- | --- | --- |
| Fluorine | 404.14 | ______ | ______ | ______ | ______ |
| Chlorine | 882.35 | ______ | ______ | ______ | ______ |
| Bromine | 3685.24 | 1 | 1 | ______ | 6.3 ms, measured |
| Iodine | 7603.15 | ______ | ______ | ______ | ______ |

$\Delta$ is the distance of the two lowest levels of the atom [@nistatomiclevels2026], and $k_\mathrm{T} = 1/\tau_\mathrm{T}$ is the rate constant for all ways out of T₁ together.

1. *Square.* Fill in the two columns after $\Delta$.
2. *Anchor the rule.* Compute $k_\mathrm{T}$ for bromine from its lifetime. Then multiply it with the squares and fill in the last two columns.
3. *Look at the measurement.* The copy with fluorine shines for about 1.0 s. Did the rule do well?
4. *Repair the rule.* The copy with hydrogen has no halogen, and it shines for about 1.0 s too. So the molecule has a leak of its own, $k_0 = 1.0\ \mathrm{s^{-1}}$. Now say $k_\mathrm{T} = k_0 + c\,\Delta^2$. Find $c$ from bromine. What does this give for fluorine, chlorine and iodine?
5. *Doubt.* Is the repaired rule better for fluorine, or worse? What could be the reason?
6. *Bet.* The paper has no copy with chlorine. You may bet on one of three times for it: 0.8 s, 0.1 s or 0.01 s. Which one do you take, and how much of your pocket money?

:::

## What you should find {#sec:aft-what-you-should-find}

| Atom at the edge | squared | $\tau_\mathrm{T}$ by the rule | $\tau_\mathrm{T}$ by the repaired rule | measured |
| --- | ---: | ---: | ---: | ---: |
| Fluorine | 0.0120 | 0.52 s | 0.34 s | 1.0 s |
| Chlorine | 0.0573 | 0.11 s | 0.10 s | not in the paper |
| Bromine | 1 | 6.3 ms | 6.3 ms | 6.3 ms |
| Iodine | 4.26 | 1.5 ms | 1.5 ms | not in the paper |

The first rule misses the fluorine by a factor of two. After the repair it should be better, and it is *worse*. This is worth a minute of thought. The repair is right in itself, for a molecule without any halogen also comes home. What it tells you is that the eight fluorine atoms do almost nothing: 1.0 s with them and 1.0 s without. The square of 404 against the square of 3685 is still too much for them. So from fluorine to bromine the rate grows *faster* than the square.

Why? A bromine atom does not only have a stronger magnetism. Its cloud is larger, too, and it reaches farther into the rings of the molecule. The distance of two levels in a free atom knows nothing about that. And both lifetimes hold a part without light, which may have a rule of its own.

*A rule with one number for an atom gives the order and the size. It does not give the second digit.* If you bet on 0.1 s for chlorine, you bet as the rule does, and we would do the same. But we would not bet much.

::: check chk:aft-lab-rule
1. Which two rows of the table would change if the lifetime with bromine had been 5 ms?
2. A friend draws $\log_{10}\tau_\mathrm{T}$ against $\log_{10}\Delta$ for fluorine and bromine and measures a slope of $-2.3$. What slope does the rule ask for?
3. Can two dots tell you that a rule is wrong?
:::
