---
title: Ba mươi bản sao
source: content/F5-programming-and-data-for-chemists/10-random-molecules/02-thirty-copies.md
source_hash: 1a083aed
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy lại tế bào ở đầu chương, với 30 bản sao và chu kì bán huỷ 10 phút. Định luật phân rã nói gì về *một* bản trong số ấy?

Nó không nói khi nào bản này mất đi. Nó nói về một xác suất: trong mười phút, bản này mất đi với xác suất một nửa. Trong thời gian ngắn hơn thì xác suất nhỏ hơn. Chỉ có thế, và điều đó như nhau cho mọi bản, ở mọi lúc, chừng nào bản ấy còn đó (@sec:fas-one-molecule-at-a-time). Vậy ta có thể chơi trò này.

## Một bước, một xác suất {#sec:rnd-one-step}

::: figure fig:rnd-one-step {fig=f5-10-one-step-one-chance width=1}
Một bước cho tám bản. Mỗi bản rút một số từ bánh xe. Nếu số ấy nhỏ hơn 4 thì bản đó mất đi. Xác suất của việc này là 4 trên 16, tức là một phần tư.
:::

Trước hết hãy chơi tay một ván nhỏ. Có tám bản, và ở mỗi bước một bản mất đi với xác suất một phần tư. Xúc xắc là bánh xe ở @ex:rnd-sixteen: 6, 1, 8, 11, 10, 5, 12, 15 và cứ thế. Trong mười sáu số có bốn số nhỏ hơn 4, nên "nhỏ hơn 4" là xác suất một phần tư.

*Bước thứ nhất.* Tám bản rút được 6, 1, 8, 11, 10, 5, 12, 15. Chỉ số thứ hai nhỏ hơn 4. Một bản mất đi, còn lại bảy.

*Bước thứ hai.* Bảy bản rút được 14, 9, 0, 3, 2, 13, 4. Ba số trong đó nhỏ hơn 4. Giờ còn bốn bản.

Định luật trơn tru nói $8 \times 0{,}75 = 6$ sau bước thứ nhất và 4,5 sau bước thứ hai. Ta được 7 và 4. Không bản nào biết gì về định luật, vậy mà ta không bao giờ ở xa nó.

::: algorithm alg:rnd-step (Các bản sao theo từng bước)
1. Chọn độ dài của một bước, và tính xác suất để một bản mất đi trong thời gian ấy.
2. Với mỗi bản còn lại, rút một số nằm giữa 0 và 1.
3. Nếu số ấy nhỏ hơn xác suất thì bản đó mất đi.
4. Đếm số bản còn lại và ghi ra.
5. Quay lại bước 2, cho đến khi hết giờ.
:::

```go file=examples/F5/dice/dice.go region=steps
// Steps follows n copies. In each step every copy that is left goes with the given
// chance. It gives the copies that are left at the start and after each step.
func Steps(n, steps int, chance float64, r *rand.Rand) []int {
    left := []int{n}
    for i := 0; i < steps; i++ {
        gone := 0
        for j := 0; j < n; j++ {
            if r.Float64() < chance {
                gone++
            }
        }
        n = n - gone
        left = append(left, n)
    }
    return left
}
```

Vòng lặp ngoài là các bước, vòng lặp trong là các bản. Ngăn `gone` đếm những bản mất đi, và chỉ khi mọi bản đã rút số xong thì số đếm mới được trừ khỏi `n`. Vậy bản nào mất đi trong bước này thì vẫn rút số trong bước này, và không bao giờ rút nữa sau đó.

## Xác suất trong một bước {#sec:rnd-chance-in-a-step}

Với một bước dài một phút thì xác suất lớn bao nhiêu, khi chu kì bán huỷ là mười phút? Câu trả lời nhanh là $k\,\Delta t$: hằng số tốc độ nhân với độ dài của bước. Với $k = \ln 2/\qty{10}{min} = \qty{0.0693}{min^{-1}}$, ta được 6,93 phần trăm. Câu trả lời đúng thì nhỏ hơn một chút.

::: derivation der:rnd-chance-in-a-step (Xác suất mất đi trong một bước) {lean="none: một bước bằng lời với định luật bậc một, người đọc kiểm tra bằng số"}
*Bước 1.* Xác suất để vẫn còn đó sau thời gian $\Delta t$ là e$^{-k\,\Delta t}$. Đây là định luật bậc một, đọc cho một bản (@der:fas-first-order).

