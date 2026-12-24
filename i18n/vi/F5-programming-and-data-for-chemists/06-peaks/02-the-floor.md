---
title: Cái nền
source: content/F5-programming-and-data-for-chemists/06-peaks/02-the-floor.md
source_hash: cca44ca7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt một tấm kính lên một ngọn đồi rồi hỏi nó dày bao nhiêu. Bạn phải biết mặt đất dưới tấm kính ở đâu, mà tấm kính lại che mất. Pic cũng gặp đúng chuyện ấy. Bạn muốn biết độ cao mà chất cần đo gây ra. Cái bạn có là độ cao ấy *cộng với* mọi thứ khác cũng cho tín hiệu vào lúc đó.

::: definition def:pks-baseline (Đường nền) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Đường nền** là tín hiệu mà thiết bị sẽ cho ra ở mỗi thời điểm nếu không có chất của pic. Trong chương này ta gọi tắt nó là *nền*.
:::

Dưới một pic thì không ai nhìn thấy nền, vì chất đã ở đó. Vậy cái nền nào cũng là một lời đoán về một chuyện đã không xảy ra. Có lời đoán hay và có lời đoán dở.

::: figure fig:pks-kinds {fig=f5-06-kinds-of-floor width=1}
Bốn loại nền hay gặp: nền bằng, nền dốc, nền cong, và đuôi của một pic lớn bên cạnh. Vạch đứt là nền thật. Ở đây ta biết nó, vì các bản ghi do máy tính tính ra.
:::

## Một con dốc {#sec:pks-slope}

Hãy bắt đầu với trường hợp đơn giản nhất. Ngọn đèn của máy dò nóng dần lên, và khi chưa có chất nào, tín hiệu cứ leo lên chậm và đều. Trong @fig:pks-drag nó đi từ 4 mV đến 10 mV trong 30 s. Trên đó đứng một cái chuông cao 40 mV với $\sigma$ = 3 s, nên diện tích thật của nó là 300,8 mV s.

::: figure fig:pks-drag {fig=f5-06-drag-the-floor width=1 interactive=drag-the-floor}
Một pic đứng trên cái nền leo dốc. Nền vẽ trong hình thì nằm ngang ở 4 mV, và diện tích ra 390,8 mV s. Trên trang web, bạn dời hai đầu của nền.
:::

Nền bằng ở 4 mV bỏ sót một hình tam giác bên dưới pic: rộng 30 s, cao 6 mV ở đầu bên phải. Vậy là thừa $\tfrac12 \times 30 \times 6 = \qty{90}{mV.s}$, tức 30 phần trăm. Nền bằng ở 10 mV lấy mất một hình tam giác y như thế ở phía trên, và cho 210,8. Vạch thẳng đi từ 4 đến 10 mV cho 300,8. Ở đây nền thẳng là đúng, vì nền thật cũng thẳng.

Sai số của một cái nền sai tự nó là một diện tích. Nó tuỳ vào nền và vào hai giới hạn, chứ không tuỳ vào pic. Nó là 90 mV s cho một pic 300, và cũng là 90 cho một pic 30.

## Từ chân này sang chân kia {#sec:pks-foot}

Trong phần lớn các chương trình, con chuột kẻ một vạch thẳng giữa hai điểm *nằm trên tín hiệu*. Bạn bấm vào chỗ pic bắt đầu và chỗ pic kết thúc. Trông rất tự nhiên. Nhưng cú bấm đầu tiên đã nằm trên pic rồi.

::: law law:pks-floor-foot-to-foot (Nền nối hai chân lấy đi bao nhiêu) {lean="none: phần nằm trong hai giới hạn là một giá trị của hàm sai số, còn lại là một hình chữ nhật"}
Trên mặt đất bằng, một nền thẳng đi qua hai điểm của một cái chuông, ở $-a\sigma$ và $+a\sigma$ tính từ đỉnh, để lại phần
$$ \operatorname{erf}\!\left(\frac{a}{\sqrt2}\right) - \frac{2a}{\sqrt{2\pi}}\,\mathrm{e}^{-a^2/2} $$
của diện tích cái chuông.
:::

Số hạng thứ nhất là phần nằm trong hai giới hạn, 95,4 phần trăm khi $a = 2$. Số hạng thứ hai là một hình chữ nhật nằm dưới vạch thẳng. Hãy tính bằng tay với $a = 2$. Hai chân cao bằng $\mathrm{e}^{-2}$ = 0,135 của độ cao. Hình chữ nhật rộng $4\sigma$, nên có diện tích $0{,}541\,h\sigma$. Cả cái chuông có $2{,}507\,h\sigma$. Hình chữ nhật bằng 21,6 phần trăm của nó, và còn lại $95{,}4 - 21{,}6 = 73{,}9$ phần trăm, nếu kể cả những chữ số ta đã bỏ đi.

| Hai chân ở | hai giới hạn giữ | với nền nối hai chân |
| ---- | ---- | ------ |
| ±1,5 $\sigma$ | 86,6 % | 47,8 % |
| ±2 $\sigma$ | 95,4 % | 73,9 % |
| ±2,5 $\sigma$ | 98,8 % | 90,0 % |
| ±3 $\sigma$ | 99,7 % | 97,1 % |
| ±4 $\sigma$ | 100,0 % | 99,9 % |

