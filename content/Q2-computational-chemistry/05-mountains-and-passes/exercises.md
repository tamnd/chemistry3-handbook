---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use 1 bohr = 52.918 pm, 1 $E_\mathrm{h}$ = 2625.5 kJ/mol, and $RT$ = 2.479 kJ/mol at 25 °C. All of this is work on paper.

## First steps

::: exercise exr:sad-lists {level=1 kind=data}
@fig:sad-problem-lists shows what a program printed at the end of three searches.

- *(a)* Count the numbers of each list. Is any list too long or too short?
- *(b)* Which shape is a valley, which one is a pass, and which one is neither?
- *(c)* In one list two numbers with a minus are equal. What does this tell you about the two motions?
- *(d)* Flat ammonia has equal numbers too, 1668 twice and 4036 twice. Is it therefore also neither a valley nor a pass?
:::

::: figure fig:sad-problem-lists {fig=q2-05-problem-two-waves-negative width=1}
For @exr:sad-lists. Water bent, water straight and ammonia flat, by HF/cc-pVDZ. All numbers in cm⁻¹.
:::

::: exercise exr:sad-which-place {level=1 kind=computation}
A small land has the height $E = x^3 - 3x + y^2$.

- *(a)* Find the two places where both slopes are zero.
- *(b)* Which one is a valley and which one is a pass? Give the two curvatures of each.
- *(c)* How high does a ball have to climb from the valley to the pass?
- *(d)* Start at (−0.5, 0.5) and take two steps with the rule of @law:sad-step, with no limit on their length. How far are you from the pass?
:::

::: exercise exr:sad-period {level=1 kind=context}
A hydrogen atom goes from one oxygen atom to another. The list of the pass begins with −1200. A blog says: "At the top, the hydrogen atom vibrates to and fro with a period of 28 femtoseconds."

- *(a)* How did the blog get 28 fs?
- *(b)* What is wrong with the sentence?
- *(c)* After a push the atom is 1 pm away from the top. How long does it take until it is 100 pm away, if the hill has the shape of a parabola? The distance grows by the factor 2.72 in each $1/(2\pi c\tilde\nu)$.
- *(d)* What becomes of the number if only the hydrogen atom moves and you put deuterium in its place?
:::

::: exercise exr:sad-rate-check {level=1 kind=computation}
A program gives $\Delta G^\ddagger$ = 40.0 kJ/mol for a turn at 25 °C. Take the law of Eyring (@law:pas-eyring) with $k_\mathrm{B}T/h = 6.21\times10^{12}\ \text{s}^{-1}$.

- *(a)* Compute the rate constant.
- *(b)* The method may be wrong by 4.0 kJ/mol to each side. Between which two numbers does the rate constant lie?
- *(c)* How exact must the barrier be, if the rate has to be right within a factor of two?
- *(d)* Guess first, then compute: does the same error of 4.0 kJ/mol do more harm at 25 °C or at 225 °C?
:::

## Two ideas, or a graph

::: exercise exr:sad-one-up-one-down {level=2 kind=derivation}
Near a flat place every land looks like $E = \tfrac12 b_1x^2 + \tfrac12 b_2y^2$, if you lay the axes along the main directions.

- *(a)* Let $b_1 < 0 < b_2$. Show that the step of @eq:sad-step brings you to the pass at once, from wherever you start.
- *(b)* Now let both curvatures be above zero, with $b_1 < b_2$. What does the same step do to $x$, and what to $y$? Where do you stand after three steps from $(0.01, 0.02)$?
- *(c)* What does this say about a search that begins near the bottom of a valley?
- *(d)* Real programs write each part as $-\dfrac{\mathbf v_i\cdot\mathbf g}{b_i - \lambda}$. Show that this goes up along the first direction and down along the second one for every $\lambda$ between $b_1$ and $b_2$.
:::

::: exercise exr:sad-ethane-turn {level=2 kind=data views=true}
Take ethane in its best shape and turn one end, while all bonds and angles stay as they are. @fig:sad-ethane-turn shows the energy, by B3LYP-D4/def2-TZVP. The numbers are {{ETH_LIST}} kJ/mol for 0°, 15°, 30°, 45° and 60°.

