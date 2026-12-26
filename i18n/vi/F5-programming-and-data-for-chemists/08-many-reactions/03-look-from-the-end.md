---
title: Nhìn từ điểm cuối
source: content/F5-programming-and-data-for-chemists/08-many-reactions/03-look-from-the-end.md
source_hash: afdb57de
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bước Euler hỏi độ dốc đúng một lần, ở đầu bước, rồi cứ thế chạy. Khi bước dài, nó chạy quá chỗ mà độ dốc đã đổi, và chẳng ai gọi nó lại. Một bước có thể hỏi ở *điểm cuối* được không?

## Độ dốc ở chỗ bạn đáp xuống {#sec:mny-from-the-end}

::: figure fig:mny-slope-end {fig=f5-08-slope-at-the-end width=1}
Một sự phân huỷ, một độ dài của bước, và hai cách chọn độ dốc. Đoạn tô đậm cho thấy độ dốc được lấy ở đâu.
:::

Trong @fig:mny-slope-end, cả hai bước đều bắt đầu ở 1. Bước bên trái lấy độ dốc lớn ở lúc đầu, và đáp xuống −0,5. Bước bên phải lấy độ dốc mà đường cong sẽ có ở *chỗ nó đáp xuống*. Chỗ ấy thấp hơn, nên đường cong thoải hơn. Nó đáp xuống 0,4.

Đó là bước Euler lùi (@sec:num-backward-step). **Phương pháp ẩn** là phương pháp trong đó điểm cuối của bước đứng ở cả hai vế của phương trình. Bạn không thể cứ thế tính từ trái sang phải. Bạn phải giải phương trình để tìm nó.

