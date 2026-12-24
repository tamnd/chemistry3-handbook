---
title: Phản ứng êm ả bị vỡ
source: content/F5-programming-and-data-for-chemists/08-many-reactions/02-the-calm-reaction-that-broke.md
source_hash: e2f38d4d
translator: agent:vi-2026-12
reviewed_by: ""
---

Giờ ta đã có các độ dốc, và một bước Euler chỉ cần có thế. Vậy hãy bắt đầu với A = 1, không có gì khác, và đi đến 40 giây. Mỗi bước nên dài bao nhiêu? Trung bình A đợi 25 giây, nên một phần mười giây có vẻ đã cẩn thận. Ta còn cẩn thận hơn nữa, và lấy một phần nghìn.

## Chín giây êm đẹp {#sec:mny-nine-seconds}

Bản thân bước đi thì ngắn gọn. Mỗi lượng dời đi một đoạn bằng độ dài của bước nhân với độ dốc của nó:

```go file=examples/F5/network/step.go region=euler
// Euler takes one step of h seconds with the slope at its beginning.
func (n Network) Euler(c []float64, h float64) []float64 {
    next := make([]float64, len(c))
    for i, slope := range n.Slopes(c) {
        next[i] = c[i] + h*slope
    }
    return next
}
```

Chương trình `08-steps` lặp lại việc này. Bạn cho nó biết phương pháp, độ dài của bước và điểm cuối, thời gian đều tính bằng giây. Lần đầu ta dừng ở 9 giây, rồi ta xin đến 40 giây:

```text
go run ./F5/cmd/08-steps beginning 0.001 9
go run ./F5/cmd/08-steps beginning 0.001 40
```

```text
9000 steps, at 9 s: A 0.7877694  B 3.918907e-05  C 0.2121914
an amount was below zero for the first time at 3.442 s
9388 steps: the run broke at 9.388 s
an amount was below zero for the first time at 3.442 s
```

Dòng đầu trông ổn. A ít đi, C nhiều lên, B có một chút xíu, và cả ba cộng lại bằng 1. Nhưng ta đã bảo chương trình để ý những lượng nhỏ hơn 0, và nó tìm thấy một lượng như thế ở 3,4 giây. Và 0,39 giây sau cái dòng trông rất ổn kia, lượt chạy vỡ. Ta gọi là vỡ khi có một lượng vượt quá một triệu, vì chỉ vài bước nữa là chương trình chỉ còn in ra `NaN`.

Ngay cả cái dòng trông rất ổn cũng sai. Giá trị đúng của A ở 9 giây là 0,8496, còn chương trình nói 0,788. Trong kết quả in ra không có gì báo cho bạn biết điều đó.

::: figure fig:mny-three-sizes {fig=f5-08-three-sizes width=1}
Các đường cong đúng, trải trên chín luỹ thừa của mười theo thời gian. B có mặt từ giây phút đầu tiên, và lúc nào cũng rất ít.
:::

Trong @fig:mny-three-sizes bạn thấy điều lẽ ra phải có. Cả ba đường cong đều trơn. B leo lên trong mấy phần nghìn giây đầu tiên, rồi giảm dần suốt nhiều ngày. Không có góc nào và không có cú nhảy nào. Vậy cơn bão từ đâu ra?

## Hai tốc độ trong một cái cốc {#sec:mny-two-speeds}

Hãy đẩy B một cái thật nhẹ. Ở 40 giây, thêm vào cốc một phần triệu B, rồi xem phần thêm ấy ra sao. Giai đoạn 2 và giai đoạn 3 lại lấy nó đi. Nhanh bao nhiêu? Tốc độ của giai đoạn 2 là $3 \times 10^7 b^2$. Với một phần thêm nhỏ $\delta$, nó tăng $2 \times 3 \times 10^7 b\,\delta$. Tốc độ của giai đoạn 3 tăng $10^4 c\,\delta$. Ở 40 giây, $b = 9{,}19 \times 10^{-6}$ và $c = 0{,}284$. Hai số đứng trước $\delta$ là 551 và 2842 mỗi giây. Cộng lại là 3393 mỗi giây.

