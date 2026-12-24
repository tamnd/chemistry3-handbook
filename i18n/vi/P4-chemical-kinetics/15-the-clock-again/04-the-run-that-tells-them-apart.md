---
title: Lần chạy phân định hai câu chuyện
source: content/P4-chemical-kinetics/15-the-clock-again/04-the-run-that-tells-them-apart.md
source_hash: 48def473
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có hai câu chuyện và một buổi chiều. Bạn pha những cốc nào?

Phần lớn mọi người sẽ pha một cốc, nhìn, rồi pha thêm một cốc nữa theo ý nảy ra trong đầu. Đó là đi dạo mà không có bản đồ. Bạn làm được hay hơn thế, vì *trước* khi rót, bạn có thể tính xem mỗi câu chuyện dự báo gì cho mỗi hỗn hợp. Rồi bạn chọn hỗn hợp mà ở đó hai dự báo cách xa nhau nhất.

## Khoảng cách nằm ở đâu? {#sec:clo-gap}

Ta vặn núm nào đây? Vitamin C thì vô ích: trong cả hai câu chuyện, thời gian chờ tăng theo nó như nhau. Iodide thì khá hơn, với hệ số 2 bên này và hệ số 4 bên kia. Hydrogen peroxide là tốt nhất. Có một câu chuyện hoàn toàn không để ý đến nó.

Và vặn đến đâu? Ta thay đổi càng nhiều, khoảng cách càng rộng.

::: figure fig:clo-gap-graph {fig=p4-15-gap-between-forecasts width=1}
Thời gian chờ theo hydrogen peroxide trong hai câu chuyện, tính bằng bội số của thời gian chờ với 3,0 mL. Các dải cho thấy độ phân tán 10 phần trăm. Với một nửa hydrogen peroxide, hai dải đã rời nhau. Với lượng ít hơn năm lần, chúng cách nhau rất xa.
:::

Với một nửa hydrogen peroxide, hai dự báo là 1 và 2, và độ phân tán 10 phần trăm vẫn để lại chỗ trống giữa chúng. Với lượng ít hơn năm lần, chúng là 1 và 5,2. Với lượng ít hơn mười lần, chúng là 1 và 10,9. Vậy sao không lấy ít hơn một trăm lần? Khi đó câu chuyện thứ hai phải chờ hơn bốn giờ. Tinh bột lắng xuống, nhiệt độ trong phòng thay đổi, và không khí tác động đến vitamin C. Thậm chí hydrogen peroxide không còn đủ để dùng hết vitamin C, nên cốc sẽ không bao giờ xanh lam. *Khoảng cách dài chẳng đáng gì nếu thí nghiệm chết dọc đường.* Ít hơn năm lần là một mức vừa phải. Cốc chậm mất mười lăm phút.

Còn nhiều hydrogen peroxide hơn, thay vì ít hơn, thì sao? Chai có 3 phần trăm, và không ai dùng loại đặc hơn. Ta đã ở mức cao nhất rồi.

## Khoảng cách trên độ phân tán {#sec:clo-gap-over-scatter}

Làm sao nói bằng một con số rằng một kế hoạch tốt đến đâu? Riêng khoảng cách không nói được, riêng độ phân tán cũng không. Bạn cần cả hai. Khi có người thì thầm, điều quan trọng là ngoài phố ồn đến mức nào.

