---
title: Một kết thúc êm
source: content/F5-programming-and-data-for-chemists/07-spectra/04-a-soft-end.md
source_hash: 00cea783
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn chân của một vạch trong phổ do máy tính tính ra. Ở hai bên, đường cong thụt xuống dưới 0, lên lại, rồi lại thụt xuống. Ánh sáng không thể ít hơn không có gì. Vậy những cái chân ấy không phải là màu nào cả, và không phân tử nào làm ra chúng. Chính ta đã làm ra chúng, lúc ta dừng gương lại.

## Chân ở đâu ra {#sec:fou-feet}

Một sóng đi mãi không dừng có một tần số, ngoài ra không có gì khác. Bản ghi của ta là một sóng đi đến $L$ rồi đứt. Chỗ đứt ấy là một cái góc nhọn, mà một cái góc nhọn thì cần nhiều sóng (@sec:wav-corner). Phép biến đổi tìm ra chúng, vì chúng có trong bản ghi.

::: figure fig:fou-hard-end {fig=f5-07-hard-end width=1}
Trái: một màu, ghi đến $L$ rồi cắt. Phải: vạch của nó. Cái chân đầu tiên thụt xuống đến −21,7 phần trăm của độ cao, và những cái sau lên lên xuống xuống, nhỏ dần một cách chậm chạp.
:::

@eq:fou-line-shape cũng cho ra những cái chân ấy. Đường cong $\sin u/u$ có giá trị thấp nhất ở gần $u = 4{,}49$, và ở đó nó bằng $-0{,}217$. Con số này không nhỏ đi khi bản ghi dài hơn. Các chân chỉ xích lại gần vạch.

Một cái chân 22 phần trăm thật phiền. Bên cạnh một vạch mạnh, nó có thể trông như một vạch yếu, và nó có thể che mất một vạch yếu có thật. Ta làm được gì? Rắc rối nằm ở chỗ đứt cuối bản ghi. Vậy hãy cho bản ghi nhỏ dần đi trước khi nó dừng.

## Ba cách dừng {#sec:fou-three-windows}

Hãy nhân mỗi số đo với một trọng số. Ở giữa, trọng số là 1, và về hai đầu thì nhỏ dần. Danh sách các trọng số gọi là một **hàm cửa sổ**, vì bạn nhìn bản ghi qua nó, và cái khung quyết định bạn thấy gì ở hai mép. Người làm phổ hồng ngoại gọi việc này là *apodization*, từ một chữ Hi Lạp có nghĩa là "không có chân" [@herres1984].

Nếu bạn để nguyên mọi số đo, trọng số ở đâu cũng là 1, rồi ở cuối rơi xuống 0 trong một bước. Cửa sổ này gọi là *hộp*. Cửa sổ *tam giác* đi xuống theo một đường thẳng. *Cửa sổ Hann* đi xuống theo một sóng, êm lúc bắt đầu và êm lúc kết thúc:

