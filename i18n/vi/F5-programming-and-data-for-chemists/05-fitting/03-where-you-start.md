---
title: Bạn bắt đầu ở đâu
source: content/F5-programming-and-data-for-chemists/05-fitting/03-where-you-start.md
source_hash: 5134af75
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương trình xin bạn một giá trị đầu, và phần lớn mọi người gõ 1 cho mọi thứ. Lịch sự, ngắn gọn, và chạy tốt nhiều lần đến mức đáng ngạc nhiên. Rồi có một ngày nó không chạy nữa. Một giá trị đầu tốt hơn chỉ tốn nửa phút và một cái thước.

## Đọc nó từ đồ thị {#sec:cur-read-from-the-plot}

Nhìn một đường cong đi xuống, không tính toán gì, bạn thấy những gì? Ba điều. Nó bắt đầu cao bao nhiêu. Nó kết thúc ở đâu. Và nó mất bao lâu để đi được nửa quãng giữa hai chỗ ấy.

::: figure fig:cur-read-the-start {fig=f5-05-read-the-start width=1}
Ba giá trị đầu, đọc bằng một cái thước. Các điểm được bịa ra.
:::

::: definition def:cur-starting-value (Giá trị đầu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giá trị đầu** là số đoán trước cho một số của mô hình, và phép khớp bắt đầu đi từ đó. Một giá trị đầu tốt cho đường cong trông đã giống các điểm.
:::

Trong @fig:cur-read-the-start, các điểm bắt đầu gần 0,82 và kết thúc gần 0,10. Vậy độ cao của đoạn đi xuống là 0,72. Nửa quãng nằm ở $0{,}10 + 0{,}36 = 0{,}46$, và các điểm đi qua độ cao này sau khoảng 3,0 phút. Phân rã bậc một có $k = \ln 2/t_{1/2}$, nên giá trị đầu là $0{,}693/3{,}0 = 0{,}23$ mỗi phút. Ba con số, đọc bằng mắt, và không số nào cần phải thật đúng.

Lỗi đắt giá nhất ở đây là lấy nửa độ cao tính từ số không. Các điểm đi qua 0,41 sau 3,7 phút chứ không phải sau 3,0. Khi đường cong không kết thúc ở số không, bạn phải đo từ chỗ nó kết thúc.

Những hình dạng khác có những chỗ nắm khác. Đây là những hình bạn sẽ gặp nhiều nhất.

| Hình dạng | Bạn đọc gì | Giá trị đầu |
| ------------------ | -------------------------- | ------------------------------ |
| phân rã đến một mức cuối | mức đầu, mức cuối, thời gian đi hết nửa quãng | độ cao = đầu − cuối, $k = 0{,}693/t_{1/2}$ |
| đỉnh | độ cao, vị trí, độ rộng ở nửa độ cao | lấy ngay ba số ấy (Chương 6) |
| định luật của enzyme | tốc độ khi lượng chất lớn, và lượng chất cho nửa tốc độ ấy | $V$ và $K_\mathrm{M}$ |
| sóng | nó lên xuống bao nhiêu lần, trong bao lâu | tần số = số vòng / thời gian |
| hai phân rã | một đường thẳng qua các logarit ở cuối, một đường ở đầu | $k$ chậm và $k$ nhanh |

Và còn một mẹo xưa nhất. Lấy logarit, kẻ đường thẳng, rồi dùng độ dốc của nó làm giá trị đầu. Đường thẳng qua các logarit có thể không công bằng với những điểm ở cuối, nhưng giá trị đầu đâu cần công bằng. Nó chỉ cần ở gần.

Sau đó là bước thử: *hãy vẽ đường cong với các giá trị đầu trước khi cho chương trình đi.* Nếu nó chạy gần theo các điểm thì đi thôi. Nếu nó nằm ở một nơi khác hẳn, chương trình sẽ không cứu được bạn.

## Cao nguyên {#sec:cur-high-plain}

Ở @sec:cur-careful, cuộc đi cẩn thận về đến nhà từ $k = 20$, nhưng từ 300 thì nó không hề nhúc nhích. Ở đó có gì khác?

Với $k = 20$, đường cong rơi xuống $\mathrm{e}^{-4} = 0{,}018$ ở số đo thứ hai, sau 0,2 phút. Số ấy nhỏ, nhưng chương trình còn cảm thấy. Với $k = 300$, nó là $\mathrm{e}^{-60}$, một số có 26 số không sau dấu phẩy. $k$ là 300 hay 301 thì cũng không tạo ra khác biệt nào mà một số có mười sáu chữ số giữ lại được. Mặt đất phẳng như mặt bàn. Nhìn về phía nào cũng cùng một độ cao, $S = 2{,}03$, đến tận chân trời.

::: figure fig:cur-flat {fig=f5-05-flat-far-away width=1}
Tổng bình phương của 21 điểm, ở rất xa thung lũng. Bên phải số 20 không còn độ dốc nào để đi theo. Trục của $k$ là trục logarit.
:::

Phân rã nào cũng có một cao nguyên như vậy ở phía các hằng số lớn. Một đường cong đã tắt trước số đo thứ hai trông y hệt một đường cong tắt sớm hơn nghìn lần. Vì vậy, với phân rã, giá trị đầu quá *nhỏ* tốt hơn nhiều so với quá lớn. Nhiều mô hình khác cũng có cao nguyên. Nếu bạn đặt một đỉnh vào chỗ không có đỉnh nào, nó không cảm thấy gì của đỉnh thật, dù bạn chờ bao lâu.

Làm sao bạn nhận ra? Chương trình có nói cho bạn, nếu bạn đọc hết những gì nó in ra. Nó không đi bước nào, hoặc chỉ một bước. Độ không đảm bảo lớn đến vô lí. Hoặc có một thông báo, như package của chúng ta đưa ra khi bắt đầu từ 5000. Có những chương trình chẳng in ra gì cả. Khi đó chỉ đồ thị giúp được bạn.

## Nhiều hơn một thung lũng {#sec:cur-more-than-one-valley}

Từ đầu đến giờ chỉ có một thung lũng. Với phân rã có một hằng số thì đúng như thế. Với sóng thì không, và kết quả in ra chẳng có gì báo trước cho bạn.

Hãy lấy một sóng cứ hai giây lên xuống một lần, vậy tần số là 0,5 mỗi giây. Chúng ta đọc nó bốn lần mỗi giây trong 20 giây, được 81 điểm không có chút sai số nào. Bạn sẽ gặp một tín hiệu như thế ở @sec:cur-where-waves, trong một thiết bị đáng giá hơn cả ngôi nhà. Mô hình có ba số: tần số và hai độ cao, một cho sin và một cho cosin. Hai độ cao gộp lại cho độ lớn của sóng và lúc sóng bắt đầu.

```go file=examples/F5/cmd/05-starts/main.go region=wave
// wave has two heights, p[0] and p[1], and the frequency p[2].
func wave(p []float64, t float64) float64 {
    turn := 2 * math.Pi * p[2] * t
    return p[0]*math.Sin(turn) + p[1]*math.Cos(turn)
}
```

Với mỗi tần số, chúng ta tính được hai độ cao tốt nhất và tổng bình phương còn lại. Từ đó có các ngọn đồi và thung lũng trong @fig:cur-many-valleys. Ở giữa là một thung lũng sâu và hẹp. Bên trái và bên phải là những thung lũng nhỏ, cái nọ sau cái kia, cái nào cũng có chỗ thấp nhất của riêng mình.

::: figure fig:cur-many-valleys {fig=f5-05-many-valleys width=1}
Tổng bình phương ứng với từng tần số. Tần số thật là 0,5 mỗi giây. Sáu vòng tròn đánh dấu những chỗ thấp nhất giả. Tính cho 81 điểm của một sóng không có sai số.
:::

::: definition def:cur-false-minimum (Cực tiểu giả) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cực tiểu giả** là chỗ mà tổng bình phương thấp hơn mọi chỗ ở gần, nhưng chưa thấp bằng một chỗ khác ở xa hơn. Một phép khớp đi xuống dốc có thể kết thúc ở đó, và cảm giác giống hệt như ở chỗ đúng.
:::

::: example ex:cur-false-valleys (Mười giá trị đầu cho một sóng)
Chúng ta cho phép khớp bắt đầu từ mười tần số, lần nào cũng với hai độ cao tốt nhất cho tần số ấy. Chương trình cho biết mỗi cuộc đi kết thúc ở đâu và ở đó $S$ lớn bao nhiêu.

```text
$ go run ./F5/cmd/05-starts
from 0.33  to 0.326  S 39.6
from 0.37  to 0.377  S 39.2
from 0.41  to 0.500  S 0.0
from 0.42  to 0.428  S 37.9
from 0.46  to 0.500  S 0.0
from 0.48  to 0.500  S 0.0
from 0.52  to 0.500  S 0.0
from 0.56  to 0.571  S 38.3
from 0.58  to 0.571  S 38.3
from 0.62  to 0.623  S 39.5
```

Bốn trong mười cuộc đi tìm thấy sóng. Các cuộc khác kết thúc trong năm thung lũng giả, và câu trả lời nào cũng có ba chữ số thập phân gọn gàng. Một đường nằm ngang không có sóng nào cho $S = 40$. Vậy một sóng lấy từ thung lũng giả chẳng hơn gì không có sóng, và cột $S$ cho thấy ngay điều đó.
:::

Hãy nhìn hai giá trị đầu 0,41 và 0,42. Chúng ở ngay cạnh nhau. Giá trị ở xa hơn tìm được thung lũng đúng, vì bước đầu tiên của nó dài và nhảy qua được sống núi. Giá trị ở gần hơn bước một bước nhỏ và rơi vào cái hố bên cạnh. Vậy không phải lúc nào bắt đầu gần hơn cũng tốt hơn. Khi có nhiều thung lũng, may rủi cũng tham gia.

::: figure fig:cur-ten-starts {fig=f5-05-ten-starts width=1}
Mười chỗ bắt đầu và mười chỗ kết thúc. Các cuộc đi màu xanh đến được 0,500. Những cuộc khác dừng lại trong một thung lũng giả. Kết quả in ra của chương trình `05-starts`.
:::

::: figure fig:cur-false-wave {fig=f5-05-false-wave width=1}
Câu trả lời 0,428 với hai độ cao tốt nhất, vẽ qua các điểm. Trong những giây đầu, sóng đi cùng các điểm, sau đó đi ngược lại, rồi đến cuối lại đi cùng.
:::

Những thung lũng nhỏ ấy từ đâu ra? Trong 20 giây, sóng thật quay 10 vòng. Một sóng có tần số 0,428 quay 8,6 vòng. Nó được lợi một ít vì đi cùng các điểm ở hai đầu, và trả giá ở giữa. Đi tiếp đến món hời kế bên thì mất thêm một vòng nữa, mà một vòng trong 20 giây là một bước $1/20 = 0{,}05$ của tần số. Đúng là các thung lũng nằm cách nhau 0,05. Lần đo dài hơn làm chúng hẹp lại và xếp nhiều thung lũng hơn cạnh nhau.

## Mười giá trị đầu, một thói quen {#sec:cur-ten-starts}

Cách chữa giản dị đến mức gần như không đáng in ra. Hãy bắt đầu từ mười chỗ. Đây là vòng lặp của chương trình. Trước mỗi cuộc đi, nó khớp hai độ cao ở một tần số cố định. Việc này bắt đầu từ đâu cũng được, vì mô hình tuyến tính theo hai độ cao.

```go file=examples/F5/cmd/05-starts/main.go region=ten
starts := []float64{0.33, 0.37, 0.41, 0.42, 0.46, 0.48, 0.52, 0.56, 0.58, 0.62}
for _, start := range starts {
    heights := func(p []float64, t float64) float64 {
        return wave([]float64{p[0], p[1], start}, t)
    }
    first, err := fit.Fit(heights, t, y, []float64{0, 0})
    if err != nil {
        fmt.Println(err)
        continue
    }
    best, err := fit.Fit(wave, t, y, []float64{first.P[0], first.P[1], start})
    if err != nil {
        fmt.Printf("from %.2f  %v\n", start, err)
        continue
    }
    fmt.Printf("from %.2f  to %.3f  S %.1f\n", start, best.P[2], best.Sum)
}
```

`heights` là một mô hình được tạo ra ngay trong vòng lặp. Nó nhớ tần số `start` của lượt này và chỉ để hai số tự do. Muốn giữ cố định một số thì làm như thế: viết một mô hình không có số ấy.

Sau đó hãy so sánh mười tổng. Tổng nhỏ nhất thắng. Nếu nhiều giá trị đầu cùng dẫn đến một chỗ thấp nhất, đó là dấu hiệu tốt. Nếu chỉ có một giá trị tìm ra nó, hãy thử thêm mười giá trị nữa.

Còn một câu hỏi nữa, và đó là câu hay hơn. $S$ nhỏ nhất đã đủ nhỏ chưa? Bạn biết đại khái các số đo của mình đúng đến đâu. Nếu một số đo sai khoảng 0,02, thì đường cong tốt để lại khoảng $0{,}02^2$ cho mỗi điểm. Với 81 điểm, đó là $S \approx 0{,}03$. Nếu lần tốt nhất trong mười lần của bạn có $S = 38$, thì cả mười đều đã lạc, và kẻ thắng cuộc chỉ là kẻ khá nhất trong những kẻ lạc đường.

## Nơi người ta khớp sóng {#sec:cur-where-waves}

Phần lớn các nhà hoá học chẳng bao giờ tự tay khớp một sóng, vậy mà tuần nào họ cũng dùng đến những phép khớp như thế. Tín hiệu của thiết bị NMR là tổng của nhiều sóng tắt dần. Chương 7 cho thấy một cách khác để tìm tần số của chúng, một cách nhìn tất cả các tần số cùng lúc và không cần giá trị đầu nào. Đó là một lí do khiến người ta yêu nó đến thế. Nó cho các giá trị đầu, rồi phép khớp lo phần việc tinh.

Điều này đáng nhớ như một kế hoạch chung. *Trước hết là một cách thô mà không thể lạc, sau đó là một cách tinh nhưng có thể lạc.* Một bảng $S$ ở một trăm chỗ, một đồ thị với cái thước, một đường thẳng qua các logarit: tất cả đều thô, và tất cả đều cho giá trị đầu tốt.

::: figure fig:cur-check-start {fig=f5-05-check-start width=1}
Dùng cho phần tự kiểm tra: một tín hiệu tăng đến một mức cuối. Các điểm được bịa ra.
:::

::: check chk:where-you-start
1. Tín hiệu trong @fig:cur-check-start theo $E(1 - \mathrm{e}^{-kt})$. Hãy đọc giá trị đầu cho $E$ và $k$.
2. Với cùng các điểm ấy, giá trị đầu nào nguy hiểm hơn: $k$ nhỏ hơn mười lần, hay lớn hơn mười lần?
3. Một sóng được đo trong 50 giây. Bạn đoán các thung lũng giả nằm cách nhau bao xa?
4. Mười giá trị đầu cho mười câu trả lời khác nhau, và cả mười tổng $S$ đều gần bằng nhau và đều lớn. Bạn kết luận gì?
:::

Một giá trị đầu tốt đưa bạn đến chỗ thấp nhất của mô hình *bạn chọn*. Nó không nói rằng mô hình ấy là đúng.