::: definition def:clo-gap-over-scatter (Khoảng cách trên độ phân tán) {lean="none: một định nghĩa có một công thức"}
Hai câu chuyện dự báo hai tỉ số thời gian khác nhau theo hệ số $F$. Mỗi thời gian phân tán theo tỉ lệ $s$, và bạn đo $N$ cặp cốc. Khoảng cách trên độ phân tán của kế hoạch là
$$ g = \frac{\ln F}{s\,\sqrt{2/N}}. $$ {#eq:clo-gap}
Trên gạch phân số là khoảng cách giữa hai câu chuyện. Ở dưới là sai số chuẩn của trung bình của $N$ logarit của tỉ số, với số 2 dành cho hai cốc của mỗi cặp.
:::

Vì sao lại dùng logarit? Một thời gian phân tán 10 phần trăm thì cứ phân tán như thế, dù nó dài hay ngắn. Trên thang logarit, các thanh sai số dài bằng nhau (@law:hon-weight-of-a-log ở Chương 3).

$g$ phải lớn bao nhiêu? Hãy đặt mỗi câu chuyện ở một đầu của một con đường dài $g$. Kết quả của bạn rơi đâu đó trên con đường này, hoặc gần hai đầu của nó. Nếu nó cách một câu chuyện hơn hai sai số chuẩn, bạn bỏ câu chuyện ấy. Với $g$ = 2, kết quả có thể nằm ngay giữa, cách mỗi bên một nấc, và bạn chẳng biết thêm gì. Với $g$ = 4 trở lên thì không có chỗ nào như vậy: *kết quả rơi ở đâu thì ít nhất một câu chuyện cũng phải ra đi*. Vì vậy ta đòi 4.

Điều này coi độ phân tán là đã biết, từ một bản ghi trước đó. Nếu bạn chỉ biết nó từ bốn cặp, hai sai số chuẩn là không đủ, và hệ số là 3,18 (Student, trong F3). Khi đó hãy đòi $g$ từ 6,4 trở lên, tức là hai lần 3,18.

::: example ex:clo-gap (Một cặp hay nhiều cặp?)
Bản ghi của ta nói rằng một thời gian phân tán 5 phần trăm. Ta cần bao nhiêu cặp cho một khoảng cách gấp 5 lần, và bao nhiêu cặp cho một khoảng cách 10 phần trăm?

*Gấp 5 lần.* $\ln 5$ = 1,61. Với một cặp, $g = 1{,}61/(0{,}05 \times 1{,}414)$ = 23. Một cặp là đủ, và ngay cả khi độ phân tán là 20 phần trăm thì vẫn đủ, vì lúc ấy $g$ là 5,7.

*Khoảng cách 10 phần trăm.* $\ln 1{,}1$ = 0,0953. Với một cặp, $g$ là 1,3, và con số ấy không phân định được gì. Giải @eq:clo-gap để tìm $N$:
$$ N = 2\left(\frac{4s}{\ln F}\right)^2 = 2\left(\frac{\qty{0.20}{}}{\qty{0.0953}{}}\right)^2 = \qty{8.8}{}, $$
vậy là chín cặp. Với độ phân tán 10 phần trăm thì phải 36 cặp.

*Bài học.* Tìm được chỗ tốt hơn để nhìn thì đáng giá hơn lòng kiên nhẫn. Đi từ khoảng cách 10 phần trăm đến khoảng cách gấp 5 lần, bạn bớt được tám trong chín cặp, mà không cần chiếc đồng hồ bấm giờ nào tốt hơn.
:::

::: figure fig:clo-pairs {fig=p4-15-one-pair-or-many width=1}
Một khoảng cách cần bao nhiêu cặp để có $g$ = 4, với ba độ phân tán. Dưới một cặp thì bạn yên tâm. Khoảng cách hẹp đi một nửa thì cần số cặp gấp bốn.
:::

Một lời nhắc. Căn bậc hai có tác dụng với những phân tán lúc lên lúc xuống. Nó không làm được gì với một sai lầm nằm trong mọi cốc của bạn, chẳng hạn nước oxy già đã yếu đi. Một trăm cặp thì mắc cùng sai lầm ấy một trăm lần.

::: figure fig:clo-plan {fig=p4-15-plan-the-run width=1 interactive=plan-the-run}
Hãy tự lập kế hoạch cho lần chạy. Bạn chọn cốc thứ hai có ít hydrogen peroxide hơn bao nhiêu lần, độ phân tán của một thời gian, và số cặp. Bạn thấy hai dự báo cùng thanh sai số của chúng, và con số $g$.
:::

## Chỉ thay đổi một điều {#sec:clo-change-one}

Bây giờ đến các cốc. Mỗi cặp có một cốc đặc và một cốc loãng. Chúng phải giống nhau về mọi thứ, trừ hydrogen peroxide, và muốn "giống nhau" thì phải bỏ công.

::: figure fig:clo-change-one {fig=p4-15-change-one-thing width=1}
Hai hàng cốc. Mọi thứ phải giống nhau đều lấy từ cùng một lọ. Phần hydrogen peroxide bớt đi được bù bằng nước, nên cốc nào cũng có 15 mL.
:::

Hãy nghĩ đến cốc có vitamin C và iodine. Trong P2, bạn đong ba chất lỏng vào từng cốc, và lần nào ống tiêm cũng lệch một chút. Đây là một mẹo không tốn gì: trộn chúng *một lần*, trong một lọ, rồi rót cả tám cốc từ lọ ấy. Nếu trong lọ hơi thừa vitamin C thì cả hai hàng đều thừa, theo cùng một hệ số. Nó biến mất khỏi tỉ số. Nước oxy già loãng cũng chỉ pha một lần, loãng hơn loại đặc năm lần, rồi mỗi cốc nhận 3,0 mL loại này hoặc loại kia. Bạn không bao giờ phải đong 0,6 mL bằng một ống tiêm chỉ đọc được đến 0,1.

Bạn có thấy ta đang làm gì không? Ta không xoá các sai số. Ta đặt chúng vào chỗ mà chúng triệt tiêu nhau.

Và vì sao lại đi theo cặp? Hai cốc của một cặp đứng cạnh nhau và bắt đầu cùng một giây. Nếu phòng ấm lên, cả hai đều chịu như nhau. Trong cả hai câu chuyện, các thời gian ngắn lại theo cùng một hệ số, còn tỉ số thì đứng yên. Bạn không cần biết năng lượng hoạt hoá.

## Còn điều gì khác có thể làm nó xê dịch? {#sec:clo-what-else}

::: figure fig:clo-what-else {fig=p4-15-what-else-could-move-it width=1}
Ba điều có thể tạo ra một tỉ số ở nơi không có, hoặc che mất một tỉ số có thật. Với mỗi điều đều có một cách đối phó đơn giản.
:::

- *Hơi ấm.* Nếu các cốc đặc đứng ngoài nắng còn các cốc loãng đứng trong bóng râm, chỉ riêng 5 °C đã tạo ra hệ số 1,5. Vậy hãy để chúng đứng theo cặp, và đổi chỗ từ cặp này sang cặp khác.
- *Nước oxy già cũ.* Nếu chai chỉ còn một nửa độ mạnh thì cả hai hàng đều còn một nửa. Cốc loãng vẫn có ít hơn cốc đặc năm lần, và trong câu chuyện thứ hai, tỉ số vẫn nói 5. Nhưng nếu bạn lấy hai chai *khác nhau* thì bạn mất điều này.
- *Đôi mắt của bạn.* Bạn biết mình mong thấy gì. Đoạn phim thì không mong gì cả. Hãy xem lại đoạn phim cùng một người bạn không biết cốc nào là cốc nào.

Điều gì không triệt tiêu được thì phải ghi lại. Nó đi vào bản báo cáo.

## Quy tắc có trước lần chạy {#sec:clo-rule}

Còn một việc nữa, và đó là việc khó nhất. *Trước* khi pha, hãy viết ra bạn sẽ kết luận gì từ mỗi kết quả. Xong việc rồi thì ai cũng tìm được lí do để hài lòng.

::: algorithm alg:clo-verdict (Một kết luận có con số)
1. Lấy logarit của tỉ số ở mỗi cặp. Tính trung bình và sai số chuẩn $u$ của nó.
2. Lập khoảng tin cậy 95 phần trăm: trung bình, cộng và trừ $t$ lần $u$. Với bốn cặp, $t$ = 3,18. Đổi hai đầu mút trở lại thành tỉ số.
3. Đặt khoảng ấy bên cạnh hai dự báo.
   - Chỉ câu chuyện thứ nhất nằm trong đó: câu chuyện thứ hai đã chết với những cốc này. Câu chuyện thứ nhất đã qua một phép thử.
   - Chỉ câu chuyện thứ hai nằm trong đó: câu chuyện thứ nhất đã chết, và câu chuyện thứ hai đã qua.
   - Không câu chuyện nào nằm trong đó: cả hai định luật đơn giản đã chết. Hãy tính $x$ bằng @eq:clo-ratio và thử định luật đầy đủ bằng một hàng thứ ba.
   - Cả hai nằm trong đó: lần chạy không phân định được. Hãy nói ra như vậy, và lập một kế hoạch tốt hơn.
4. Viết kết luận trong một câu, kèm khoảng tin cậy, số cặp và những hỗn hợp mà nó áp dụng.
:::

::: figure fig:clo-verdict {fig=p4-15-verdict-with-a-number width=1}
Bốn cặp, trung bình và khoảng tin cậy của chúng, trên thang logarit của tỉ số. Các vạch là dự báo của hai câu chuyện. Bốn điểm do chúng tôi đặt ra.
:::

Hãy làm thử với các điểm đặt ra trong @fig:clo-verdict. Các tỉ số là 6,15; 5,19; 5,08 và 4,89. Trung bình của các logarit là 1,669, tức là tỉ số 5,31. Các logarit phân tán 0,101, nên $u$ = 0,051, và khoảng tin cậy đi từ 4,5 đến 6,2. Câu chuyện thứ nhất dự báo 1. Nó đã chết. Câu chuyện thứ hai dự báo 5,2. Nó đã qua.

Hãy nói thêm, nếu bạn nói được. Đầu dưới của khoảng là 4,5, và từ đó @eq:clo-ratio cho $x$ = 0,14. Công thức ấy bỏ qua phần hydrogen peroxide đã dùng mất. Chúng tôi tính cả phần này bằng một chương trình nhỏ: khi ấy $R$ là 5,2 với $x$ = 0 và 4,5 với $x$ = 0,20. Vậy trong cốc đặc, *cứ năm $\ce{HOI}$ đi tới thì nhiều nhất một quay về*, nếu ngã rẽ là danh sách đúng. Bạn có một con số về một thứ mà chưa con mắt nào thấy, và nó lấy ra từ một chiếc cốc.

Còn câu cho bản báo cáo là: "Chúng tôi đã pha bốn cặp ở 22 °C, với 176 và 35 mmol/L hydrogen peroxide và 6,4 mmol/L nguyên tử iodine. Hydrogen peroxide ít hơn năm lần làm thời gian chờ dài gấp 5,3 lần (95 phần trăm: 4,5 đến 6,2). Với những cốc này, kết quả loại bỏ một định luật không có hydrogen peroxide. Nó phù hợp với bậc một."

::: check chk:the-run-that-tells-them-apart
1. @fig:clo-check-plan cho thấy ba kế hoạch cho một buổi chiều. Kế hoạch nào phân định được, và các kế hoạch kia hỏng ở đâu?
2. Độ phân tán của bạn là 20 phần trăm, và hydrogen peroxide ít hơn năm lần. $g$ lớn bao nhiêu với một cặp và với bốn cặp?
3. Có người đo hai cặp, tìm được khoảng tin cậy từ 0,9 đến 5,9, và viết: "Kết quả khớp với định luật năm 2025." Bạn nói gì?
:::

::: figure fig:clo-check-plan {fig=p4-15-check-plan width=1}
Cho câu hỏi 1. Ba kế hoạch cho cùng một buổi chiều, với độ phân tán 10 phần trăm ở mỗi thời gian.
:::