::: figure fig:pks-foot-to-foot {fig=f5-06-foot-to-foot width=1}
Một cái chuông có hai chân ở ±2 $\sigma$. Nền thẳng lấy mất hình chữ nhật màu xanh, còn hai giới hạn cắt mất hai góc nhỏ.
:::

Vậy nền thẳng ăn nhiều hơn cả hai giới hạn. Muốn nó lấy ít hơn 1 phần trăm, hai chân phải cách đỉnh 3,4 $\sigma$. Hãy đi ra cho đến khi tín hiệu nằm phẳng, rồi đi thêm một chút nữa.

## Trên đuôi của một pic lớn {#sec:pks-on-a-tail}

Hãy trở lại với hai người ở đầu chương. Bây giờ ta nói được họ đã làm gì.

::: example ex:pks-floor-on-a-tail (0,41 hay 1,0)
Một pic nhỏ có đỉnh ở 10,0 min. Nó cao 2,0 mV, với $\sigma$ = 0,20 min, nên diện tích thật là $2{,}5066 \times 2{,}0 \times 0{,}20 = \qty{1.00}{mV.min}$. Nó đứng trên đuôi của một pic lớn. Cái đuôi cao 2,0 mV ở 9,2 min, và cứ sau 0,60 min thì còn lại $1/\mathrm{e}$, hơn một phần ba một chút. Cả hai người đều chọn giới hạn 9,2 và 10,8 min, tức ±4 $\sigma$. Hai giới hạn ấy rất tốt.

*Người thứ nhất* kẻ một vạch thẳng nối hai chân. Hai chân cao 2,00 mV và 0,14 mV. Dưới vạch có $1{,}6 \times (2{,}00 + 0{,}14)/2 = \qty{1.71}{mV.min}$.

*Cái đuôi* thì chứa ít hơn, vì nó võng xuống dưới vạch thẳng như một sợi dây thả chùng. Diện tích của nó là $0{,}60 \times (2{,}00 - 0{,}14) = \qty{1.12}{mV.min}$ (@sec:are-end-moves).

Vạch thẳng lấy thừa 0,59 mV min. Còn lại $1{,}00 - 0{,}59 = 0{,}41$. Đó là 41 phần trăm của pic. *Người thứ hai* cho chương trình kéo dài cái đuôi, và được 1,0.
:::

::: figure fig:pks-floor-on-tail {fig=f5-06-floor-on-a-tail width=1}
Pic nhỏ trên cái đuôi, phóng to. Nền thẳng cắt ngang qua pic. Mảnh nằm giữa hai cái nền lớn hơn cả phần mà nền thẳng chừa lại.
:::

Chương trình làm đúng việc ấy với ba cái nền. Nền là một hàm, nên một cái đuôi cũng làm nền được như một vạch thẳng.

```go file=examples/F5/cmd/06-floors/main.go region=floors
straight := peaks.Line(9.2, left, 10.8, right)
level := peaks.Level(right)
tail := func(x float64) float64 { return left * math.Exp(-(x-9.2)/0.6) }
for _, floor := range []peaks.Floor{straight, level, tail} {
    area, err := peaks.Area(x, y, 9.2, 10.8, floor)
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Printf("%7.2f", area)
}
```

```text
$ go run ./F5/cmd/06-floors
   0.41   1.90   1.00   height 2, feet 2.001 and 0.140, times 9.20 and 10.80
  -0.49   0.99   0.10   height 0.2, feet 2.000 and 0.139, times 9.20 and 10.80
```

Ba cái nền, ba diện tích: 0,41; 1,90 và 1,00. Nền bằng ở chân bên phải tính gần hết cái đuôi như thể nó là pic.

Bây giờ hãy nhìn dòng thứ hai. Ta làm cho pic nhỏ thấp đi mười lần và không đổi gì khác. Nền thẳng vẫn lấy đi 0,59, mà lần này chỉ có 0,10 để lấy. "Diện tích" thành −0,49. Không có lượng chất nào âm cả, nên ở đây bạn thấy ngay là có gì đó sai. Với pic cao hơn thì không có gì báo cho bạn.

::: figure fig:pks-negative {fig=f5-06-negative-area width=1}
Pic chỉ cao bằng một phần mười. Trên phần lớn quãng này, nền thẳng nằm cao hơn tín hiệu, và tổng nhỏ hơn 0.
:::

::: pitfall pit:pks-looks-right (Trông có vẻ đúng)
Vạch thẳng nối hai chân chạm vào đường tín hiệu ở cả hai đầu và trông gọn gàng. Một cái nền cong thì trông như có người bịa ra. Mắt thích vạch thẳng, nhưng mắt không hề biết pic lớn làm gì ở bên dưới pic nhỏ. Hãy hỏi tín hiệu sẽ đi thế nào nếu không có chất, đừng hỏi vạch nào trông gọn.
:::

## Hỏi thiết bị {#sec:pks-ask}

