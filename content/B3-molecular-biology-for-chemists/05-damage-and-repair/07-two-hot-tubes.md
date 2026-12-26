---
title: Two hot tubes and a cold question
---

**A lab on paper.** You need a pencil and a pocket calculator with ln and e.

## The question {#sec:dmg-tubes-question}

At 25 °C it takes longer than a life until half of the base C in a tube has turned into U. Nobody waits for it. How can a paper print a rate for 25 °C? I expect that half of it is gone after ______ years.

::: lab lab:dmg-cold-and-warm (Two hot tubes) {kind=data data=B3/cold-and-warm}

These are single numbers from a paper of 2016 [@lewis2016]. All of them belong to the free base C in water at pH 7.

| Temperature | Rate constant in s⁻¹ |
| ---: | ---: |
| 130 °C | 6.5 × 10⁻⁶ |
| 90 °C | 2.2 × 10⁻⁷ |
| 25 °C | ? |

**Your work.**

1. **Half-lives.** Compute the half-life at 130 °C in hours and at 90 °C in days. Which of the two tubes would you take for a piece of work of one week?
2. **The slope.** Compute $E_\mathrm{a}$ from the two rate constants with
$$ \ln\frac{k_1}{k_2} = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . $$
3. **The cold end.** Compute $k$ at 25 °C from the value at 90 °C.
4. **The answer.** Turn it into a half-life in years.
5. **A doubt.** Say that the rate at 130 °C is wrong by 5 percent. What does this do to your $k$ at 25 °C?
6. **Another tube.** In a single strand of DNA at 90 °C the constant is 9.7 × 10⁻⁸ s⁻¹. By what factor does the chain protect its C, and by what factor does a double strand do it at least?
:::

## Compare {#sec:dmg-tubes-compare}

::: figure fig:dmg-data-cold-warm {fig=b3-05-data-cold-and-warm width=1}
The two hot tubes and the line through them. The open point at 25 °C is the value that the paper computed from many tubes. One step of the left scale is a factor of ten.
:::

*Step 1.* 30 hours and 36 days. In a week only the hot tube shows a clear change.

*Step 2.* $\ln(6.5 \times 10^{-6}/2.2 \times 10^{-7}) = 3.39$, and the bracket is $\qty{2.73e-4}{K^{-1}}$. So $E_\mathrm{a} = \qty{103}{kJ/mol}$. The paper gives $\Delta H^\ddagger = \qty{98}{kJ/mol}$ from many tubes. The activation energy is larger than this by $RT$, about 3 kJ/mol (@law:pas-link-to-arrhenius). Two points came within 2 kJ/mol of it.

*Step 3.* $1.3 \times 10^{-10}\ \text{s}^{-1}$. The paper has $1.6 \times 10^{-10}$.

*Step 4.* 170 years from your number, and 137 from that of the paper.

*Step 5.* It moves by 10 to 12 percent, and in the other direction. If the hot tube is 5 percent too fast, the line is steeper and the cold end lies lower. So a long line makes a small fault larger.

*Step 6.* The single strand protects its C by a factor of 2.3. For the double strand the paper says more than a hundred, compared with the single one.

## What these numbers cannot do {#sec:dmg-tubes-limits}

*A line is a promise.* You measured between 90 and 130 °C and speak about 25 °C. This holds only if the same pass is used at both ends. Other papers found quite other slopes, from 12 to 29 kcal/mol [@lewis2016]. With the smallest of them the cold tube would run about thirty times faster. That is why the authors took so many tubes.

*A base is not a cell.* Free C in clean water is the simplest case. In a cell there are salts, proteins, and repair.

*No table was copied.* The paper has no open licence. So the page gives a few single numbers and sends you to the paper for the rest.
