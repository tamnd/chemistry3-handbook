---
title: Bài tập
source: content/P4-chemical-kinetics/14-back-and-forth/exercises.md
source_hash: 1d36f35a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một bảng tính. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Mọi bài ở đây đều làm trên giấy.

## Những bước đầu tiên

::: exercise exr:osc-s-or-not {level=1 kind=data views=true}
Hai phản ứng tạo ra một sản phẩm. Bảng cho biết phần đã phản ứng.

| Thời gian, phút | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Phản ứng 1 | 0,062 | 0,181 | 0,423 | 0,708 | 0,890 | 0,964 |
| Phản ứng 2 | 0,259 | 0,451 | 0,593 | 0,699 | 0,777 | 0,835 |

Hãy vẽ tay cả hai đường cong. Rồi với mỗi phản ứng, hãy tìm đồ thị biến nó thành đường thẳng, và gọi tên định luật. Trong phản ứng nào sản phẩm tự tiếp sức cho mình?
:::

::: exercise exr:osc-period-of-a-record {level=1 kind=data}
Trong một phút của lần chạy 5, các chỗ cắt qua một mức đứng ở 601,1; 606,9; 613,0; 618,9; 624,8; 630,8; 636,7; 642,7; 648,6 và 655,0 s. Chu kì trung bình là bao nhiêu? Lượt nào ngắn nhất, lượt nào dài nhất? Với nhịp này, bạn chờ đợi bao nhiêu lượt trong mười phút?
:::

::: exercise exr:osc-which-is-dead {level=1 kind=context views=true}
Ba hỗn hợp đang dao động, và có người đẩy mỗi hỗn hợp một lần. Hỗn hợp A trở về độ cao cũ sau hai lượt. Hỗn hợp B phẳng ra rồi cứ phẳng như thế. Hỗn hợp C dao động tiếp với những làn sóng cao gấp đôi trước, chừng nào còn có người nhìn. Hãy vẽ ba bản ghi. Hỗn hợp nào đã chết? Hỗn hợp nào có chu trình giới hạn? Hỗn hợp nào chỉ gặp trên giấy?
:::

::: exercise exr:osc-how-many-rounds {level=1 kind=estimation}
Zhabotinsky viết rằng một lượt mất vài chục giây, và một bình kín có thể đi qua tới vài nghìn lượt [@zhabotinsky2007]. Bạn có thể ngồi xem một chiếc bình như thế nhiều nhất là bao lâu? Bạn có thức để xem không?
:::

## Hai ý cùng một lúc

::: exercise exr:osc-rate-at-the-top {level=2 kind=derivation}
Hãy chứng tỏ rằng tốc độ của $\ce{A + B -> 2B}$ lớn nhất khi $a = b$ mà không dùng đến đạo hàm: viết $a = \tfrac12c_0 + d$ và $b = \tfrac12c_0 - d$. Tốc độ lớn nhất là bao nhiêu? Rồi có người tăng gấp đôi cả $a_0$ lẫn $b_0$. Tốc độ lớn nhất thay đổi thế nào, và thời điểm dốc nhất thay đổi thế nào?
:::

::: exercise exr:osc-round-by-hand {level=2 kind=computation}
Hãy đi một lượt bằng bút chì, xuất phát từ $x$ = 1,5 và $y$ = 1, với những bước nửa đơn vị và quy tắc của @eq:osc-by-hand. Giữ hai chữ số sau dấu phẩy. Sau bao nhiêu bước thì bạn trở lại? Bạn tìm được chu kì nào, và nó cách con số 6,38 của máy tính bao xa?
:::

::: exercise exr:osc-small-period {level=2 kind=derivation}
Hãy trở lại @eq:osc-lotka với tất cả các hằng số. Chứng tỏ rằng một dao động nhỏ quanh điểm nghỉ có chu kì $2\pi/\sqrt{k_1a\,k_3}$. Vì sao trong đó không có $k_2$? Tính chu kì với $k_1a$ = 0,20 mỗi giây và $k_3$ = 0,050 mỗi giây.
:::

::: exercise exr:osc-two-loops {level=2 kind=data views=true}
@fig:osc-problem-loops có hai vòng và hai bản ghi của $x$. Bản ghi nào thuộc về vòng nào? Hãy đọc cả hai chu kì từ các bản ghi. Rồi phác bản ghi của $y$ cho vòng Q, ở dưới bản ghi của $x$ và với cùng trục thời gian.
:::

::: figure fig:osc-problem-loops {fig=p4-14-problem-two-loops width=1}
Cho @exr:osc-two-loops. Bên trái là hai vòng của các phương trình Lotka, bên phải là hai bản ghi của $x$ theo thời gian.
:::

::: exercise exr:osc-sixth-run {level=2 kind=data}
Một người bạn thêm một giọt chất mới vào bình đo thứ sáu có hỗn hợp của @lab:osc-five-runs, và tìm được chu kì 5,0 s. "Nó làm đồng hồ chạy nhanh hơn!" Năm lần chạy không có giọt ấy cho 5,51; 5,46; 5,73; 5,33 và 6,25 s. Với độ tin cậy 95 phần trăm, bạn chờ đợi lần chạy thứ sáu *không có* giọt ấy nằm trong khoảng nào? Bạn nói gì với người bạn, và thí nghiệm tiếp theo nên ra sao?
:::