*Bước 2.* Một bản hoặc vẫn còn đó, hoặc đã mất. Hai xác suất cộng lại bằng 1. Vậy xác suất mất đi là

$$ p = 1 - \mathrm{e}^{-k\,\Delta t}. $$

*Bước 3.* Với một bước ngắn, e$^{-k\,\Delta t}$ gần bằng $1 - k\,\Delta t$, và khi ấy $p$ gần bằng $k\,\Delta t$. Vậy câu trả lời nhanh chỉ tốt cho những bước ngắn.
:::

Hãy thử với một bước dài mười phút. Công thức đúng cho $1 - \mathrm{e}^{-0{,}693} = 0{,}5$, đúng như phải thế với một chu kì bán huỷ. Công thức nhanh cho 0,693. Còn với một bước dài hai mươi phút, công thức nhanh nói 1,39, một xác suất lớn hơn một, và đó là chuyện vô lí.

::: figure fig:rnd-kdt {fig=f5-10-k-times-dt-is-too-much width=1}
Xác suất mất đi trong một bước, theo độ dài của bước. Đường thẳng là câu trả lời nhanh $k\,\Delta t$, và đường cong là xác suất đúng. Chúng rời nhau từ sớm, và đường thẳng ra khỏi miền của các xác suất.
:::

::: example ex:rnd-fixed-step (Câu trả lời nhanh sai bao nhiêu?)
Giả sử một chương trình lấy $k\,\Delta t$ làm xác suất. Sau $s$ bước, phần còn lại là $(1 - k\,\Delta t)^s$, nên chương trình cư xử như một chất có chu kì bán huỷ khác, $\Delta t \ln 2/(-\ln(1 - k\,\Delta t))$. Hãy so nó với chu kì bán huỷ đúng $\ln 2/k$.

| $k\,\Delta t$ | Xác suất đã dùng | Xác suất đúng | Sai số của chu kì bán huỷ |
| ---- | ---- | ---- | ---- |
| 0,01 | 0,0100 | 0,00995 | −0,5 phần trăm |
| 0,1 | 0,100 | 0,0952 | −5,1 phần trăm |
| 0,5 | 0,500 | 0,393 | −28 phần trăm |

Quy tắc nhẩm: chu kì bán huỷ bị ngắn đi một phần bằng chừng nửa $k\,\Delta t$. Với xác suất đúng thì không có sai số ấy, dù bước dài bao nhiêu.
:::

Với một phút, xác suất đúng là $1 - \mathrm{e}^{-0{,}0693} = 0{,}0670$. Chương trình tiếp theo theo dõi một tế bào trong một giờ và cứ mười phút in một dòng, bên cạnh là định luật trơn tru.

```go file=examples/F5/cmd/10-minutes/main.go region=minutes
    k := math.Ln2 / 10           // per minute
    chance := 1 - math.Exp(-k*1) // for a step of 1 minute
    left := dice.Steps(30, 60, chance, dice.New(seed))
    for t := 0; t <= 60; t = t + 10 {
        curve := 30 * math.Exp(-k*float64(t))
        fmt.Printf("%2d min: %2d left, curve %4.1f\n", t, left[t], curve)
    }
```

```text
$ go run ./F5/cmd/10-minutes
seed 10
 0 min: 30 left, curve 30.0
10 min: 14 left, curve 15.0
20 min:  8 left, curve  7.5
30 min:  5 left, curve  3.8
40 min:  2 left, curve  1.9
50 min:  2 left, curve  0.9
60 min:  1 left, curve  0.5
```

::: figure fig:rnd-stairs {fig=f5-10-stairs-and-curve width=1}
Năm tế bào với các hạt giống từ 10 đến 14, và đường cong trơn. Mỗi tế bào đi xuống theo bậc thang của riêng mình. Đường cong không phải là bậc thang nào trong số đó. Nó là trung bình của mọi tế bào có thể có.
:::

::: figure fig:rnd-thirty-dots {fig=f5-10-thirty-dots width=1 interactive=thirty-dots}
Năm tế bào sau mười phút. Vòng tròn rỗng là một bản đã mất. Trên trang web, bạn đi qua cả giờ ấy từng phút một.
:::