::: derivation der:mny-implicit (Một bước nhìn từ điểm cuối, cho một sự phân huỷ) {lean="none: hai dòng đại số"}
Một sự phân huỷ có độ dốc $-ky$. Ta muốn điểm cuối $y_{n+1}$ bằng điểm đầu cộng $h$ lần độ dốc *ở đó*:
$$ y_{n+1} = y_n - kh\,y_{n+1}. $$
Ẩn số đứng ở hai chỗ. Hãy chuyển cả hai về một vế, $(1 + kh)\,y_{n+1} = y_n$, rồi chia:
$$ y_{n+1} = \frac{y_n}{1 + kh}. $$ {#eq:mny-implicit}
Dưới dấu gạch là một số lớn hơn 1, với mọi $h$. Vì vậy sau mỗi bước lượng chất ít đi, và không bao giờ xuống dưới 0.
:::

::: figure fig:mny-never-negative {fig=f5-08-never-negative width=1}
Từ 1, sau một bước còn lại bao nhiêu. Cho đến khoảng 0,2, ba đường trùng nhau. Sau đó là ba câu chuyện khác hẳn.
:::

@fig:mny-never-negative đặt hai loại bước cạnh đáp án đúng. Với một bước ngắn, chọn loại nào cũng được. Với một bước dài, đường màu đỏ rời khỏi vùng của những lượng có thể có ở $kh = 1$, và ở $kh = 2$ thì cơn bão bắt đầu. Đường cong màu xanh lục đi xuống từ từ và mãi mãi ở trên 0. Tuy vậy nó cao quá. Ở $kh = 3$ nó để lại 0,25, còn giá trị đúng là 0,05.

::: figure fig:mny-two-methods {fig=f5-08-two-methods width=1}
Mười bước trên cùng một sự phân huỷ, với $kh = 2{,}2$.
:::

## Mỗi bước một phương trình {#sec:mny-newton}

Với một sự phân huỷ, ta giải phương trình một lần là xong mãi mãi. Còn `2 B -> B + C` thì sao? Tốc độ của nó có $b$ hai lần. Cho một bước bắt đầu ở $b = 1$, và cho $h$ nhân với hằng số bằng 1. Khi đó điểm cuối $x$ phải thoả mãn
$$ x = 1 - x^2. $$ {#eq:mny-one-meets-two}

Phương trình này thì bạn giải được bằng công thức nghiệm của phương trình bậc hai. Nhưng mạng của ta có ba phương trình như thế, rối vào nhau, và không khí sẽ có hai mươi ba. Vì thế ta chọn một cách dùng được cho tất cả. Hãy đoán. Xem số đoán sai bao nhiêu. Rồi dùng độ dốc của cái "sai bao nhiêu" ấy để đoán một số tốt hơn. Đó là cú nhảy theo tiếp tuyến (@der:num-newton), và cách này là của Newton.

::: figure fig:mny-guess {fig=f5-08-equation-in-each-step width=1}
Ba số đoán cho điểm cuối của một bước. "Sai" là $1 - x - x^2$, và nó phải bằng 0.
:::

Bạn hãy tự làm tấm thẻ đầu của @fig:mny-guess. Số đoán là cái ta có lúc đầu, $x = 1$. Nó sai $1 - 1 - 1 = -1$. Khi $x$ tăng một chút, $1 - x - x^2$ giảm nhiều gấp $1 + 2x$ lần chừng ấy, và ở đây là 3 lần. Vậy ta phải đi xuống một phần ba: 0,6667. Tấm thẻ thứ hai sai −0,1111 và giảm nhanh gấp 2,3333 lần, nên ta đến 0,6190. Tấm thứ ba cho 0,6180. Số đoán thứ tư sẽ là 0,618034, và số thứ năm vẫn thế. Ta dừng khi số đoán không còn nhúc nhích nữa.

Đây là một bước cho cả mạng:

```go file=examples/F5/network/step.go region=end
// End takes one step of h seconds with the slope at its end.
func (n Network) End(c []float64, h float64) ([]float64, error) {
    guess := append([]float64{}, c...) // begin with what is there now
    for range 20 {
        slopes := n.Slopes(guess)
        wrong := make([]float64, len(c))
        for i := range c {
            wrong[i] = c[i] + h*slopes[i] - guess[i]
        }
        better, err := solve(n.Bends(guess), h, wrong)
        if err != nil {
            return nil, err
        }
        settled := true
        for i := range guess {
            guess[i] = guess[i] + better[i]
            settled = settled && math.Abs(better[i]) <= 1e-10*math.Abs(guess[i])+tiny
        }
        if settled {
            return guess, nil
        }
    }
    return nil, errGuess
}
```

Bạn gặp lại các tấm thẻ. `guess` bắt đầu bằng những gì đang có. `wrong` là hiệu hai vế của @eq:mny-one-meets-two, cho từng chất. Rồi `solve` cho biết mỗi số đoán phải dời đi bao nhiêu. Với một ẩn, đó là một phép chia cho 3. Với ba ẩn, đó là ba phương trình thuộc loại đơn giản mà bạn đã học ở trường, và hàm `solve` khử dần từng ẩn một. `n.Bends` lập bảng cho việc ấy: mỗi độ dốc thay đổi bao nhiêu khi có thêm một chút của mỗi chất? Chương trình tính cả điều này từ danh sách, nên vẫn chẳng ai phải viết công thức nào.

Cuối mỗi vòng, ta hỏi mọi số đoán đã đứng yên chưa. Nếu sau hai mươi vòng mà vẫn chưa, hàm trả về một lỗi. Nó không trả về số đoán cuối cùng như thể đó là đáp án. Một chương trình biết nói "tôi không biết" đáng giá hơn một chương trình lịch sự.

## Bốn mươi bước êm ả {#sec:mny-forty}

::: example ex:mny-forty-steps (Bốn mươi bước thay cho năm mươi bảy nghìn)
Ta lại đi đến 40 giây, lần này với `end` thay cho `beginning`. Mỗi bước dài được hẳn một giây.

```text
go run ./F5/cmd/08-steps end 1 40
go run ./F5/cmd/08-steps end 0.1 40
```

```text
40 steps, at 40 s: A 0.7191924  B 9.317483e-06  C 0.2807983
400 steps, at 40 s: A 0.716175  B 9.199068e-06  C 0.2838158
```

Không dòng nào nói đến một lượng nhỏ hơn 0, và không có gì vỡ. Bước dài 1 s có $\lambda h = 3393$. Với Euler, như thế là dài gấp 1700 lần mức cho phép.

*Chúng tốt đến đâu?* Giá trị đúng là 0,7158271. Với bốn mươi bước, A sai 0,0034, tức là nửa phần trăm. Với 400 bước, nó sai 0,00035. Số bước gấp mười, sai số còn một phần mười.
:::

Mỗi bước như thế tốn công hơn. Nó thử khoảng bốn số đoán, và với mỗi số đoán nó lập một bảng rồi giải ba phương trình. Nhưng bạn cần ít bước hơn cả nghìn lần. Với một phản ứng không có phần nào nhanh thì cuộc đổi chác này lại lỗ, và ở đó bạn nên giữ một phương pháp chỉ nhìn về phía trước (@sec:num-price).

## Êm không có nghĩa là chính xác {#sec:mny-calm}

Hãy so hai đáp án một lần nữa. Lượt chạy 40 bước trông trơn tru chẳng kém gì lượt chạy 400 bước. Trong @fig:mny-calm bạn thấy điều mà không lượt chạy riêng lẻ nào cho bạn thấy được: mỗi lượt cách đường cong đúng bao xa.

::: figure fig:mny-calm {fig=f5-08-calm-is-not-exact width=1}
Sai số của A dọc đường, tính bằng phần nghìn. Không có gì rung lắc, vậy mà sau 5 giây đường cong phía trên sai 6,6 phần nghìn.
:::

Cơn bão của mục trước có một mặt tốt. Bạn không thể không thấy nó. Bước nhìn từ điểm cuối đã lấy mất của bạn lời cảnh báo ấy. Nó cho một đường cong êm với bước dài bao nhiêu cũng được, kể cả một độ dài ngớ ngẩn. Vậy lần nào bạn cũng phải tự hỏi: bước đã đủ ngắn chưa? Trong vở thí nghiệm, bạn sẽ viết hai con số ở trên cạnh nhau, rồi ghi: "Hai số khớp nhau đến 0,003." Chương trình có tự hỏi mình được không?

::: figure fig:mny-check-implicit {fig=f5-08-check-implicit width=1}
Dùng cho phần tự kiểm tra: hai lượt chạy, P và Q, cho cùng một sự phân huỷ và với cùng một bước.
:::

::: check chk:look-from-the-end
1. Phương pháp nào đã cho các điểm P trong @fig:mny-check-implicit, và phương pháp nào cho Q? Bước dài bao nhiêu, tính theo giá trị của $kh$?
2. Một sự phân huỷ có hằng số 0,5 mỗi phút, và một bước nhìn từ điểm cuối dài 6 phút. Từ 1 còn lại bao nhiêu? Đáp án đúng là 0,050. Điều đó cho bạn biết gì?
3. Hãy đoán thêm một lượt: bước bắt đầu ở 1, và điểm cuối phải thoả mãn $x = 1 - 2x^2$. Bắt đầu với $x = 1$, rồi tìm hai số đoán tốt hơn.
4. Một người bạn nói: "Bước nhìn từ điểm cuối thì ổn định, nên tôi không cần chạy lần thứ hai." Bạn trả lời thế nào?
:::