::: exercise exr:osc-wave-against-spreading {level=2 kind=estimation}
Một làn sóng trong chiếc đĩa chạy 5 mm mỗi phút. Một chất màu không có phản ứng nào thì lan ra một đoạn chừng $\sqrt{2Dt}$, với $D = 1\times10^{-9}$ m²/s cho một phân tử nhỏ trong nước. Chất màu đi được bao xa trong một phút, và trong mười phút? Nó cần bao lâu để đi hết 5 cm mà làn sóng chạy trong mười phút? Chỗ khác nhau từ đâu ra?
:::

::: exercise exr:osc-fed-tank {level=2 kind=derivation}
Một bể có cánh khuấy chứa phản ứng $\ce{A + B -> 2B}$. Chất lỏng mới có $a_0$ chất A và không có B chảy vào, và chừng ấy thể tích chảy ra. Mỗi giây, một phần $\varphi$ của những gì trong bể được thay mới. Sau một lúc, $a + b = a_0$. Hãy tìm lượng B không đổi theo thời gian. Với $\varphi$ nào thì không còn chút B nào? Điều này nhắc bạn nhớ đến gì trong bếp, hay ở một dòng sông?
:::

::: exercise exr:osc-how-far-from-rest {level=2 kind=computation}
Trong bình kín của mô hình, X dao động ở gần 0,01, còn cân bằng của nó nằm ở $1{,}0\times10^{-6}$. Thế hoá học của X cao hơn ở cân bằng bao nhiêu, tính bằng đơn vị $RT$ và bằng kJ/mol ở 25 °C? Hãy dùng $\mu = \mu^\circ + RT\ln c$. So với hiệu của $\mu$ giữa đỉnh của một làn sóng, 0,021, và chỗ thấp của nó, 0,010.
:::

::: exercise exr:osc-letter-of-an-editor {level=2 kind=context}
Bạn là biên tập viên của một tạp chí năm 1951. Một bài báo nói rằng màu của một chất lỏng trong suốt cứ mất đi rồi trở lại suốt một giờ. Hãy viết một lá thư nhiều nhất là tám câu. Thư phải công bằng, phải gọi tên những điều bạn nghi ngờ, và phải nói ba quan sát nào sẽ làm bạn đổi ý.
:::

## Cho một buổi tối dài

::: exercise exr:osc-mean-over-a-loop {level=3 kind=derivation}
Hãy chứng tỏ rằng giá trị trung bình của $x$ trong một lượt của @eq:osc-lotka-short đúng bằng 1, với mọi vòng, và giá trị trung bình của $y$ cũng thế. Rồi trở lại với các hằng số. Có người bón phân cho đồng cỏ, nên $a$ lớn hơn mười phần trăm. Lượng trung bình của X thay đổi ra sao, và của Y thì sao? Bạn có ngạc nhiên không?
:::

::: exercise exr:osc-one-cannot-swing {level=3 kind=derivation}
Chỉ có một chất ẩn X có nồng độ thay đổi, mọi chất khác được giữ không đổi. Tốc độ thay đổi của nó tuỳ vào nồng độ của chính nó, $\mathrm{d}x/\mathrm{d}t = F(x)$, với $F$ trơn. Hãy chứng tỏ rằng $x$ không bao giờ dao động được, dù $F$ là gì. Chứng minh của bạn hỏng ở chỗ nào khi có hai chất ẩn? Và nó hỏng ở chỗ nào khi cái phanh đến trễ?
:::

::: exercise exr:osc-edges-of-f {level=3 kind=derivation}
Hãy tìm hai mép của dao động trong mô hình của @eq:osc-oregonator khi $q$ rất nhỏ. Trạng thái nghỉ mất chỗ bám khi một cú đẩy nhỏ theo $x$ lớn lên nhanh hơn mức $z$ có thể đuổi kịp: khi
$$ \frac1\varepsilon\,\frac{\partial}{\partial x}\left[x(1-x) - fz\,\frac{x-q}{x+q}\right] > 1 \quad\text{ở điểm nghỉ.} $$
Hãy chứng tỏ rằng điều này cho $f > \tfrac12(1+\varepsilon)$ ở mép dưới và $1 - (f^2-1)/(2f) > \varepsilon$ ở mép trên. Tính cả hai với $\varepsilon = 0{,}04$ và so với @ex:osc-oregonator. Còn lại gì khi $\varepsilon$ tiến đến không?
:::

::: exercise exr:osc-what-next {level=3 kind=context}
Một bản ghi dao động với chu kì 5,5 s trong mười phút. Rồi các lượt dài ra và các đỉnh thấp xuống. Ba người bạn có ba ý. Nhiên liệu sắp hết. Bình đo nguội đi. Điện cực bị bẩn. Với mỗi ý, hãy nói bạn sẽ thấy gì nếu nó đúng còn hai ý kia thì không. Bạn sẽ đo gì tiếp theo, nếu chỉ được chọn một thứ? Hãy nói phép đo của bạn loại được ý nào và không loại được ý nào.
:::
