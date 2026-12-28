---
title: Parts that warn
---

## Three ways to live with failure {#sec:tir-three-rules}

Every part fails if one only waits long enough. So the question for a designer is not "will it fail?" but "what happens on that day?". There are three answers.

[Safe life]{.idx}: take it out while it is still good. The part gets a number of loads or hours, far below the shortest life in the tests. Then it goes, even if it looks new. This is the rule for parts in which a crack would grow too fast to be found in time, such as the blades of a helicopter [@wikipediadamagetolerance2026]. It costs good parts, and it trusts that somebody counts the loads honestly [@wikipediasafelife2026].

[Safe crack]{.idx}: assume from the first day that there is a crack, as long as the longest one that your inspectors might miss. Then compute how long it takes to grow, and look several times on the way (@sec:tir-when-to-look). This works when the crack grows slowly, when the metal is tough, and when a person can get there with a lamp and a coil.

[A second path]{.idx}: let two or three parts share the load. When one breaks, the others hold until somebody sees it. Leonardo da Vinci wrote this about the cords in a wing of his flying machine: if one breaks, the other is there to do its work [@wikipediadamagetolerance2026].

::: figure fig:tir-second-path-for-the-load {fig=m3-13-second-path-for-the-load width=1}
One thick bar or three thin ones with the same area. In each picture one bar has just broken.
:::

Do the sum for the second path. Three bars carry a load at 80 MPa each. One breaks, and the other two carry it all: 120 MPa. They must bear this until the next look. And somebody must *see* that one is gone. A second path that nobody looks at is only a longer first path.

| Rule | It needs | It fails when |
|---|---|---|
| safe life | a count of loads, and tests of many parts | the loads were higher than the plan said |
| safe crack | tough metal and regular looks | nobody can reach the place, or the crack is too fast |
| second path | room and weight for more parts | the first break is never seen, or both parts age together |

## The rules have dates {#sec:tir-dates}

::: figure fig:tir-failing-by-year {fig=m3-13-failing-by-year width=1}
How the rules came. Dates from [@wikipediafatigue2026], [@wikipediaversaillesaccident2026] and [@faafirstjet2026].
:::

Few of these rules came from a quiet thought at a desk. In May 1842 the axle of a locomotive broke on the way from Versailles to Paris. The train caught fire. The doors of the carriages were locked, as was usual, and at least 52 people died [@wikipediaversaillesaccident2026]. Two rules came of it. In France the doors were no longer locked. And a commission proposed to test axles, to count their way, and to replace them after a safe distance. That is safe life, long before the word.

After the jet airliner of 1954 came the tests with whole cabins in a tank, and later the safe crack. When you next see somebody lie under a wing with a lamp, you know what they are looking for, and why again today.

What does this mean for the things that carry *you*? You are not an inspector, and you do not have to be one. A part of a bicycle, a ladder, a car or a climbing set that has a crack, a dent with a fold, or a new noise is no longer used until a person who has learnt it has looked at it. The reason is in @fig:tir-slow-then-fast: when a crack can be seen, most of its life is over.

::: check chk:tir-parts-that-warn
1. Which rule fits: the cable of a lift with many strands, a bolt deep inside a machine that nobody can reach, the skin of an aircraft?
2. Two cords share a load. Both are from the same roll, both hung in the same sun for eight years. Why is this a poor second path?
3. A manager says: "In five years of looking we never found a crack. Let us stop looking." What do you answer?
:::