::: pitfall pit:rnd-even-dice (Xúc xắc tốt quá mức)
Hãy trở lại bánh xe có 16 chỗ. Trong một vòng, mỗi số đến đúng một lần, nên trong mười sáu số có đúng bốn số nhỏ hơn 4. Nếu một tế bào có 16 bản và mỗi bản rút một lần, thì trong tế bào này có đúng bốn bản mất đi, trong tế bào kế tiếp cũng vậy, và trong mọi tế bào đều vậy. Trung bình thì đúng, còn độ phân tán bằng 0. Một bánh xe ngắn đều đặn quá nên không thể là ngẫu nhiên. Bài kiểm thử cho một chương trình ngẫu nhiên phải nhìn cả độ phân tán chứ không chỉ nhìn trung bình.
:::

## Một nghìn tế bào {#sec:rnd-many-cells}

Một tế bào chẳng chứng minh được gì. Nhưng máy tính làm đầy một nghìn tế bào trước khi bạn kịp lật trang. Phương pháp rút ra nhiều trường hợp ngẫu nhiên rồi lấy câu trả lời từ trung bình và độ phân tán của chúng gọi là **phương pháp Monte Carlo**, theo tên một thành phố có sòng bạc nổi tiếng.

```go file=examples/F5/cmd/10-cells/main.go region=thousand
    r := dice.New(seed)
    cellsWith := make([]int, copies+1)
    counts := []float64{}
    for i := 0; i < cells; i++ {
        left := dice.Steps(copies, 1, 0.5, r)[1]
        cellsWith[left]++
        counts = append(counts, float64(left))
    }
    mean, spread := dice.MeanSpread(counts)
```

Bước bây giờ dài đúng một chu kì bán huỷ, nên xác suất là 0,5. Hàm `Steps` cho số bản lúc đầu và sau bước ấy, và `[1]` lấy số thứ hai. Kết quả in ra có một dòng cho mỗi số đếm đã gặp. Chúng tôi in lại và bỏ bớt hai đầu.

```text
$ go run ./F5/cmd/10-cells
seed 10
the first 20 cells: 15 16 10 19 15 13 16 16 17 12 17 17 13 22 14 15 14 9 16 16
mean 14.91, spread 2.78
...
13 copies left in 97 cells
14 copies left in 136 cells
15 copies left in 146 cells
16 copies left in 143 cells
17 copies left in 107 cells
...
```

Trung bình là 14,91, gần với 15. Hai mươi số đầu là các tế bào trong @fig:rnd-opening. Và đúng 15 bản còn lại ở 146 trong một nghìn tế bào: cứ bảy tế bào thì có một.

Với câu hỏi nhỏ này, ta chẳng cần máy tính. Mỗi bản giống như một đồng xu, và với các đồng xu thì người ta đã biết các xác suất (@def:cha-binomial).

::: figure fig:rnd-how-often {fig=f5-10-how-often-fifteen width=1}
Mỗi số đếm đến bao nhiêu lần sau một chu kì bán huỷ, cho một tế bào lúc đầu có 30 bản. Các cột là xác suất chính xác, và các chấm là một nghìn tế bào của chương trình.
:::

::: example ex:rnd-fifteen (Bao nhiêu lần thì được mười lăm?)
Từ 30 bản, có 155 117 520 cách để còn lại đúng 15, và tất cả có $2^{30}$ = 1 073 741 824 cách. Xác suất là số này chia cho số kia, 0,1445.

| Số bản còn lại | Xác suất, tính bằng phần trăm |
| ---- | ---- |
| đúng 15 | 14,4 |
| 14 hoặc 16 | mỗi số 13,5 |
| từ 12 đến 18 | 80,0 |
| từ 10 đến 20 | 95,7 |
| ít hơn 10 | 2,1 |

Độ phân tán là $\sqrt{30 \times 0{,}5 \times 0{,}5} = 2{,}74$ (@der:cha-spread), và chương trình được 2,78. Vậy đây là câu trả lời cho câu hỏi của chương: đúng 15 thì chừng bảy tế bào mới có một, nhưng gần như lúc nào số đếm cũng không cách nó quá 5.
:::

