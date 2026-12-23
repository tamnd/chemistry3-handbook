---
title: Hai đầu của một định luật
source: content/P4-chemical-kinetics/15-the-clock-again/02-two-ends-of-one-law.md
source_hash: cfc48102
translator: agent:vi-2026-12
reviewed_by: ""
---

Chỉ có một công thức, mà hai nhóm lại tìm ra những thứ đơn giản hơn. Sao lại thế được? Hãy đưa công thức ấy đến hai đầu của nó.

## Quay về rất ít, hay quay về gần hết {#sec:clo-ends}

*Đầu thứ nhất.* Giả sử bên cạnh iodide có ít hydrogen peroxide, hoặc $k_4$ nhỏ. Khi đó $x$ nhỏ hơn 1 rất nhiều, phần đi tới gần bằng 1, và định luật là
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}]. $$

*Đầu thứ hai.* Giả sử hydrogen peroxide nhiều đến mức gần như $\ce{HOI}$ nào cũng gặp một phân tử hydrogen peroxide trước. Khi đó $x$ lớn hơn 1 rất nhiều, và $1/(1 + x)$ gần bằng $1/x$. Hydrogen peroxide làm ra nhiều $\ce{HOI}$ hơn, và cũng gửi trả nhiều hơn, theo cùng một hệ số. Nó tự triệt tiêu:
$$ r = \frac{k_2k_3}{k_4}\,[\ce{I-}]^2. $$

