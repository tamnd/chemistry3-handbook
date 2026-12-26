---
title: Bản tiếp theo mất đi
source: content/F5-programming-and-data-for-chemists/10-random-molecules/03-the-next-one-goes.md
source_hash: 3af98fc4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nửa giờ cuối của tế bào ấy, gần như chẳng có gì xảy ra. Chương trình vẫn gieo xúc xắc, hết phút này đến phút khác, và hầu như lần nào cũng uổng công. Người ngồi trông ấm nước thì khôn hơn. Bà ấy không hỏi từng giây xem nước sôi chưa. Bà ấy hỏi: tôi phải đợi bao lâu nữa?

## Ba mươi cái đồng hồ {#sec:rnd-clocks}

Hãy nghĩ đến 30 bản, mỗi bản có một cái đồng hồ báo thức. Không ai biết khi nào một cái đồng hồ sẽ reo, nhưng trung bình nó reo sau thời gian $1/k$. Với chu kì bán huỷ mười phút, đó là $\qty{10}{min}/\ln 2 = \qty{14.4}{min}$. Con số này dài hơn chu kì bán huỷ, vì có vài cái đồng hồ reo rất muộn.

Bây giờ bạn không đợi một cái đồng hồ định sẵn. Bạn đợi cái *đầu tiên* trong số chúng. Có ba mươi cái đồng hồ thì chẳng mấy chốc sẽ có cái reo.

::: figure fig:rnd-next {fig=f5-10-who-goes-next width=1}
Ba mươi bản với đồng hồ của chúng. Ta không hỏi cái nào reo. Ta hỏi khi nào cái đầu tiên reo, và sau đó còn lại 29.
:::

::: derivation der:rnd-waiting-time (Khoảng đợi đến sự kiện tiếp theo) {lean="none: một bước bằng lời từ xác suất cho một bản đến xác suất cho mọi bản"}
*Bước 1.* Một bản vẫn còn đó sau thời gian $t$ với xác suất e$^{-kt}$.

*Bước 2.* Sau thời gian $t$ vẫn chưa có gì xảy ra, nếu cả $N$ bản đều còn đó. Chúng hành động riêng rẽ, nên các xác suất nhân với nhau. Xác suất để chưa có gì xảy ra là

$$ \left(\mathrm{e}^{-kt}\right)^N = \mathrm{e}^{-Nkt}. $$

*Bước 3.* Đây là định luật của một bản duy nhất có hằng số tốc độ $Nk$. Khoảng đợi trung bình của một bản là $1/k$. Vậy khoảng đợi trung bình đến sự kiện tiếp theo là

$$ \text{khoảng đợi trung bình} = \frac{1}{N k}. $$

*Bước 4.* Để rút ra một khoảng đợi, hãy rút một số $u$ nằm giữa 0 và 1, và cho $1 - u$ là xác suất để chưa có gì xảy ra: $\mathrm{e}^{-Nkt} = 1 - u$. Khi đó

$$ t = \frac{-\ln(1 - u)}{N k}. $$

Ta lấy $1 - u$ chứ không lấy $u$, vì xúc xắc có thể cho 0 nhưng không bao giờ cho 1, mà logarit của 0 thì không có.
:::

Với 30 bản, khoảng đợi trung bình là $\qty{14.4}{min}/30 = \qty{0.48}{min}$, chừng nửa phút. Với 3 bản, nó là 4,8 phút, và bản cuối cùng bắt bạn đợi trung bình 14,4 phút.

::: figure fig:rnd-waits {fig=f5-10-waits-get-longer width=1}
Khoảng đợi trung bình đến sự kiện tiếp theo, theo số bản còn lại. Khi có nhiều bản, lúc nào cũng có chuyện xảy ra, còn hai bản cuối cần chừng bằng thời gian của hai mươi bốn bản đầu cộng lại.
:::

## Từ sự kiện này đến sự kiện khác {#sec:rnd-events}

::: algorithm alg:rnd-next (Các bản sao đi từ sự kiện này đến sự kiện khác)
1. Đặt đồng hồ về 0.
2. Rút một số $u$ nằm giữa 0 và 1.
3. Tính khoảng đợi $-\ln(1-u)/(Nk)$, với $N$ là số bản còn lại.
4. Cho đồng hồ đi tiếp một đoạn bằng khoảng đợi. Đúng lúc ấy một bản mất đi.
5. Nếu còn bản nào thì quay lại bước 2.
:::

Hãy làm ba sự kiện đầu bằng tay, với ba số đầu của hạt giống 10. Hằng số tốc độ là $k = \qty{0.0693}{min^{-1}}$.