Vậy phần B thêm vào giảm như một chất phân huỷ có hằng số tốc độ 3393 mỗi giây. Sau vài phần nghìn giây là nó hết. Còn A? Một cú đẩy khác, vào A và C, tắt với 0,021 mỗi giây, và phải mất nhiều phút. Ta gọi những con số như thế là các *tốc độ tắt* của mạng phản ứng, và viết $\lambda$ cho chúng, như với mọi sự phân huỷ. Tốc độ tắt nhanh và tốc độ tắt chậm cách nhau 160 000 lần (@fig:mny-two-speeds).

::: figure fig:mny-two-speeds {fig=f5-08-fast-and-slow-numbers width=1}
Hai tốc độ tắt của danh sách, từ một phần nghìn giây đầu tiên cho đến cuối. C càng nhiều thì giai đoạn 3 càng nhanh, và đường phía trên cũng vậy.
:::

Những phương trình như thế được gọi là *cứng*. Bạn đã gặp từ này với hai sự phân huỷ nối tiếp nhau, trong đó cái nhanh đã xong mà vẫn cai quản bước đi (@sec:num-still-rules). Ở đây chẳng ai viết con số 3393 vào danh sách. Nó sinh ra từ các hằng số *và* các lượng, và nó thay đổi trong lúc phản ứng chạy.

Còn người bạn lúc đầu, người muốn bỏ B ra thì sao? B gần như không có, nhưng tất cả những gì trở thành C đều đã đi qua B. Không có B thì giai đoạn 2 và giai đoạn 3 chẳng có gì để lấy. A sẽ giảm mà không bao giờ quay lại, và sẽ không có chút C nào. Thứ gần như không có vẫn có thể là con đường duy nhất. Có một cách khéo để chương trình khỏi phải lo phần nhanh, và bạn sẽ tìm ra nó ở @exr:mny-steady. Cách ấy không bỏ B ra. Nó tính B theo một lối khác.

## Bước dài nhất {#sec:mny-longest}