- *(a)* Where is the valley and where is the pass? How often does each of them come in a full turn?
- *(b)* Test the formula $V = \dfrac{V_0}{2}(1 - \cos 3\varphi)$ with the three points in the middle.
- *(c)* The barrier that people got from measurements is 12.25 kJ/mol [@cccbdbrotation2022]. What is the error of our 60°, computed minus reference?
- *(d)* In our turn nothing but the angle was allowed to move. Is the true pass of this method higher or lower than our point at 60°? Why?
- *(e)* **Three views.** What does this hill mean for the gas in a bottle, for one molecule, and for a person who computes?
:::

::: figure fig:sad-ethane-turn {fig=q2-05-problem-ethane-turn width=1}
For @exr:sad-ethane-turn. The energy of ethane over the staggered shape, computed here at five angles.
:::

::: exercise exr:sad-zero-point {level=2 kind=computation}
In a valley each wave has the energy $\frac12 hc\tilde\nu$, even in the coldest cold. In the lists of sheets 1 and 2 of @lab:sad-which-is-the-pass you have all waves of bent and of flat ammonia. The factor is 0.011963 kJ/mol for 1 cm⁻¹.

- *(a)* Compute the zero-point energy of the bent shape.
- *(b)* Compute it for the flat shape. What do you do with the number that has the i, and why?
- *(c)* By how much does the zero-point energy change the height of the pass?
- *(d)* The paper of 2001 has another change: 244 cm⁻¹ *upward* [@klopper2001]. It leaves the umbrella motion out on both sides. Do the same with your numbers and compare.
:::

::: exercise exr:sad-flat-by-symmetry {level=2 kind=derivation}
Let $h$ be the height of the nitrogen atom of ammonia over the plane of the three hydrogen atoms. The simplest land that is the same for $h$ and for $-h$ is
$$ E = E_0 - ah^2 + ch^4, \qquad a, c > 0 . $$

- *(a)* Why is there no term with $h$ and none with $h^3$? What is the slope at $h = 0$?
- *(b)* Show that the valleys lie at $h_0^2 = a/2c$, and that the pass is $V = a^2/4c$ higher.
- *(c)* Show that the curvature is $-4V/h_0^2$ on the pass and $+8V/h_0^2$ in the valleys. So the wavenumber of the valley is $\sqrt 2$ times the number in front of the i.
- *(d)* Put in $V$ = 21.1 kJ/mol, $h_0$ = 38 pm and the moving mass 2.49 u. What are the two wavenumbers?
:::

::: exercise exr:sad-wrong-end {level=2 kind=data}
A search has found four valleys and six passes. The way down from each pass was followed on both sides. The heights are in kJ/mol over valley A, and all of this is invented.

| Valley | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Height | 0 | 15 | 20 | −30 |

| Pass | One end | Other end | Height |
| --- | --- | --- | ---: |
| 1 | A | B | 62 |
| 2 | B | C | 48 |
| 3 | A | C | 71 |
| 4 | C | D | 55 |
| 5 | B | D | 80 |
| 6 | A | A | 12 |

- *(a)* Draw the valleys as points and the passes as lines between them. Is there a pass that joins A and D?
- *(b)* Which way from A to D has the lowest highest place? Draw its profile.
- *(c)* From which valley is the climb on this way the largest?
- *(d)* Pass 6 has one imaginary wavenumber. Somebody writes, "I found the transition state of the reaction A to D, with a barrier of 12." What kind of pass may it be, and which proof is missing?
:::

::: exercise exr:sad-methods-paragraph {level=2 kind=context}
**Read the methods paragraph.** This one is invented, but you will meet its brothers.

"The transition state was optimized with PBE and the 6-31G basis set. Frequency calculations gave an imaginary frequency. The barrier of the reaction is 31.4 kJ/mol. Therefore the reaction is fast at room temperature."

- *(a)* The second sentence leaves out one word that decides everything. Which one?
- *(b)* Which two of the three proofs does the paragraph not mention?
- *(c)* What do you not know about the number 31.4? Find three things.
- *(d)* Write the paragraph again, so that a stranger could repeat the work. Invent what you need, and say that it is invented.
:::

::: exercise exr:sad-guess-error {level=2 kind=data}
**Guess the error first.** The angle between two bonds of ammonia is 107.0° in the best calculations [@marquardt2013]. We computed it with seven sets, by HF and by B3LYP.

- *(a)* Before you look at the table: which sets of @fig:sad-barrier-sets will miss the angle by more than 3°, and will it be too wide or too narrow? Write down a list. The law @law:sad-both-shapes helps.
- *(b)* Now compute the errors, computed minus reference. Where were you wrong?
- *(c)* Set the errors of the angle beside the heights of the pass of @sec:sad-how-high. What do you see, and what is the reason?
- *(d)* One set gives a bad height and a good or even too narrow angle. Which one, and what does it teach?

