---
title: Two weights that trade a swing
---

**Not yet tested by a person.** All numbers below are computed. No one has done this experiment for us yet.

## The question

In @sec:eig-beats one pendulum gave all its motion to the other and got it back. We said that this is the sum of two steady swings. If that is true, you can measure the two steady swings first, each by itself. Then you can say how long the exchange takes *before* you see it. Can you?

::: lab lab:eig-pendulums (Two weights that trade a swing) {kind=home kit=kitchen materials="coin 20 pieces, paper-bag 2 pieces"}

Take sixty minutes. You need two chairs with straight backs, four heavy books, 3.5 m of soft string and a pair of scissors. For the weights you need twenty equal coins, two small paper bags and sticky tape. A ruler, a pen, paper and a phone as a clock are the instruments.

::: safety

- **Trips and falls:** the string hangs between two chairs, and in a dim room nobody sees it. Choose a place where nobody walks through, and hang a bright cloth over the string next to each chair. Nobody leaves the room while the string hangs. If you have to go, take the string down first. Take everything down at the end.
- **The chairs:** two books in the middle of each seat keep the chairs from tipping. Nobody sits, stands or climbs on them during the experiment. Tie the string to chairs only, and not to a lamp, a shelf or a door.
- **The weights:** ten coins in each bag are enough. Close the bags with tape. The bags are of paper, because a plastic bag over the face stops the breath. Use no glass and nothing hard or heavy, and let the bags swing 8 cm to each side and no more. Your face stays above the string and away from the bags.
- **Children and animals:** string, small bags and coins are dangerous for small children, who can choke on them or get the string round the neck. Children under six and pets stay out of the room, and everything goes back to its place at once.
- **The coins:** count them before and after. All 20 must be there again. Nobody puts a coin into the mouth. Wash your hands at the end, because many people have touched the coins.
- **Scissors:** sit down while you cut, and keep the points away from you and from others. A younger child cuts with an adult beside it.
- **Eyes:** soft string with a light bag on it does not snap, so this needs no safety glasses. A rubber band or a wire could jump into an eye. Use neither.
- **Throw away:** the string goes into the bin, and the bags to the waste paper.
- **If something goes wrong:** if somebody has swallowed a coin or cannot breathe, call the emergency number of your country at once. Do not make the person vomit. Write the number here before you start: ______.

:::

**Your work.**

1. *The string.* Put the chairs back to back, 1.2 m apart, with two books on each seat. Tie a string from one back to the other, at the same height on both sides. It should hang loosely.
2. *The bags.* Put ten coins into each bag and close it with tape. Cut two threads of the same string, 70 cm each, and tie one to each bag.
3. *The threads.* Tie the threads to the string, 20 cm apart and in the middle. From the knot to the middle of the bag it is 50 cm (@fig:eig-lab-setup). Compare the two threads with the ruler: they should be equal to 2 mm. Then set the string so that the knots hang 10 cm below its ends.
4. *Together* ((a) in @fig:eig-lab-runs). Pull both bags 8 cm toward you and let them go at the same moment. Measure the time of 20 swings. One swing is there *and* back. Do this three times, and take the mean $t_1$ of one swing.
5. *Against each other* (b). Pull one bag 8 cm toward you and push the other 8 cm away. Let go, and measure 20 swings, three times. This gives $t_2$.
6. *Your prediction.* The two modes come back into step when one is a whole swing ahead. This takes the time $t$ with $t/t_2 - t/t_1 = 1$. Compute it from your two numbers and write it down.
7. *One bag* (c). Now hold one bag still, pull only the other 8 cm toward you, and let both go. Wait until the first bag stands still for a moment, and start the clock. Stop it when this bag stands still the next time. Do this three times.

:::

::: figure fig:eig-lab-setup {fig=f1-09-lab-setup width=1}
The string from the front and from the side. The bags swing across the string, toward you and away from you.
:::

::: figure fig:eig-lab-runs {fig=f1-09-lab-three-runs width=1}
The three starts, seen from above. The first two keep their form, and the third is half of each.
:::

## Compare

- *Together.* One pendulum of 0.50 m needs 1.42 s for a swing. You will find a longer time, because the loose string swings too. The bags swing around the line between the two chairs, and that is 0.60 m above them. This makes 1.55 s, so 20 swings take 31.1 s.
- *Against each other.* The middle of the string now stays at rest, and the knots can move less. With the forces at the knots we compute 1.44 s, or 28.8 s for 20 swings.
- *The exchange.* From these two numbers it is $1/(1/1.442 - 1/1.554) = 20$ s from one rest to the next. Your numbers will be a little different. What counts is whether *your* prediction meets *your* clock.
- *How near is near enough?* The prediction comes from a small difference between two large numbers. If one of the two periods is wrong by 0.01 s, the 20 s become 18 or 22. @fig:eig-lab-expect shows this spread. It is why you measure 20 swings and not one. A difference of 3 s is no failure, and one of 10 s needs a reason.
- *If the first bag never comes to rest,* then the two pendulums are not equal. Measure the threads once more. @exr:eig-unequal-pendulums shows how much a small difference does.
- *The swings die down.* The air and the knots take away energy. The time of an exchange hardly changes, but the swings get smaller.

::: figure fig:eig-lab-expect {fig=f1-09-beat-data width=0.85}
The time of one exchange against the depth of the string, computed for the measures of the lab. The band shows what an error of 0.01 s in one period does.
:::

## Change one thing

The safety rules of the lab hold here too. If a chair moves when you pull the string tighter, stop.

- Pull the string tighter, so that the knots hang only 5 cm down. The coupling is weaker, and @fig:eig-lab-expect says 37 s. Look at the band before you trust your own prediction.
- Take five coins out of each bag. Which of your three times should change? (None. A bag of half the mass is pulled with half the force, by the earth and by the string.)
- Two bonds of carbon dioxide are such a pair, and the carbon atom is their string. But there the two modes differ by nearly a factor of two. How many swings would one exchange take? (About one. The slower mode makes $1333/(2349 - 1333) = 1.3$ swings until the faster one is a whole swing ahead, so nobody would call it an exchange.)