::: derivation der:mny-longest-step (Một bước được dài đến đâu?) {lean="none: hai dòng đại số và một nhận xét về các luỹ thừa của một số"}
Một cú đẩy nhỏ $\delta$ vào một mạng đang êm sẽ tắt với tốc độ $\lambda$. Độ dốc của nó là $-\lambda\delta$, nên một bước Euler biến nó thành
$$ \delta_{\text{mới}} = \delta - h\lambda\,\delta = (1 - \lambda h)\,\delta. $$ {#eq:mny-push}
Đây chính là phép tính của @der:num-stable, chỉ có tên gọi là mới. Cú đẩy tắt đi nếu số trong ngoặc nằm giữa −1 và 1. Nó luôn nhỏ hơn 1. Nó lớn hơn −1 chừng nào
$$ h < \frac{2}{\lambda}. $$ {#eq:mny-longest}
Một mạng có vài tốc độ tắt, mỗi cách đẩy một tốc độ. Bước đi phải hợp với tất cả. Vì thế $\lambda$ trong @eq:mny-longest là tốc độ tắt *lớn nhất*.
:::

::: figure fig:mny-jump-over {fig=f5-08-jump-over width=1}
Một cú đẩy bằng 1, và những bước sau làm gì với nó. Ở cả hai hình, lần nào điểm cũng nhảy qua vạch êm.
:::

@fig:mny-jump-over có cả hai trường hợp. Với $\lambda h = 1{,}6$, số trong ngoặc là −0,6. Điểm nhảy sang phía bên kia vạch êm, nhưng rơi xuống gần vạch hơn. Với $\lambda h = 2{,}4$, số trong ngoặc là −1,4, và điểm rơi xuống xa hơn. Độ dốc tiếp theo vì thế lớn hơn, và nó ném điểm trở lại qua vạch mạnh hơn nữa. Cả cơn bão chỉ có thế. Không phân tử nào làm như vậy. Độ dốc đúng ở đầu bước, rồi không ai hỏi lại nó cho đến cuối bước.

::: example ex:mny-longest-step (Cần bao nhiêu bước cho bốn mươi giây?)
Ở 40 giây, tốc độ tắt lớn nhất là 3393 mỗi giây. Bước an toàn dài nhất là $2/3393 = 5{,}9 \times 10^{-4}$ s.

*Bước của ta.* $10^{-3}$ s là quá dài ở đó. Thật ra nó đã quá dài gần như ngay từ đầu. B cần hai phần nghìn giây để leo lên, và từ lúc ấy tốc độ tắt lớn hơn 2000 mỗi giây. C càng nhiều thì tốc độ tắt càng lớn, và bước của ta càng vượt xa giới hạn.

*Số bước.* Hãy lấy bước an toàn dài nhất ở từng lúc. Cộng lại trên 40 giây thì được 57 000 bước. Nếu mọi bước dài như nhau thì cần nhiều hơn một chút, vì lúc cuối cùng quyết định cho tất cả: $40/(5{,}9 \times 10^{-4}) = 68\,000$.

*Ba độ dài.* Với 0,001 s, lượt chạy vỡ ở 9,4 s, và với 0,0007 s thì nó vỡ ở khoảng 27 s. Với 0,0005 s thì nó đến nơi, sau 80 000 bước, và ở đó A là 0,7158253. Giá trị đúng là 0,7158271.
:::

::: figure fig:mny-lengthen {fig=f5-08-lengthen-the-step width=1 interactive=lengthen-the-step}
Một cú đẩy vào B ở 40 giây, với những bước dài 0,0005 s. Trên trang web, bạn thay đổi được độ dài của bước. Hãy tìm độ dài mà ở đó dao động tắt dần biến thành cơn bão.
:::

Và ta được gì từ 57 000 bước ấy? Hãy nhìn @fig:mny-for-nothing. Đường cong gần như không uốn. Với bút chì, bạn sẽ vẽ nó qua năm điểm. Các bước ngắn không phải vì đường cong cần thế. Chúng ngắn vì một thứ đã xong từ lâu sẽ quay lại nếu chúng dài hơn.

::: figure fig:mny-for-nothing {fig=f5-08-steps-for-nothing width=1}
A giảm từ 1 xuống 0,72. Bên dưới, cứ một nghìn bước thì có một vạch đỏ.
:::

## Vì sao nó không vỡ ngay {#sec:mny-why-so-late}

Vẫn còn một điều lạ. Với 0,001 s, giới hạn của @eq:mny-longest bị vượt qua sau hai phần nghìn giây. Vậy mà đến 9,4 giây lượt chạy mới vỡ. Sao muộn thế?

Vì cơn bão của B không được tự do lớn lên. Khi B nhảy lên, nó gặp nhiều B hơn, và giai đoạn $\ce{2 B}$ kéo nó xuống mạnh hơn. Thế là B dao động trong một dải có bề rộng nhất định, và suốt mấy giây dải ấy chỉ rộng ra từ từ. Đó là dải sẫm của @fig:mny-opening. Bạn thấy được mép dưới của nó hạ xuống. Ở 3,4 giây nó xuống dưới 0.

Một lượng âm là điều vô nghĩa, nhưng chương trình không biết. Nó nhân $b \times b$, mà tích của hai số âm là số dương. Khi giá trị âm còn nhỏ, giai đoạn 1 vẫn mang đủ B mới đến để nâng nó lên. Nhưng có một cái mép. Gần −0,00009, cả ba giai đoạn cùng kéo B xuống *thấp hơn nữa*, và mỗi vòng kéo mạnh hơn vòng trước. Qua khỏi mép ấy, các lượng tự bình phương ở mỗi bước. $10^{-4}$, $10^{-3}$, 1, 1000: vài bước sau thì máy không còn số nào để viết. Nó viết `NaN`.

::: figure fig:mny-when-it-breaks {fig=f5-08-when-it-breaks width=1}
Bốn độ dài của bước, và chỗ mỗi lượt chạy kết thúc. Độ dài cuối cùng nằm dưới giới hạn suốt cả đoạn.
:::

Vỡ chính xác lúc nào là tuỳ ở những chữ số cuối. Một máy khác làm tròn theo cách khác có thể vỡ sớm hơn hay muộn hơn vài phần trăm giây, thậm chí một phần mười. Cơn bão không phải là chỗ dành cho những con số chính xác.

::: example ex:mny-sum (Bài kiểm thử không nhìn thấy gì)
Trước mỗi lượt chạy, bạn chọn một bài kiểm thử. Bài của bạn là: A + B + C phải bằng 1.

Hãy cộng các số của lượt chạy ở 9 giây: $0{,}7877694 + 0{,}0000392 + 0{,}2121914 = 1{,}0000000$. Bài kiểm thử đạt, đến bảy chữ số. Lúc ấy A sai 7 phần trăm, và B đã nhỏ hơn 0 trong hơn hai nghìn bước.

Có thể như thế được sao? @law:mny-atoms-stay nói rằng tổng giữ nguyên với *mọi* tốc độ. Trong cơn bão, các tốc độ là vô nghĩa, nhưng chúng được lấy từ bể này và đưa sang bể kia một cách hoàn toàn trung thực. Vì vậy tổng đúng đến tận phút cuối, khi các số lớn đến mức việc làm tròn nuốt mất số 1.
:::

::: figure fig:mny-sum {fig=f5-08-sum-is-one-in-the-storm width=1}
Ở trên là cơn bão, ở dưới là tổng của cả ba, vào cùng những lúc ấy.
:::

Vậy hãy dùng tổng để kiểm thử *danh sách* của bạn. Với các bước thì cần những bài kiểm thử khác. Có lượng nào âm không? Kết quả có giữ nguyên khi bạn chia đôi bước không? Câu thứ hai là bài kiểm thử bạn đã biết từ @rem:num-two-runs, và ta sẽ dựng nó vào ngay trong chương trình.

::: misconception mis:mny-wild (Đường cong dữ dội nghĩa là phản ứng dữ dội)
Một đồ thị dao động lên xuống, mỗi lúc một nhanh, rồi vọt ra khỏi khung hình. Nghĩ rằng trong cốc đang có chuyện dữ dội là lẽ tự nhiên. Ở @sec:mny-longest, cái cốc yên lặng. Thứ dao động là bước đi.

::: figure fig:mny-wild {fig=f5-08-error-wild-is-chemistry width=1}
Vẫn ba phương trình tốc độ ấy, vẫn mười giây ấy.
:::

Ba câu hỏi giúp được bạn. Khi bạn chia đôi bước, dao động có thay đổi không? Dao động thật thì giữ nguyên. Nó có lên xuống theo từng bước một không? Phân tử không biết các bước của bạn. Có gì nhỏ hơn 0 không? Không lượng nào nhỏ hơn 0 được. Có những phản ứng dao động thật, và một tập về động học có hẳn một chương về chúng (@sec:osc-one-makes-two). Mỗi dao động của chúng dài nhiều bước, và với bước dài bằng một nửa thì trông vẫn y như vậy.

Chúng tôi không biết nghiên cứu nào hỏi người ta về ý này. Chúng tôi phỏng đoán là bạn có thể gặp nó.
:::

::: figure fig:mny-check-storm {fig=f5-08-check-storm width=1}
Dùng cho phần tự kiểm tra: một cú đẩy bằng 1, và năm bước.
:::

::: check chk:the-calm-reaction-that-broke
1. Trong @fig:mny-check-storm, mỗi bước dài 0,010 s. Tốc độ tắt $\lambda$ của cú đẩy này là bao nhiêu? Bước an toàn dài nhất là bao nhiêu?
2. Các tốc độ tắt của một mạng là 0,3; 40 và 5000 mỗi giây. Bạn muốn theo dõi một phút bằng các bước Euler. Bạn cần ít nhất bao nhiêu bước?
3. Một lượt chạy cho đường cong trơn, và mọi tổng đều giữ nguyên. Bạn còn chưa làm bài kiểm thử nào?
4. Bạn của bạn nhân đôi mọi hằng số của danh sách. Bước an toàn dài nhất sẽ ra sao?
:::