| Số bản còn lại | $u$ | $-\ln(1-u)$ | Khoảng đợi, min | Đồng hồ, min |
| ---- | ---- | ---- | ---- | ---- |
| 30 | 0,7850 | 1,537 | 0,739 | 0,74 |
| 29 | 0,0593 | 0,0611 | 0,030 | 0,77 |
| 28 | 0,1476 | 0,160 | 0,082 | 0,85 |

Trong phút đầu tiên, ba bản đã mất. Hai bản trong đó mất gần như cùng lúc. Trông như có nguyên nhân gì đó, mà lại là ngẫu nhiên.

```go file=examples/F5/dice/dice.go region=decay
// Decay gives the time at which each of n copies goes, in the order in which they
// go. The rate constant k is for one copy, and the times are in the unit of 1/k.
func Decay(n int, k float64, r *rand.Rand) []float64 {
    times := []float64{}
    t := 0.0
    for n > 0 {
        wait := -math.Log(1-r.Float64()) / (float64(n) * k)
        t = t + wait
        times = append(times, t)
        n = n - 1
    }
    return times
}
```

Dòng có `wait` là bước 3. Hàm trả về các thời điểm theo thứ tự của chúng, mỗi bản một thời điểm. Nó không có độ dài của bước, nên không ai chọn nhầm được. Những điều ta phải dè chừng về $k\,\Delta t$ ở @sec:rnd-chance-in-a-step, giờ chẳng còn gì để lo.

```text
$ go run ./F5/cmd/10-last
seed 10
one cell, minutes: 0.7 0.8 0.9 1.8 2.1 2.5 3.2 4.3 4.9 6.7 6.8 7.3 8.2 9.5 10.6
11.2 11.8 11.8 12.0 13.3 13.4 13.4 16.7 19.4 27.4 32.3 32.7 33.8 34.1 93.1
1000 cells: half of the copies gone after 9.73 min, spread 2.58
1000 cells: the last copy gone after 57.1 min, spread 18.6
```

Chúng tôi ngắt đôi dòng dài cho vừa trang. Bản thứ mười lăm mất đi sau 10,6 phút, vậy một nửa đã mất vào lúc gần với chu kì bán huỷ. Nhưng hãy nhìn đoạn cuối. Ở phút 34 còn một bản, và nó ở lại thêm một giờ nữa.

::: figure fig:rnd-no-empty {fig=f5-10-no-empty-steps width=1}
Cùng một phân tử với hai chương trình. Chương trình thứ nhất hỏi ở mỗi vạch, và vạch để rỗng là một câu hỏi uổng công. Chương trình thứ hai nhảy từ sự kiện này đến sự kiện khác. Cả hai dùng hạt giống 10, nhưng dùng các số của nó theo hai cách khác nhau, nên kể hai câu chuyện khác nhau.
:::

Cả hai chương trình đều đúng. Chương trình thứ nhất dễ sửa đổi hơn: bạn có thể để tế bào viết thêm mẩu tin mới trong khi các mẩu cũ rã ra. Chương trình thứ hai thì chính xác và không phí gì. Khi có nhiều phản ứng, cách thứ hai cần thêm một lần gieo nữa, cho câu hỏi tiếp theo là phản ứng *nào*. Tập P17 bắt đầu từ đó.

## Khi nào bản cuối cùng mất đi? {#sec:rnd-last}

Đường cong trơn không bao giờ xuống đến 0. Nhưng một tế bào thì có, và hỏi khi nào thì thật dễ.

Một câu trả lời nhanh sẽ là: khi đường cong xuống dưới một bản. Với 30 bản, điều đó đến sau $\log_2 30 = 4{,}91$ chu kì bán huỷ, tức là 49 phút. Chương trình nói 57. Bên nào đúng?

::: example ex:rnd-last-one (Bản cuối cùng)
Thời điểm của bản cuối cùng là tổng của mọi khoảng đợi. Trung bình của chúng là $1/(30k)$, $1/(29k)$ và cứ thế đến $1/(1k)$. Vậy

$$ \text{thời điểm trung bình của bản cuối} = \frac1k\left(1 + \frac12 + \frac13 + \dots + \frac1{30}\right) = \frac{\qty{3.995}{}}{k}. $$

Tính theo chu kì bán huỷ, đó là $3{,}995/\ln 2 = 5{,}76$, và trong tế bào của ta là 57,6 phút. Một nghìn tế bào cho 57,1, với độ phân tán 18,6. Trung bình của một nghìn số như thế xê dịch chừng $18{,}6/\sqrt{1000} = 0{,}6$, vậy 57,1 khớp tốt.