$$ w(x) = \tfrac12 + \tfrac12\cos\frac{\pi x}{L}. $$ {#eq:fou-hann}

Nó mang tên Julius von Hann, một người nghiên cứu thời tiết và đã làm trơn các bảng số của mình theo cách gần giống thế [@wikipediahann2026].

::: example ex:fou-windows (Mỗi cửa sổ giá bao nhiêu)
Cho một màu đi qua từng cửa sổ, rồi đo vạch của nó.

| Cửa sổ | Độ rộng ở nửa độ cao | Chân thấp nhất hoặc cao nhất |
| --- | --- | --- |
| hộp | 0,603/$L$ | 21,7 % |
| tam giác | 0,886/$L$ | 4,7 % |
| Hann | 1,000/$L$ | 2,7 % |

Cửa sổ Hann làm cái chân đầu tiên nhỏ đi tám lần, và ở xa hơn thì chênh lệch còn lớn hơn nhiều. Cách vạch bốn đến năm độ rộng, hộp vẫn để lại những cái chân 3 đến 4 phần trăm, còn Hann để lại 0,05. Cái giá là một vạch rộng gấp $1{,}000/0{,}603 = 1{,}66$ lần.

Nếu bạn muốn cả hai, chân nhỏ và độ rộng như cũ, hãy cho gương đi xa gấp 1,66 lần.
:::

::: figure fig:fou-three-windows {fig=f5-07-three-windows width=1}
Trên: trọng số của hộp, của tam giác và của Hann. Dưới: mỗi cửa sổ biến một vạch sắc nét thành gì. Không cửa sổ nào vừa có vạch hẹp nhất vừa có chân nhỏ nhất.
:::

Giờ bạn hiểu vì sao không ai nêu tên được cửa sổ tốt nhất. Còn tuỳ câu hỏi.

::: figure fig:fou-small-beside-large {fig=f5-07-small-beside-large width=1}
Một vạch yếu, cao 2 phần trăm, đứng cạnh một vạch mạnh. Với kết thúc gắt, nó là một cái chân lẫn giữa những cái chân khác. Với cửa sổ Hann, nó đứng trên đất bằng.
:::

Bạn tìm một vạch yếu ở cách một vạch mạnh một quãng? Hãy lấy một cửa sổ êm. Bạn muốn tách hai vạch cao bằng nhau và đứng sát nhau? Hãy lấy hộp, hoặc một bản ghi dài hơn. Trong cả hai trường hợp, hãy ghi lại bạn đã dùng cửa sổ nào.

## Tám trọng số bằng Go {#sec:fou-hann}

Lại làm bằng tay một lần. Tám số đo đều bằng 1 nhận các trọng số 0; 0,146; 0,5; 0,854; 1; 0,854; 0,5; 0,146.

::: algorithm alg:fou-soften (Làm êm hai đầu của một bản ghi)
1. Nói số đo ở cách chính giữa bao xa, tính bằng phần của nửa bản ghi: từ −1 đến 1.
2. Lấy cosin của $\pi$ nhân với con số ấy.
3. Lấy một nửa của nó rồi cộng thêm một nửa. Đó là trọng số.
4. Nhân số đo với trọng số của nó.
:::

```go file=examples/F5/transform/window.go region=hann
// Hann makes both ends of a record soft. The weight is 1 in the middle
// and falls to 0 at the ends.
func Hann(readings []float64) []float64 {
    soft := []float64{}
    middle := float64(len(readings)) / 2
    for n, reading := range readings {
        away := (float64(n) - middle) / middle // from -1 to 1
        weight := 0.5 + 0.5*math.Cos(math.Pi*away)
        soft = append(soft, weight*reading)
    }
    return soft
}
```

Với số đo đầu tiên trong tám số, `away` là $-1$, cosin là $-1$, và trọng số là 0. Với số đo thứ ba, nó là $-0{,}5$, cosin là 0, và trọng số là một nửa, như trong danh sách của ta. Hàm này làm ra một danh sách mới và để nguyên danh sách cũ. Nhờ vậy bạn vẫn làm được cả phổ kia để so.

Nó hỏng ở đâu? Hãy đưa cho nó một bản ghi có cú vọt không nằm ở giữa. Khi ấy các trọng số ép cú vọt xuống và để một trong hai đầu lọt qua. Trong thiết bị thật, chương trình phải tìm ra cú vọt trước đã.

## Thêm số 0 ở cuối {#sec:fou-zeros}

Chương trình đo phổ nào cũng có thêm một mẹo nữa. Sau số đo cuối cùng, nó viết một dãy số 0, nhiều bằng các số đo hoặc nhiều hơn. Rồi nó biến đổi cái danh sách đã dài ra. Phổ mới có số điểm gấp đôi, và trông đẹp hơn hẳn.

::: figure fig:fou-zeros {fig=f5-07-zeros-at-the-end width=1}
Hai vạch đứng quá sát nhau so với bản ghi này. Trái: phổ có ít điểm. Phải: cũng bản ghi ấy, thêm số 0 ở phía sau cho dài gấp tám. Trên đường cong có nhiều điểm hơn, mà ngọn đồi thì vẫn là một.
:::

Các số 0 đem lại điều gì? Không thêm ánh sáng, không thêm số đo, không thêm hiệu đường đi. Phép biến đổi bây giờ đặt câu hỏi của nó cho nhiều tần số hơn, và các câu trả lời nằm trên đúng đường cong mà bản ghi cho phép. Việc ấy có ích. Một vạch nằm giữa hai câu hỏi không còn bị mất đỉnh nữa [@herres1984]. Nhưng độ rộng của vạch là do $L$, mà $L$ thì không đổi.

::: misconception mis:fou-zeros-sharpen (Thêm số 0 ở cuối làm vạch sắc nét hơn)
*Ý nghĩ:* thêm số 0 thì bản ghi dài hơn, bản ghi dài hơn cho vạch hẹp hơn, vậy các số 0 làm tăng độ phân giải. Và bức hình dường như cũng nói thế.

*Sự thật:* các vạch được vẽ bằng nhiều điểm hơn và vẫn rộng như cũ (@sec:fou-zeros). Hai màu mà đến số đo cuối cùng vẫn chưa lệch nhịp thì số 0 không tách ra được. Muốn tách chúng, gương phải đi tiếp. Chúng tôi không biết nghiên cứu nào đã hỏi người học về ý nghĩ này.
:::

::: figure fig:fou-check-window {fig=f5-07-check-window width=1}
Dùng cho phần tự kiểm tra: cùng một ánh sáng trong ba phổ, A, B và C. Một phổ làm với hộp, một phổ với cửa sổ Hann, và một phổ với cửa sổ Hann trên một nửa bản ghi.
:::

::: check chk:a-soft-end
1. Mỗi phổ trong @fig:fou-check-window được làm theo cách nào? Bạn nhìn vào đâu trước tiên?
2. Với hộp, một vạch rộng 0,5 cm⁻¹. Với cửa sổ Hann, nó rộng bao nhiêu?
3. Trong một phổ, cạnh mỗi vạch mạnh có một chỗ thụt xuống dưới 0. Hãy nêu lí do, và nêu một cách chữa.
4. Một chương trình mời bạn "thêm số 0 gấp bốn" và gọi đó là "độ phân giải gấp bốn". Bạn trả lời sao?
:::

Đến đây, đèn vẫn sáng đều và đầu dò vẫn im lặng. Đầu dò thật thì xì xào.