Cái nền tốt nhất không phải do vẽ mà có. Nó được đo. Hãy cho chính dung môi ấy chạy qua chính cái cột ấy, với mọi thứ trong đó, chỉ trừ chất cần đo. Đó là một mẫu trắng, như trong @def:tru-blank, có điều bây giờ nó là cả một bản ghi. Rồi trừ nó đi, từng số đo một.

::: figure fig:pks-without-sample {fig=f5-06-run-without-sample width=1}
Hai bản ghi của cùng một phòng thí nghiệm, từ 3 đến 7 min. Bản ghi trên có 0,1 mg/mL một chất furan. Bản ghi dưới là mẫu trắng: 1 mg/mL loại đường dùng để làm ra furan ấy, trong cùng dung môi, và không có furan. Cả hai đứng trên cái đuôi dài gần như nhau của dung môi. Số liệu: Fischer và các cộng sự, 2023 [@fischer2023].
:::

Trong @fig:pks-without-sample, đuôi của dung môi ở hai lần chạy gần như nhau, còn pic ở 4,9 min thì chỉ một lần có. Vậy mẫu trắng cho ta biết dưới pic có gì. Các pic trước 4 min thì ta không bận tâm. Chúng đến từ những thứ khác trong hai dung dịch, và đã hết khi furan đến. Mẫu trắng tốn thời gian, và nó không biết hết mọi chuyện: từ lúc đó đến giờ cái cột có thể đã thay đổi, và một mẫu nước sông chứa nhiều thứ hơn mẫu trắng. Nhưng đó là cái nền mà bạn nêu được lí do.

Nếu không có mẫu trắng, hãy tìm những chỗ yên. Trước và sau các pic có những đoạn của bản ghi mà không có gì đi ra. Ở mỗi đoạn hãy lấy trung bình của mười số đo trở lên, rồi kẻ nền qua các trung bình ấy. Với hai chỗ yên, nền là một vạch thẳng. Với nhiều chỗ hơn, nó là một chuỗi đoạn thẳng, hoặc một đường cong khớp như ở Chương 5.

::: figure fig:pks-quiet {fig=f5-06-floor-from-quiet-places width=1}
Một cái nền trôi dần, tìm được từ bốn chỗ yên. Các pic được để ra ngoài phép khớp. Bản ghi này do máy tính tính ra.
:::

Đây là một thứ tự dùng được.

1. Một mẫu trắng, chạy trong cùng ngày.
2. Một đường cong đi qua các chỗ yên ở cả hai bên, nếu mặt đất trơn.
3. Cái đuôi của pic bên cạnh, kéo dài xuống dưới pic nhỏ.
4. Một vạch thẳng, nhưng chỉ giữa hai chỗ mà tín hiệu đã nằm yên.

Còn nếu hai cái nền đều hợp lí mà cho hai diện tích khác nhau, thì chỗ chênh ấy là một phần của kết quả. Hãy viết nó bên cạnh diện tích. Một diện tích 1,00, mà một cái nền hợp lí khác cho 0,93, thì ta chỉ biết đến khoảng 7 phần trăm, dù chương trình có in ra sáu chữ số.

::: misconception mis:pks-i-see-the-floor (Tôi nhìn là thấy nền ở đâu)
*Ý nghĩ:* chỉ cần nhìn kĩ là rõ pic bắt đầu từ đâu.

*Sự thật:* bạn thấy gì là tuỳ tỉ lệ của hình. Hãy vẽ hình cao lên mười lần, và pic bắt đầu sớm hơn, kết thúc muộn hơn (@fig:pks-draw-by-hand). Ai đã biết kết quả mình muốn thì sẽ thấy nền nằm ở chỗ có lợi. Hãy viết ra quy tắc chọn nền trước khi nhìn diện tích, và dùng cùng một quy tắc cho mẫu lẫn cho các dung dịch chuẩn (@sec:pks-ask).
:::

::: figure fig:pks-draw-by-hand {fig=f5-06-error-draw-by-hand width=1}
Một pic vẽ theo hai tỉ lệ. Ở bên trái, nó có vẻ bắt đầu lúc 8 s. Ở bên phải, khi độ cao phóng lên mười lần, nó bắt đầu lúc 4 s.
:::

::: figure fig:pks-check-floor {fig=f5-06-check-floor width=1}
Dùng cho phần tự kiểm tra: một bản ghi và ba cái nền.
:::

::: check chk:the-floor
1. Bạn sẽ bênh vực cái nền nào trong @fig:pks-check-floor, và bằng câu nào?
2. Một cái nền thấp hơn 0,5 mV so với nền thật, dưới một pic rộng 40 s giữa hai giới hạn. Diện tích thừa ra bao nhiêu? Đó là bao nhiêu phần trăm của một pic 2000 mV s, và của một pic 50 mV s?
3. Bạn đặt hai chân của nền thẳng ở ±2 $\sigma$, cho cả mẫu lẫn dung dịch chuẩn. Cả hai đều là chuông có cùng độ rộng. Tỉ số của hai diện tích có sai không?
4. Vì sao một diện tích có thể âm, và nó cho bạn biết điều gì?
:::
