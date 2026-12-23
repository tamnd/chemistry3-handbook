---
title: Which power?
---

A laboratory has one piece of DNA. That is far too little to see or to measure. So a machine copies it. It warms and cools the tube again and again, and in each round every piece becomes two. This is the polymerase chain reaction, PCR for short. How many rounds does it take to make a billion pieces out of one?

Suppose first that every round made *ten* pieces out of one. Then you would know the answer already. A billion is 1,000,000,000. It has nine zeros, so nine rounds would do.

But the machine doubles. You could go on by hand, 2, 4, 8, 16 and so on, until you pass a billion. There is a shorter way. On the ruler of powers of ten (@sec:lgs-second-ruler) a billion is 9 steps from 1. One doubling is 0.301 of a step. How often does 0.301 fit into 9?

$$ \frac{9}{\qty{0.301}{}} = \qty{29.9}{} $$ {#eq:lgs-rounds}

So 30 rounds are enough, as @fig:lgs-doublings shows. The answer agrees with a sheet of the National Human Genome Research Institute of the United States. It says that the process is repeated "as many as 30 or 40 times" and gives more than one billion copies [@genomepcr2020].

::: figure fig:lgs-doublings {fig=f1-02-doublings width=1}
Thirty doublings on the ruler of tens. Each jump is one round of the machine. Ten jumps come a little past a thousand, twenty a little past a million, and thirty a little past a billion.
:::

You found the rounds by *dividing*, although the pieces of DNA multiply. The place on the ruler made that possible. Now it gets a name.

## A question with a short name {#sec:lgs-question}

::: definition def:lgs-logarithm (Logarithm) {lean="none: a definition, with nothing to prove"}
The **decimal logarithm** of a positive number $x$ is the exponent that turns 10 into $x$. It is written $\log_{10} x$:
$$ y = \log_{10} x \qquad\text{means}\qquad 10^y = x. $$
:::

So $\log_{10}$ is a question: *ten to which power is this?* Whenever you meet the sign, read the question aloud. Then the first answers need no button. @fig:lgs-which-power has them as a picture.

- $\log_{10} 1000$: ten to which power is a thousand? The third. So it is 3.
- $\log_{10} 0.01$: ten to which power is a hundredth? The power $-2$.
- $\log_{10} 1$: ten to which power is one? The power 0.
- $\log_{10} 2$: ten to which power is two? This is the place of 2 on the ruler, 0.301.

The last line gives the second ruler of @sec:lgs-second-ruler its proper name. A number stands there at the place of its logarithm, so the ruler is a **logarithmic scale**.

::: figure fig:lgs-which-power {fig=f1-02-which-power width=1}
One question, five times. The upper row has the numbers, and the lower row has the answers. The arrow down asks for the logarithm, and the arrow up takes ten to that power.
:::

::: remark rem:lgs-new (If this is new to you)
Read @fig:lgs-which-power as a dictionary with two directions. From the exponent to the number you *take ten to the power*. From the number to the exponent you *take the logarithm*. Each undoes the other, like tying and untying a shoe. That is all there is to the word. When a formula with a logarithm confuses you, put $10^y$ or 100 in place of the letter and ask the question again.
:::

Try the question on zero. Ten to which power is 0? There is no answer, because each step to the left leaves a tenth, and never nothing. Ten to which power is $-5$? None again, because ten times itself, or one divided by tens, is always positive. So zero and the negative numbers have no logarithm. Your calculator says "Error", and it is right.

The logarithm itself may well be negative. $\log_{10} 0.01$ is $-2$. This tells you that the number is below 1, and no more than that.

## Three rules, and where they come from {#sec:lgs-rules}

Look at the lengths on the ruler once more. The way from 1 to 6 is the way from 1 to 2 and then the way from 1 to 3, put end to end. Six is two times three. Numbers multiply, and lengths add. @fig:lgs-three-rules has this and two more cases.

::: figure fig:lgs-three-rules {fig=f1-02-three-rules width=1}
The three rules as lengths. (a) Times 3: put the length of 3 behind the length of 2. (b) Divided by 2: take the length of 2 away from the length of 10. (c) Two to the power of 3: put the length of 2 three times.
:::

::: derivation der:lgs-rules (The three rules of logarithms) {lean="none: the library Mathlib has these three rules, and other proofs use them"}
Take two positive numbers $a$ and $b$. Call their logarithms $p$ and $q$. This is the same as saying
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ a = 10^p, \qquad b = 10^q. $$

<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
**Multiply.** By @eq:lgs-add the exponents add, so $ab = 10^p \times 10^q = 10^{p+q}$. Now ask the question about $ab$: ten to which power is it? The power $p + q$. So
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10}(ab) = \log_{10} a + \log_{10} b. $$ {#eq:lgs-product}

<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
**Divide.** In the same way $a/b = 10^{p-q}$, and
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10}\frac{a}{b} = \log_{10} a - \log_{10} b. $$ {#eq:lgs-quotient}

**Take a power.** $a^3$ is $a \times a \times a$, so its exponent is $p + p + p = 3p$. For $n$ factors it is $np$:
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10} a^n = n \log_{10} a. $$ {#eq:lgs-power}

Test each one with numbers that you can do in your head. $\log_{10}(100 \times 1000) = 2 + 3 = 5$, and 100,000 has five zeros. $\log_{10}(1000/10) = 3 - 1 = 2$. $\log_{10} 100^3 = 3 \times 2 = 6$, and a hundred times a hundred times a hundred is a million.
:::

The third rule has a second use. With $n = -1$ it says that $\log_{10}(1/a) = -\log_{10} a$. Turn a number over, and its logarithm changes its sign. The rule holds for $n = \frac12$ as well: the logarithm of a square root is half of the logarithm.

With @eq:lgs-power the sum of the thirty rounds takes one line. We want $2^n = 10^9$. Take the logarithm of both sides. The left side is $n \times 0.301$, and the right side is 9. So $n = 9/0.301$, as in @eq:lgs-rounds. The unknown was up in the exponent, and the logarithm has brought it down to the line. This is why chemists take logarithms so often. Time stands in the exponent of a decay, and energy stands in the exponent of a rate.

::: example ex:lgs-by-hand (Numbers with powers, by hand)
*From the number to the logarithm.* What is $\log_{10}$ of $\const[4]{N_A}$, without the unit? Split the number into its two factors and use @eq:lgs-product:
<!-- chb:allow U008 the number is taken apart by hand here -->
$$ \log_{10}(\qty{6.022}{} \times 10^{23}) = \log_{10} \qty{6.022}{} + 23 = \qty{0.78}{} + 23 = \qty{23.78}{}. $$

*From the logarithm to the number.* The logarithm of a number is $-3.30$. What is the number? Go down to the next whole number, $-4$, and see what is missing: $-3.30 = -4 + 0.70$. The place 0.70 belongs to 5. So the number is $5.0 \times 10^{-4}$.

*A check.* $5.0 \times 10^{-4}$ lies between $10^{-4}$ and $10^{-3}$, and $-3.30$ lies between $-4$ and $-3$. Do this check each time. It finds the most common slip, which is to read $-3.30$ as $-3 + 0.30$ and to get 0.0020.
:::

::: pitfall pit:lgs-sum (There is no rule for a sum)
$\log_{10}(100 + 100)$ is $\log_{10} 200 = 2.30$. It is not $2 + 2 = 4$. The rules know products, quotients and powers, because these are steps on the ruler. Adding is not a step on the ruler. When you see $\log_{10}(a + b)$, compute the sum first and take the logarithm after that.
:::

## Two strips that multiply {#sec:lgs-strips}

Long before there were pocket calculators, people used the first rule with their hands. You can do it too. Take two strips of squared paper, each a little longer than 10 cm. On both of them make ten marks at these distances from the left end:

| Mark | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cm | 0 | 3.0 | 4.8 | 6.0 | 7.0 | 7.8 | 8.5 | 9.0 | 9.5 | 10.0 |

These are the places from @sec:lgs-between, ten times as large.

Now lay one strip below the other, and move the lower one until its 1 is under the 2 of the upper one, as in @fig:lgs-slide-rule. Look at the 3 of the lower strip. Above it stands 6. Look at the 4, and above it stands 8. The strips multiply by 2.

::: figure fig:lgs-slide-rule {fig=f1-02-slide-rule width=1 interactive=slide-strips}
Two strips with the same marks. The lower one is moved to the right by the length of 2, which is 3.0 cm. Now each number of the lower strip stands below its double.
:::

Nothing in the paper can multiply. It adds two lengths, and @eq:lgs-product does the rest. An instrument with such strips is a [slide rule]{.idx}. It gives about three digits, and it leaves the power of ten to you: for $20 \times 0.3$ you find the same 6, and you count the zeros in your head.

## The shape of a logarithm {#sec:lgs-shape}

Draw $\log_{10} x$ against $x$ on ordinary paper, and you get @fig:lgs-log-curve. From 1 to 10 it rises by 1. To rise by one more it has to go to 100, and that is ten times the width of this graph. There is no top. A billion has the logarithm 9, and any height comes in the end. But it takes ever longer.

::: figure fig:lgs-log-curve {fig=f1-02-log-curve width=1}
The graph of $\log_{10} x$. Doubling $x$ always raises the curve by the same 0.30, whether you go from 1 to 2 or from 5 to 10. Left of 1 the curve is negative, and it falls without end as $x$ comes near 0.
:::

Look at the other end too. Close to zero the curve falls steeply. The part from 0 to 1 is only a small piece of the axis, but all negative logarithms live there. A pH meter works in this corner. It looks at concentrations far below 1 mol/L, and it can tell a millionth from a ten-millionth.

The graph is an old friend, turned over. @fig:lgs-mirror has the curve of $10^x$ beside it. Each point of one curve is a point of the other with its two numbers exchanged. $(0.30, 2)$ lies on the first and $(2, 0.30)$ on the second. That is what "undo" looks like in a picture.

::: figure fig:lgs-mirror {fig=f1-02-mirror width=0.75}
Ten to the power $x$, and the logarithm of $x$. Fold the page along the dashed line, and one curve falls on the other.
:::

::: check chk:which-power
1. Without a calculator: $\log_{10} 100{,}000$, $\log_{10} 0.0001$, $\log_{10} \sqrt{10}$.
2. $\log_{10} 3 = 0.477$. Find $\log_{10} 9$, $\log_{10} 30$ and $\log_{10} \frac13$.
3. The logarithm of a number is $-6.70$. What is the number?
4. How many rounds of PCR make a million pieces out of one? And how many make a million out of a thousand?
5. A page of homework says $\log_{10}(1000 - 10) = 3 - 1 = 2$. What is the right value, and what was the writer thinking of?
:::

So far each number has been a bare number, 2 or 1000 or $10^{-4}$. But a concentration is 0.001 *mol/L*, and it has a unit. Ten to which power is a mole in a litre? The question has no answer. How, then, can a pH meter take the logarithm of a concentration?
