---
title: The price list
---

You have a method, a set and a molecule. Before you start the run, one question should be answered: will it end today? Many people find out by waiting. You can do better with one small run and a calculator.

## Powers of the size {#sec:lev-powers}

@ex:lev-integrals counted the pushes: twice as many functions, sixteen times as many numbers. Other parts of a method have other powers. A sum over two full levels and two empty ones, with one more step to prepare it, gives the fifth power for MP2. The triples of CCSD(T) take three full levels and four empty ones, and this gives the seventh.

::: law law:lev-scaling (The price of a larger molecule) {lean="none: a statement about programs, counted, and only in part tested here"}
For one method and one kind of set, the time of a large calculation grows with a fixed power of the number of functions $K$,
$$ t = c\,K^p . $$ {#eq:lev-scaling}
The power $p$ is about 3 for a functional without exchange from HF when the pushes are fitted, 4 for HF and for a hybrid, 5 for MP2 and 7 for CCSD(T).
:::

The growth of the price with a power of the size is called the **cost scaling** of the method. Bursch and others give the same powers for functionals: three without exchange from HF, four with it, and five when a part of MP2 is mixed in [@bursch2022].

The powers hold for large molecules. A small molecule spends its time on other things: on reading the input, on the first guess, on the grid. And one with thousands of atoms can do better than the power, because far parts of it do not feel each other and a good program skips them.

::: example ex:lev-twice-as-large (Twice as large)
*A run took 10 minutes. How long does it take for a molecule that is twice as large, in the same kind of set?*

*The formula.* The constant $c$ is the same for both, so it cancels: $t_2/t_1 = (K_2/K_1)^p = 2^p$.

*The numbers.* For $p = 3$ the factor is 8, and the run takes 80 minutes. For $p = 4$ it is 16, and it takes 2.7 hours. For $p = 5$ it is 32, 5.3 hours. For $p = 7$ it is 128, and it takes 21 hours.

*The other way round.* You get a computer that is 128 times as fast. With CCSD(T) you can now treat a molecule that is twice as large, and no more.

*What was left out.* The memory. A run that does not fit into the memory writes to the disk and becomes slower than the formula says.
:::

::: figure fig:lev-twice {fig=q2-02-twice-as-large width=1}
Twice as large, four prices. The small square on the left is the time of the small molecule. The others are the times for twice the size, drawn as areas.
:::

This also answers the question at the beginning of the chapter. One minute, the seventh power, twice the size: 128 minutes, about two hours.

## Our own clock {#sec:lev-chains}

Is it true? We took unbranched alkanes with one to eight carbon atoms, and B3LYP in the set def2-SVP. Each further carbon atom brings 24 functions. Beside them we put two much cheaper methods with longer chains: GFN2-xTB and MMFF94, a force field, which has no electrons at all. Each run had one thread on a server that other people use, too. A time holds the energy and its slope.

::: figure fig:lev-chains {fig=q2-02-time-for-growing-chains width=1}
The time of one energy with its slope for chains of carbon atoms, by B3LYP/def2-SVP, by GFN2-xTB and by the force field MMFF94. Both scales have equal steps for equal factors. The slope of a line is the power, and the dashed line has the power 4. Measured here, one thread.
:::

B3LYP takes 7 s for methane and 166 s for octane. Butane has 106 functions and octane 202, and the time grows from 57 to 166 s. This is the power 1.7 and not 4. Is the law wrong? No, our molecules are small. Much of the time goes into parts with a lower power, such as the grid. And in a chain the far parts share no functions, so the program skips many pushes. The law is the careful guess here: by the power 4 octane would take 13 times as long as butane, and it took 3 times as long.

The distance between the lines is larger than any power. For butane B3LYP takes 57 s and GFN2-xTB 0.06 s, a thousand times less. The force field takes less than a ten-thousandth of a second.

::: remark rem:lev-to-come (Numbers that are still to come)
MP2 and CCSD(T) have no line in @fig:lev-chains. Our own runs for them have not ended yet. Their powers 5 and 7 in @law:lev-scaling are counted from the sums, and we have not measured them. When the runs have ended, their times will stand here. We leave the place open and put no number into it.
:::

::: pitfall pit:lev-seconds (Seconds are not a property of a method)
Do not take a time from this page as the time of your own run. It depends on the program, on the processor, on the memory and on how much else the computer is doing. The powers travel better than the seconds. So measure a small molecule on your own computer and scale from there.
:::

## The program for the price {#sec:lev-program}

Two short functions are enough for a first estimate.

```go file=examples/Q2/price/price.go region=integrals
// Integrals is the number of different pushes (ab|cd) for so many functions.
func Integrals(functions int) int {
    pairs := functions * (functions + 1) / 2
    return pairs * (pairs + 1) / 2
}
```

```go file=examples/Q2/price/price.go region=time
// Time is the time of a larger job from the measured time of a small one,
// if the time grows with a fixed power of the size.
func Time(small float64, times float64, power float64) float64 {
    return small * math.Pow(times, power)
}
```

From the folder `examples` you start them like this:

```text
$ go run ./Q2/cmd/02-price
   7 functions       406 integrals  0.00000 GB
  13 functions      4186 integrals  0.00003 GB
  24 functions     45150 integrals  0.00036 GB
  58 functions   1464616 integrals  0.01172 GB
 115 functions  22247785 integrals  0.17798 GB
power 3: twice the size costs   8 times the time
power 4: twice the size costs  16 times the time
power 5: twice the size costs  32 times the time
power 7: twice the size costs 128 times the time
```

## Memory is a price, too {#sec:lev-memory}

Each number takes eight bytes. For 115 functions the integrals fill 0.18 gigabytes, and any laptop has room for them. For 1000 functions they would fill about 1000 gigabytes. So a program for larger molecules does not keep them. It makes them again in each round, or it fits them with a smaller table.

::: figure fig:lev-memory {fig=q2-02-memory-is-a-price-too width=1}
What has to be kept, against the number of functions: the cloud, the fitted pushes, all pushes, the double lifts of CCSD. The two lines across are 16 gigabytes, a usual laptop, and 1 terabyte. Counted with three fitting functions for each function, and with one full level for nine empty ones.
:::

The double lifts of coupled cluster are worse, because the program cannot make them again. There is one number for each two full and two empty levels, and all of them are changed in each round. A run that asks for more memory than the computer has stops, often after hours. So estimate this number first, and then the time (@fig:lev-guess-time).

::: figure fig:lev-guess-time {fig=q2-02-guess-the-time width=1 interactive=guess-the-time}
From a small run to your job. The small run took one minute. You choose the power of the method and how many times as large the new molecule is, and read off the time. The lines are @eq:lev-scaling and no measurement.
:::

## Cheap first, dear last {#sec:lev-gates}

Nobody has to pay the highest price for every molecule. Most studies go through gates (@fig:lev-gates). A cheap method looks at thousands of shapes. A functional takes the best twenty and finds their structures. The dearest method gets the last two or three, and only for one energy each.

::: figure fig:lev-gates {fig=q2-02-cheap-first-dear-last width=1}
Three gates. At each gate fewer candidates are left, and each one costs more. The numbers are an example.
:::

This is the reason for the two slashes. The structure comes from one gate and the energy from the next. It works because errors in a structure cost little energy near the bottom of a valley, where the surface is flat. There is one risk in it: what the first gate throws away never comes back. So the first gate has to be wide. Chapter 7 tells how wide.

::: check chk:lev-finish
1. It is Friday, 6 pm. Which of the four jobs in @fig:lev-finish end before Monday, 8 am?
2. One method needs 10 s for 58 functions and 160 s for 116. What is its power?
3. Name one reason why a small molecule does not follow the power.
:::

::: figure fig:lev-finish {fig=q2-02-check-can-it-finish width=0.95}
For question 1 of @chk:lev-finish. Four jobs. For each you know a small run, the power, and how much larger the new molecule is.
:::