Cũng tổng ấy, dừng lại sau 15 khoảng đợi, cho biết khi nào một nửa số bản đã mất: sau $0{,}677/k$, với độ phân tán $0{,}178/k$. Định luật trơn tru nói $\ln 2/k = 0{,}693/k$. Với 30 bản, đó là 9,8 phút thay cho 10,0.
:::

Đường cong xuống dưới một sau 49 phút, và bản cuối cùng mất đi sau 58 phút. Đây không phải là cùng một câu hỏi. Vào lúc đường cong đứng ở số một, một tế bào *trung bình* có một bản. Có tế bào chẳng còn bản nào, và có tế bào còn ba.

::: figure fig:rnd-last {fig=f5-10-time-of-the-last width=1 interactive=time-of-the-last}
Thời điểm của bản cuối cùng trong một nghìn tế bào. Vạch đứng là trung bình, và mũi tên chỉ chỗ đường cong trơn xuống dưới một bản. Trên trang web, bạn chọn lúc đầu một tế bào có bao nhiêu bản.
:::

Hãy nhìn dáng của đám cột trong @fig:rnd-last. Nó lên nhanh và có một cái đuôi dài về bên phải. Tế bào mà bản cuối cùng sống được 90 phút thì hiếm, nhưng trong một nghìn tế bào cũng có 55 tế bào như thế. Tế bào đầu tiên của ta, với 93 phút, thuộc loại này.

## Nó đã đợi lâu thế rồi {#sec:rnd-no-memory}

Từ phút 34 trở đi, tế bào của ta chỉ còn một bản. Đến phút 80, có người có thể nói: bản này giờ đã già hơn mọi bản khác đến ba phần tư giờ. Nó phải mất đi đến nơi rồi.

Có đúng là phải không? Hãy nhìn quy tắc. Xác suất mất đi trong phút tới là 6,7 phần trăm, cho một bản mới và cho một bản cũ. Trong bản ấy chẳng có gì đếm các phút (@sec:dec-no-age). Ở phút 80, khoảng đợi trung bình của nó là 14,4 phút, đúng như ở phút 34 và đúng như lúc ban đầu.

::: misconception mis:rnd-due (Nó đã đợi lâu, nên sắp phải mất đi)
*Ý nghĩ:* chu kì bán huỷ là mười phút, mà bản này đã ở đây một giờ. Nó quá hạn rồi.

*Điều đúng:* một bản không có trí nhớ và không có kế hoạch (@sec:rnd-no-memory). Ở đây rất dễ trượt, vì những thứ ta quen nhất đều có tuổi: bánh mì, giày dép, con người. Chúng tôi chưa đọc nghiên cứu nào cho biết bao nhiêu người học nghĩ như thế. @fig:rnd-error-due đặt hai hình cạnh nhau. Chúng tôi cho chương trình gom 459 bản, trong một nghìn tế bào, vẫn còn đó sau một giờ. Tính từ lúc ấy, chúng sống thêm trung bình 14,3 phút. Một bản mới sống được 14,4.
:::

::: figure fig:rnd-error-due {fig=f5-10-error-due width=1}
Bên trái là ý nghĩ sai: trong phân tử có một cái đồng hồ chạy lùi, và kim đã gần đến cuối. Bên phải là điều quy tắc nói: lúc nào cũng cùng một bộ xúc xắc.
:::

Vì thế cũng không ai nói được bản *nào* sẽ mất đi tiếp theo. Tất cả những gì ta đưa ra được là xác suất. Với các phân tử, ngoài điều đó ra không còn gì để biết.

::: check chk:the-next-one-goes
1. Đường cong trong @fig:rnd-check-wait cho khoảng đợi trung bình theo số bản còn lại. Ở số nào thì khoảng đợi trung bình là 2,9 phút?
2. Bạn có hai tế bào, mỗi tế bào 30 bản, và bạn đợi sự kiện đầu tiên ở bất kì tế bào nào trong hai. Trung bình bạn đợi bao lâu?
3. Trong một tế bào, bản đầu tiên mất đi sau 3 phút. Chuyện đó có lạ không?
4. Vì sao thời điểm của bản cuối cùng có thể muộn hơn thời điểm đường cong xuống dưới một?
:::

::: figure fig:rnd-check-wait {fig=f5-10-check-wait width=0.9}
Dùng cho câu 1 của phần tự kiểm tra ở trên. Chu kì bán huỷ của một bản là 10 phút.
:::

Ta đã dùng một nghìn tế bào vì một nghìn là một số tròn. Thế đã đủ chưa?