::: law law:clo-both-ends (Hai đầu của chiếc đồng hồ) {lean="none: hai giới hạn của định luật đầy đủ"}
Nếu $x \ll 1$, chiếc đồng hồ có bậc một theo iodide và bậc một theo hydrogen peroxide. Nếu $x \gg 1$, nó có bậc hai theo iodide và bậc 0 theo hydrogen peroxide. Ở giữa hai đầu, các bậc là
$$ p = \frac{1}{1 + x} \ \text{ theo hydrogen peroxide}, \qquad n = 1 + \frac{x}{1 + x} \ \text{ theo iodide}, \qquad n + p = 2. $$ {#eq:clo-orders}
:::

Đầu thứ hai có *dạng* của định luật năm 2019, còn đầu thứ nhất có dạng của định luật năm 2025. Một danh sách giai đoạn chứa cả hai.

::: figure fig:clo-one-mechanism {fig=p4-15-one-mechanism-two-ends width=1}
Tốc độ theo hydrogen peroxide, với một lượng iodide cố định, trên hai trục logarit. Bên trái, đường cong đi lên với độ dốc 1, còn bên phải nó nằm ngang. Hai đường đứt nét là hai định luật đơn giản. Chúng cắt nhau tại $x$ = 1, và ở đó tốc độ thật bằng một nửa con số mà chúng nói.
:::

Các bậc từ đâu mà ra? Bậc theo một chất là độ dốc trên các trục logarit. Tăng hydrogen peroxide gấp đôi thì số lần gặp cũng gấp đôi. Nhưng phần đi tới lại co nhỏ. Tại $x$ = 1, hai tác dụng ấy để lại một nửa, và bậc là một phần hai. Không có phân tử nào bị cắt đôi. *Một bậc không nguyên kể về một ngã rẽ chưa ngã ngũ.*

::: figure fig:clo-order-slides {fig=p4-15-order-that-slides width=1}
Hai bậc theo $x$. Bậc theo hydrogen peroxide trượt từ 1 xuống 0, còn bậc theo iodide trượt từ 1 lên 2. Suốt dọc đường, tổng của chúng là 2.
:::

Và hãy xem nó trượt chậm đến thế nào. Muốn đi từ $p$ = 0,9 đến $p$ = 0,1, bạn phải tăng $x$ từ 1/9 lên 9. Như vậy hydrogen peroxide phải tăng 81 lần. Ai chỉ tăng hydrogen peroxide lên 3 lần rồi nhìn một đường hơi cong sẽ gọi nó là đường thẳng.

::: figure fig:clo-slide {fig=p4-15-slide-to-the-other-end width=1 interactive=slide-to-the-other-end}
Thay đổi hydrogen peroxide và iodide, rồi xem chiếc cốc đi về đâu. Các lượng được tính theo đơn vị mà ở đó $k_3 = k_4$, và các hằng số do chúng tôi đặt ra.
:::

::: example ex:clo-where-they-meet (Nơi hai đầu gặp nhau)
Ở hỗn hợp nào thì hai định luật đơn giản cho cùng một tốc độ? Ở đó định luật đầy đủ nói gì?

*Cho chúng bằng nhau.* $k_2[\ce{I-}][\ce{H2O2}] = (k_2k_3/k_4)[\ce{I-}]^2$. Hằng số $k_2$ và một $[\ce{I-}]$ rút gọn mất, còn lại
$$ \frac{[\ce{H2O2}]}{[\ce{I-}]} = \frac{k_3}{k_4}. $$

*Định luật đầy đủ.* Với tỉ số này, $x$ = 1, và phần đi tới là 1/2. Vậy tốc độ thật chỉ bằng *một nửa* tốc độ mà cả hai định luật đơn giản cùng đưa ra. Không có gì mâu thuẫn ở đây. Mỗi định luật đã quên một khoản mất mát, và cả hai quên cùng một lượng.

*Bài học.* Hai định luật đơn giản khớp nhau tại một điểm vẫn có thể cùng sai tại chính điểm ấy.
:::

## Hai định luật dự báo điều gì {#sec:clo-foretell}

Bây giờ hãy lấy các con số của hai bài báo. Ta dùng cốc đầu tiên của @lab:fas-clock. Lúc đầu nó có 4,544 mmol/L vitamin C và 1,576 mmol/L phân tử iodine. Tính theo nguyên tử iodine thì có tất cả 6,36 mmol/L, và hydrogen peroxide là 176 mmol/L. Trong phòng là 22 °C.

::: example ex:clo-half (Một nửa hydrogen peroxide)
*Các hằng số.* Định luật năm 2019 có 0,57 L/(mol s) và bậc hai theo iodide [@kerr2019]. Định luật năm 2025 có 0,0663 L/(mol s), với bậc một và bậc một [@alsaleh2025]. Cả hai thuộc về những hỗn hợp pha bằng nước 40 °C. Với độ dốc 56 kJ/mol mà P2 lấy từ một tài liệu dạy học [@dolhun2012], ở 22 °C cả hai nhỏ đi theo hệ số 0,269: còn 0,154 và 0,0179.

*Câu chuyện thứ nhất, 2019.* Tốc độ là $0{,}1535 \times (6{,}36 \times 10^{-3})^2 = 6{,}21 \times 10^{-6}$ mol/(L s). Thời gian chờ là $2{,}97 \times 10^{-3}/6{,}21 \times 10^{-6}$ = 478 s. Với một nửa hydrogen peroxide, vẫn là 478 s.

*Câu chuyện thứ hai, 2025.* Tốc độ là $0{,}01786 \times 6{,}36 \times 10^{-3} \times 0{,}176 = 2{,}00 \times 10^{-5}$, và thời gian chờ là 148 s. Trong lúc chờ, một ít hydrogen peroxide mất đi, và nếu tính cả điều này thì là 149 s. Với một nửa hydrogen peroxide thì là 301 s.

*Sự khác nhau ấy đáng giá bao nhiêu.* Ở cốc đầu, hai câu chuyện khác nhau ba lần. Nhưng điều này treo vào các hằng số, còn các hằng số treo vào một nhiệt độ mà không bài báo nào ghi cho chính chất lỏng trong cốc. *Tỉ số* của hai cốc thì không. Nó là 1 trong câu chuyện này và 2 trong câu chuyện kia, ở nhiệt độ nào cũng vậy.
:::

::: example ex:clo-five-and-ten (Ít hơn năm lần và mười lần)
Nếu một nửa hydrogen peroxide cho hệ số 2 thì ít hơn nữa sẽ cho hệ số lớn hơn. Ít hơn năm lần, câu chuyện thứ nhất vẫn nói 478 s. Câu chuyện thứ hai nói 774 s thay cho 149 s, một tỉ số 5,2. Tỉ số này hơn 5 một chút, vì vài phần trăm hydrogen peroxide đã dùng mất có sức nặng hơn trong cốc có ít hydrogen peroxide. Ít hơn mười lần thì là 1622 s, tức 27 phút, và tỉ số là 10,9.

Còn dự đoán của bạn? 1 và 5 là câu trả lời của hai định luật. Bất cứ số nào nằm giữa chúng cũng là tin mới.
:::

## Đọc ngược tỉ số {#sec:clo-backwards}

Một tỉ số nằm giữa 1 và 5 nghĩa là gì? Gọi giá trị của cốc có nhiều hydrogen peroxide là $x$. Cốc có ít hơn năm lần thì có $x/5$. Hãy viết định luật đầy đủ cho cả hai rồi chia cho nhau:
$$ R = \frac{t_\text{ít}}{t_\text{nhiều}} = 5 \times \frac{1 + x/5}{1 + x} = \frac{5 + x}{1 + x}, \qquad \text{nên} \qquad x = \frac{5 - R}{R - 1}. $$ {#eq:clo-ratio}

Đây là một cỗ máy nhỏ. Bạn cho vào hai thời gian đọc trên đồng hồ bấm giờ, và nó cho ra việc làm của một phân tử mà không ai trong bếp nhà bạn nhìn thấy. Với $R$ = 3, nó cho $x$ = 1: một nửa số $\ce{HOI}$ quay về. Với $R$ = 4,2, nó cho 0,25, và cứ năm phân tử thì một quay về.

::: figure fig:clo-kitchen-map {fig=p4-15-kitchen-on-the-map width=1}
Tỉ số của hai thời gian chờ, khi hydrogen peroxide ít hơn năm lần, theo $x$ của cốc có nhiều hơn. Gần hai đầu, đường cong nằm ngang, nên ở đó một tỉ số chỉ cho một giới hạn của $x$. Ở giữa, nó cho một con số.
:::

Nhưng chỉ khi các giai đoạn đúng là các giai đoạn của @mech:clo-fork. Cỗ máy này không biết câu chuyện nào khác.

## Mỗi nhóm đứng ở đâu? {#sec:clo-where-they-stood}

Vậy là có một lời giải thích êm đẹp. Một nhóm có nhiều hydrogen peroxide và đứng ở đầu thứ hai. Nhóm kia có ít hơn và đứng ở đầu thứ nhất. Không ai sai, và không ai phải nhường ai. Bài báo năm 2025 khởi đầu bằng đúng ý ấy [@alsaleh2025]. Có đúng vậy không?

Đừng nhận nó chỉ vì nó êm đẹp. Hãy vẽ bản đồ.

::: figure fig:clo-where-each-stood {fig=p4-15-where-each-group-stood width=1}
Các hỗn hợp của hai bài báo, với hydrogen peroxide theo tổng số nguyên tử iodine. Chấm: chín công thức pha của năm 2019, lấy từ bảng số liệu mở. Thanh: ba khoảng của năm 2025. Vòng tròn: hai hàng cốc mà bạn sẽ pha. Mỗi đường thẳng ứng với một tỉ số hydrogen peroxide trên nguyên tử iodine, và dọc một đường như thế thì $x$ không đổi. Hỗn hợp của hai nhóm nằm ở cùng một chỗ.
:::

Trên một đường thẳng của bản đồ, tỉ số $[\ce{H2O2}]/[\ce{I-}]$ cố định, nên $x$ cũng vậy. Các công thức pha năm 2019 có tỉ số từ 7 đến 26. Các hỗn hợp năm 2025 có nhiều hydrogen peroxide thì có tỉ số từ khoảng 9 đến 30, và trong một loạt là từ 4 đến 27. Đó là *cùng những tỉ số*. Không thể có ranh giới nào nằm giữa hai nhóm, vì chẳng có cái "giữa" nào cả. (Thanh thứ ba của năm 2025 có ít hydrogen peroxide, với tỉ số gần 1. Cũng định luật ấy khớp với nó.)

Hãy nói bằng số. Nếu năm 2019 đứng ở đầu thứ hai thì $x$ ít nhất phải là 9, chẳng hạn, với tỉ số 7, và $k_3/k_4$ nhỏ hơn 1. Nếu năm 2025 đứng ở đầu thứ nhất thì $x$ nhiều nhất là 1/9 với tỉ số 30, và $k_3/k_4$ lớn hơn 270. Một hằng số không thể là cả hai.

Vậy là lời giải thích êm đẹp đã chết, và nó chết vì một tấm bản đồ có hai trục. Cơ chế này có thể cho ra cả hai định luật, nhưng nó không cho *hai nhóm này* hai định luật ấy. Nhóm năm 2025 cũng thấy điều đó. Trong mọi lần chạy của họ, hydrogen peroxide được tính trọn vẹn, và họ viết rằng nó chỉ rút khỏi định luật khi có nhiều hơn hẳn mức mà mọi người từng dùng. Vậy thì giữa hai bài báo có gì *khác nhau*? Ta đến đó ngay bây giờ.

::: check chk:two-ends-of-one-law
1. @fig:clo-check-end cho thấy ba điểm trên đường cong của tốc độ. Mỗi điểm nằm ở đầu nào? Tại mỗi điểm, một nửa hydrogen peroxide làm gì với thời gian chờ?
2. Ở một cốc, khi bạn lấy hydrogen peroxide ít hơn năm lần thì thời gian chờ dài gấp 3 lần. $x$ là bao nhiêu, và bậc theo iodide là bao nhiêu?
3. Có người tìm thấy bậc 2 theo iodide và bậc 1 theo hydrogen peroxide, trong cùng một khoảng. @mech:clo-fork có thể đúng không?
:::

::: figure fig:clo-check-end {fig=p4-15-check-which-end width=1}
Cho câu hỏi 1. Tốc độ theo hydrogen peroxide trên các trục logarit, với ba hỗn hợp P, Q và R. Các con số do chúng tôi đặt ra.
:::
