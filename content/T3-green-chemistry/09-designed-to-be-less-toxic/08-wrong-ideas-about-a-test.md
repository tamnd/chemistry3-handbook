---
title: Wrong ideas about tests
---

Four ideas stand between a reader and a test report. We looked for a study that counts how many people hold them, and in particular for one that measures the mistake with the base rate; for this book none was read. So the four are our own guess, from what people say when a report lands on the table.

::: misconception mis:dlt-tested-means-harmless (Tested means harmless)
**The idea.** It was tested and nothing was found. So it is safe.

**Why it feels right.** A test is work, and work should settle the question. And most of the time the thing truly is fine, so the report is usually borne out.

**What is wrong.** "Nothing found" is a bound, not a zero (@sec:dlt-nothing). Twenty clean tests leave room for harm in as many as fourteen of a hundred (@rem:dlt-rule-of-three), and every test looks through one window only: a test in a flask of cells cannot see what a whole body would do, and a short test cannot see a slow harm. "Tested" is the start of a sentence whose second half is *for what, how hard, and for how long*.

**A test.** A label reads "tested, no harmful effects known". Name two questions you would ask before you read it as "safe", and say which one @fig:dlt-error-tested-means-harmless answers.
:::

::: figure fig:dlt-history-tests-in-a-dish {fig=t3-09-history-tests-in-a-dish width=1}
From a whole animal, to a slice of one organ, to cells in a dish, to a formula in a computer: each step is faster and cheaper, and each sees less. Beside each is the one question it cannot answer. A drawing.
:::

::: figure fig:dlt-error-tested-means-harmless {fig=t3-09-error-tested-means-harmless width=1}
Zero signs in twenty tests, drawn as a point at zero with the bar of what could still be hiding: up to about fourteen in a hundred. The point is small; the bar is long. Computed at about nineteen chances in twenty, no real substance.
:::

::: misconception mis:dlt-program-knows (The program knows)
**The idea.** A computer read the formula and gave its answer. A machine does not guess.

**Why it feels right.** The program is fast, it is the same each time, and it puts a number after the comma. That looks like knowledge.

**What is wrong.** A program learned from the molecules it was shown, and it is a structural alert with more arithmetic (@def:dlt-structural-alert): sure-footed on molecules like its examples, and adrift on a molecule unlike any of them. It never measured the new molecule; it compared it to old ones. The data lab showed the plainest form of this: even a fixed rule did a little worse on the substances held back (@sec:dlt-lab-judges), and a program with many knobs can do much worse.

**A test.** @fig:dlt-error-computer-knows shows the same program sure inside the family it learned and wild outside it. For a brand-new kind of molecule, which of the two are you about to trust, and what one fact would tell you which case you are in?
:::

::: figure fig:dlt-error-computer-knows {fig=t3-09-error-computer-knows width=1}
A program's guess against the truth, for molecules inside the family it learned and for molecules outside it. Inside, the points hug the line; outside, they scatter. Invented, to show the shape.
:::

::: misconception mis:dlt-yes-is-sure (A yes of a good test is nearly sure)
**The idea.** The test finds nine in ten and clears nine in ten. So when it says "harmful", it is about nine in ten right.

**Why it feels right.** Two nines are near one, and the mind reads "finds nine in ten" as "a yes is nine in ten right". The two sound the same and are not.

**What is wrong.** A yes is worth the true alarms over all alarms, and when harm is rare the false alarms are many (@sec:dlt-worth). With that same test, and harm in one molecule of twenty, a yes is right about a third of the time, not nine in ten (@eq:dlt-value-of-a-yes). How good the test is and how common the harm is are two different numbers, and the yes needs both.

**A test.** The same test is used in a library where harm is one molecule in two hundred, not one in twenty. Does a yes grow worth more or less, and roughly how much (@fig:dlt-rare-makes-weak)?
:::

::: misconception mis:dlt-natural-mild (Natural is mild)
**The idea.** A substance from a plant or a mineral is gentle; the harm comes from the made ones.

**Why it feels right.** "Natural" is sold as safe on a thousand packs, and some made substances have indeed done great harm.

**What is wrong.** Where a substance comes from tells you nothing about any of the three gates (@sec:dlt-reach): not whether it reaches you, not whether it is taken up, not whether it fits a target. A plant makes its strongest substances exactly so that they *do* act on an animal. The body reads shape and dose, never a label of origin. This is the misconception *natural is harmless* of @mis:hzx-natural-harmless, met again where tests are read: a test judges a molecule by what it does, and it never asks where the molecule was born.

**A test.** Two molecules have the same formula and shape; one was taken from a plant and one was built in a works. By how much should the gate of *act* treat them differently, and why?
:::