| Set | HF | B3LYP |
| --- | ---: | ---: |
{{ANGLES}}

Table: Angle H-N-H in degrees, computed here.
:::

## Three stars

::: exercise exr:sad-splits {level=3 kind=derivation views=true}
A land has the height $E = -x^2 + (1 - x)\,y^2 + y^4$. A molecule comes over the pass at (0, 0) and goes on to larger $x$.

- *(a)* Show that (0, 0) is a pass, and that the steepest way down on this side runs along the line $y = 0$ for ever.
- *(b)* How does the ground bend *across* this line at $x = 0.5$, at $x = 1$ and at $x = 2$?
- *(c)* Where are the floors of the two valleys behind $x = 1$? How far below the line do they lie at $x = 3$?
- *(d)* **Three views.** Let the two valleys be two different products. What does one molecule do behind the pass? What do you find in the flask? And what would somebody say who has only the profile along $y = 0$?
:::

::: exercise exr:sad-island {level=3 kind=derivation}
A land is high all round its edge. Water rises in it slowly from below, and it comes up through the floor of every valley, so that all lakes have the same level.

- *(a)* What happens to the number of lakes when the water reaches the floor of a valley? What can happen when it reaches a pass? There are two cases.
- *(b)* What happens when it reaches a peak?
- *(c)* Follow the number "lakes minus islands". Show that valleys − passes + peaks = 1.
- *(d)* The land has five valleys. How many passes must it have at least?
- *(e)* Now take an island in the sea with five valleys. Turn the land upside down in your mind. How many passes has it at least?
:::

::: exercise exr:sad-tunnelling {level=3 kind=estimation}
A hydrogen atom moves in a reaction, and its rate constant is $1.0\times10^{5}\ \text{s}^{-1}$ at 25 °C. A program finds the pass, with 750i.

- *(a)* Which barrier $\Delta G^\ddagger$ does the law of Eyring make from this rate?
- *(b)* Some hydrogen atoms go through the hill and not over it (@sec:pas-tunnel). For a hill with the shape of a parabola, quantum mechanics makes the rate larger by the factor $\dfrac{u/2}{\sin(u/2)}$ with $u = hc\tilde\nu/k_\mathrm{B}T$. Take this as given, with the angle in radians. How large is the factor for 750i?
- *(c)* How high is the pass then?
- *(d)* With deuterium the list says 530i. What is the factor now?
- *(e)* The factor grows without limit when $u/2$ comes near $\pi$. At which temperature does this happen for 750i, and what does it tell you about the formula?
:::

::: exercise exr:sad-two-passes {level=3 kind=computation}
From one valley two passes lead to two products. A program gives $\Delta G^\ddagger$ = 60.0 kJ/mol for the first and 61.5 kJ/mol for the second.

- *(a)* In which ratio do the products form at 25 °C, if none of them ever comes back?
- *(b)* Each barrier may be wrong by 4.0 kJ/mol. Someone says, "So the ratio tells us nothing." When is he right, and when is he too strict?
- *(c)* Say that the *difference* is wrong by up to 4.0 kJ/mol. Between which two ratios does the truth lie?
- *(d)* How exact must the difference be, so that you can at least say which product is ahead?
- *(e)* What happens to the ratio at −73 °C?
:::

::: exercise exr:sad-deuterium {level=3 kind=derivation views=true}
Exchange the three hydrogen atoms of ammonia for deuterium, with 2.014 u in place of 1.008 u.

- *(a)* Which of these change: the height of the pass for nuclei at rest, the shape of the valley, the curvature at the pass, the number with the i?
- *(b)* Derive the moving mass of the umbrella motion of flat ammonia, and compute the ratio of the two imaginary wavenumbers.
- *(c)* The programs printed {{FLAT_I}}i and {{HEAVY_I}}i. Does your ratio fit?
- *(d)* On the curve of @fig:sad-not-the-line the lowest pair is {{LEV_01}} cm⁻¹ wide with hydrogen and {{LEV_D01}} cm⁻¹ with deuterium. By which factor does the umbrella turn more slowly? Compare it with the factor of (b), and say why it is so much larger.
- *(e)* **Three views.** What does the change mean for a clock that runs on ammonia, for the atom that goes through the wall, and for a person who computes?
:::