Hãy nói điều đó bằng một câu dùng được trong phòng thí nghiệm. Nếu một định luật cho bạn một số đếm khoảng $N$, và mỗi vật được đếm hành động riêng rẽ, thì một chỗ lệch cỡ $\sqrt{N}$ chưa phải là tin gì mới. Sau một chu kì bán huỷ, độ phân tán còn nhỏ hơn một chút, $\sqrt{N/2}$, vì số bản lúc đầu đã cố định.

## Càng nhiều bản, càng ít nhiễu {#sec:rnd-more-copies}

Vì sao trong bài học đầu tiên về phân rã chẳng ai nói với bạn điều này? Vì ở đó chất nằm trong một cái bình. Một phần mười milimol có $6 \times 10^{19}$ phân tử. Độ phân tán của một số đếm như thế là vài tỉ phân tử. Nghe thì nhiều, nhưng nó chỉ là chừng một phần mười tỉ của tất cả. Không cái cân nào thấy được.

::: figure fig:rnd-noise {fig=f5-10-more-copies-less-noise width=1}
Phần còn lại, cho 30, 300 và 30 000 bản, mỗi lần theo dõi một giờ bằng các bước một phút. Tính với hạt giống 10. Với 30 000 bản, các bậc thang nhỏ quá không nhìn ra, và hình cho thấy một đường cong trơn.
:::

Độ phân tán lớn lên theo căn của số bản, nhưng chính số bản còn lớn nhanh hơn. Sau một chu kì bán huỷ, độ phân tán của *phần* còn lại là $0{,}5/\sqrt{N}$: 9 phần trăm với 30 bản, 2,9 phần trăm với 300 bản, và 0,29 phần trăm với 30 000 bản. Vậy định luật trơn tru không phải là một định luật khác. Nó là dáng vẻ của sự ngẫu nhiên ở từng phân tử, khi có rất nhiều phân tử.

::: misconception mis:rnd-small-sample (Một mẫu nhỏ trông giống như định luật)
*Ý nghĩ:* nếu trong mười phút một nửa số bản mất đi, thì trong 30 bản có 15 bản mất đi, hoặc ít ra là 15 với một sai số đo nhỏ.

*Điều đúng:* số đếm thì chính xác. Chẳng ai đo dở cả. Chính 30 phân tử ấy không khớp với 15, và sáu trong bảy tế bào còn lại một số khác (@sec:rnd-many-cells). Amos Tversky và Daniel Kahneman đã đặt cho một bài báo về loại ý nghĩ này nhan đề "Belief in the law of small numbers", nghĩa là niềm tin vào định luật số nhỏ [@tversky1971]. Chúng tôi chỉ biết nhan đề của nó. @fig:rnd-error-half cho thấy hình sai và một hình đúng.
:::

::: figure fig:rnd-error-half {fig=f5-10-error-half-means-fifteen width=1}
Sáu tế bào sau một chu kì bán huỷ. Bên trái là ý nghĩ sai, với 15 bản trong mỗi tế bào. Bên phải là sáu tế bào của chương trình.
:::

::: check chk:thirty-copies
1. Hãy nhìn @fig:rnd-check-how-often. Xác suất để còn lại đúng 20 trong 30 bản là bao nhiêu? Và để còn lại từ 20 bản trở lên?
2. Một phân tử có chu kì bán huỷ 10 phút. Xác suất để một bản mất đi trong vòng 20 phút là bao nhiêu? Công thức nhanh $k\,\Delta t$ nói gì?
3. Với một tế bào có 30 bản, sau một chu kì bán huỷ một chương trình in ra các số đếm 15, 15, 14, 15, 15, 15. Bạn sẽ hỏi người viết nó điều gì?
4. Bạn cần một phần còn lại đúng đến khoảng 1 phần trăm. 300 bản có đủ không?
:::

::: figure fig:rnd-check-how-often {fig=f5-10-check-how-often width=0.9}
Dùng cho câu 1 của phần tự kiểm tra ở trên. Mỗi cột có ghi xác suất của nó, tính bằng phần trăm.
:::

Trong tất cả những việc này, ta bắt đồng hồ gõ từng phút, kể cả những phút chẳng có gì xảy ra. Chương trình có thể đi thẳng đến sự kiện tiếp theo không?
