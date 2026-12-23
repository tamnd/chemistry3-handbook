---
title: Tổng và hiệu
source: content/F3-measurement-and-statistics-for-chemists/06-combining/01-sums-and-differences.md
source_hash: a0ab907b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã từng trừ hai con số chưa chắc chắn. Trong bài thực hành của Chương 5, cân hiện 649 g cho cái ca có nước và 142 g cho cái ca không. Phần nước là hiệu, 507 g. Số hiện có bước 1 g để lại độ không đảm bảo đo chuẩn 0,29 g, theo @eq:val-step. Nó làm thế hai lần, mỗi số đọc một lần. Trong 507 g còn lại bao nhiêu?

Bạn có thể hi vọng hai điều chưa chắc triệt tiêu nhau, vì ta làm phép trừ. Cũng có thể. Nếu cả hai số đọc đều dư 0,2 g thì hiệu đúng. Nhưng nếu số thứ nhất dư 0,2 g và số thứ hai thiếu 0,2 g thì hiệu lệch 0,4 g. Mà bạn không biết chuyện nào đã xảy ra.

## Bốn ô {#sec:prp-four-boxes}

Hãy thu thế giới lại nhỏ hết mức. Có hai sai số, mỗi sai số bằng $+1$ hoặc $-1$, và sai số này không biết gì về sai số kia. Khi đó có bốn trường hợp với khả năng như nhau. @fig:prp-four-boxes vẽ đủ cả bốn.

::: figure fig:prp-four-boxes {fig=f3-06-four-boxes width=0.9}
Hai sai số không biết gì về nhau. (a) Trong tổng, ở hai ô chúng cộng dồn và ở hai ô chúng triệt tiêu. (b) Trong hiệu cũng vậy, nhưng ở các ô khác.
:::

Hãy xem tổng trước. Ở hai ô, hai sai số giúp nhau và tổng lệch 2. Ở hai ô kia chúng triệt tiêu và tổng lệch 0. Giờ đến hiệu. Lại có hai ô lệch 2 và hai ô lệch 0. Đó là những ô khác, nhưng số ô thì bằng nhau. Vậy dấu trừ không đem lại may mắn hơn dấu cộng.

Thường thì lệch bao xa? Như ở Chương 3, ta lấy căn của trung bình các bình phương. Các bình phương là 4, 4, 0 và 0, trung bình 2. Vậy sai số điển hình là $\sqrt{2} = 1{,}41$. Số này lớn hơn 1 và nhỏ hơn 2.

::: law law:prp-squares (Các bình phương cộng lại) {lean="none: một quy tắc cho độ không đảm bảo; bước đi từ các sai số riêng rẽ đến trung bình bình phương là der:prp-squares"}
Cho $x$ và $y$ có độ không đảm bảo đo chuẩn $u(x)$ và $u(y)$, với các nguyên nhân riêng rẽ. Khi đó tổng và hiệu có cùng độ không đảm bảo:
$$ u(x \pm y)^2 = u(x)^2 + u(y)^2. $$ {#eq:prp-squares}
:::

::: derivation der:prp-squares (Vì sao dấu không quan trọng) {lean="none: mệnh đề cho các số đọc được kiểm tra ở eq:sca-squares-add; đây vẫn là phép tính ấy với dấu trừ"}
1. Gọi $e_x$ và $e_y$ là sai số của hai đại lượng đầu vào. Sai số của tổng là $e_x + e_y$, và sai số của hiệu là $e_x - e_y$.
2. Bình phương lên:
$$ (e_x \pm e_y)^2 = e_x^2 + e_y^2 \pm 2\,e_x e_y. $$ {#eq:prp-cross}
3. Bây giờ lấy trung bình trên mọi chuyện đã có thể xảy ra. Hai số hạng đầu cho $u(x)^2$ và $u(y)^2$.
4. Tích $e_x e_y$ dương cũng thường như âm, vì hai sai số không biết gì về nhau. Trong bốn ô nó là $+1$, $-1$, $-1$, $+1$. Trung bình của nó bằng không.
5. Vậy số hạng cuối biến mất, và cùng với nó là chỗ duy nhất có dấu $\pm$.
:::

Ở Chương 3 ta đã có quy tắc này cho những số đọc phân tán, là @eq:sca-squares-add. Trong các bước trên, không bước nào hỏi sai số từ đâu ra. Nó có thể là độ phân tán của bàn tay, một vạch trên bình, hay một phỏng đoán về căn phòng. Chỉ có bước 4 đòi hỏi một điều: các nguyên nhân phải riêng rẽ. @sec:prp-shared bỏ điều kiện này đi rồi xem chuyện gì xảy ra.

Với nước trong ca, quy tắc cho $\sqrt{0{,}29^2 + 0{,}29^2} = 0{,}41$ g, vậy nước có $507{,}0 \pm 0{,}4$ g. Chưa đến 0,1 phần trăm, chẳng hại gì.

## Một góc vuông {#sec:prp-right-angle}

Bạn biết một chỗ khác mà các bình phương cũng cộng lại: hai cạnh ngắn của một tam giác vuông. Vậy hãy vẽ hai độ không đảm bảo thành hai cạnh, như trong @fig:prp-right-angle. Tất cả gộp lại là khoảng cách từ điểm đầu đến điểm cuối.

::: figure fig:prp-right-angle {fig=f3-06-right-angle width=1 interactive=right-angle}
Hai độ không đảm bảo 3 g và 4 g. (a) Nguyên nhân riêng rẽ: một góc vuông, và tất cả là 5 g. (b) Một nguyên nhân chung đẩy cả hai về cùng một phía: một đường thẳng, và tất cả là 7 g. (c) Một nguyên nhân chung đẩy chúng ngược nhau: tất cả là 1 g.
:::

Hình vẽ không chỉ là mẹo để nhớ. Nhìn vào là thấy ngay một cạnh nhỏ hầu như không làm cạnh dài thêm dài. Nó còn cho thấy hai trường hợp ta chưa gặp, khi góc mở ra thành đường thẳng hoặc gập lại. Ta sẽ trở lại với chúng.

## Vì sao một hiệu có thể vô dụng {#sec:prp-worthless}

Quy tắc nói về gam chứ không nói về phần trăm. Rắc rối ở đầu chương sinh ra từ đó. Số gam ở lại, còn thứ mang số gam ấy thì nhỏ đi.

::: example ex:prp-difference (Chỗ chênh của Rayleigh)
Nitơ từ không khí có trung bình 2,31017 g với $u = 0{,}00004$ g, và nitơ từ hợp chất có 2,29947 g với $u = 0{,}00049$ g. Ta biết hiệu của chúng rõ đến đâu?

*Tính bằng gam.* $\sqrt{0{,}00004^2 + 0{,}00049^2} = 0{,}00049$ g. Độ không đảm bảo thứ nhất không đáng kể.

*Tính bằng phần trăm.* Hiệu là 0,01070 g, vậy độ không đảm bảo là $0{,}00049/0{,}01070 = 4{,}6$ phần trăm.

Kết quả là $0{,}0107 \pm 0{,}0005$ g.
:::

@fig:prp-three-views-difference nhìn cùng công việc ấy từ ba phía.

::: figure fig:prp-three-views-difference {fig=f3-06-three-views-difference width=1}
Ba cách nhìn chỗ chênh. Bạn thấy hai lần cân khác nhau ở chữ số thứ ba. Các hạt trong cả hai quả cầu hầu hết là nitơ, và trong quả cầu thứ nhất cứ khoảng 85 hạt có một hạt argon. Các kí hiệu trừ hai khối lượng, và cộng bình phương của hai độ không đảm bảo. Các hạt không vẽ theo tỉ lệ.
:::

Một chỗ chênh chỉ biết đến 5 phần trăm thì có tồi không? Không hề, nếu bạn hỏi đúng câu. Nó lớn hơn độ không đảm bảo của nó 22 lần, nên không ai nghi ngờ được là nó có thật. Còn nếu bạn hỏi có *bao nhiêu* argon thì 5 phần trăm ấy sẽ ở lại trong câu trả lời. Ta sẽ tính số argon ở @sec:prp-argon.

Bạn có thể thấy trước tất cả chuyện này trước khi cân. Cho cả hai khối lượng biết đến 0,1 phần trăm. @fig:prp-difference-gets-worse cho thấy hiệu của chúng tốt đến đâu, khi khối lượng thứ hai tiến gần dần đến khối lượng thứ nhất.

::: figure fig:prp-difference-gets-worse {fig=f3-06-difference-gets-worse width=0.9}
Độ không đảm bảo của hiệu $x - y$, tính bằng phần trăm của hiệu, khi $x$ và $y$ mỗi số biết đến 0,1 phần trăm. Chừng nào $y$ còn nhỏ thì hiệu cũng tốt như $x$. Khi $y$ đến 99 phần trăm của $x$, độ không đảm bảo bằng một phần bảy của hiệu.
:::

Khi $y$ bằng nửa $x$, hiệu tốt đến 0,2 phần trăm. Ở 90 phần trăm của $x$ là 1,3 phần trăm, và ở 99 phần trăm là 14 phần trăm. Vậy trước khi lên kế hoạch đo, hãy nhìn công thức. Nếu nó trừ hai số gần bằng nhau, mọi chuyện được quyết định ở đó.

## Cái giá của viên kim cương {#sec:prp-diamond}

Người làm hoá học gặp chuyện này hết lần này đến lần khác, vì nhiệt của các phản ứng phần lớn được tìm ra như những hiệu. Đây là ví dụ nổi tiếng nhất. Kim cương và than chì đều là carbon. Trong kim cương có nhiều năng lượng hơn bao nhiêu?

Trong nhiệt lượng kế, than chì không biến thành kim cương, nên không ai đo thẳng được lượng nhiệt này. Nhưng cả hai đều cháy. Vì thế các nhà hoá học ở một phòng thí nghiệm quốc gia đốt lần lượt từng thứ trong một bình thép kín rồi đo nhiệt toả ra. Cả hai cho cùng một khí, $\ce{CO2}$. Nếu lúc đầu kim cương có nhiều năng lượng hơn thì nó phải toả nhiều nhiệt hơn (@fig:prp-diamond-levels).

::: figure fig:prp-diamond-levels {fig=f3-06-diamond-levels width=0.9}
Hai đường đi xuống carbon dioxide. (a) Nhiệt cháy, vẽ theo tỉ lệ. (b) Hai mức ở trên, phóng to 200 lần, với ± của các tác giả vẽ thành dải. Số liệu: [@prosen1944].
:::

::: example ex:prp-diamond (Kim cương trừ than chì)
Năm 1944, các giá trị tốt nhất khi đốt một mol carbon là như sau, tính bằng kilôjun của thời ấy [@prosen1944]:

| Carbon đem đốt | Nhiệt toả ra, kJ/mol | ±, kJ/mol | ±, phần trăm |
| ------------- | -------- | ------ | ------ |
| kim cương | 395,343 | 0,096 | 0,024 |
| than chì | 393,447 | 0,045 | 0,011 |

*Giá trị.* $395{,}343 - 393{,}447 = 1{,}896$ kJ/mol.

*Độ không đảm bảo.* Nếu hai số có nguyên nhân riêng rẽ thì nó là $\sqrt{0{,}096^2 + 0{,}045^2} = 0{,}106$ kJ/mol. Như thế là 5,6 phần trăm của kết quả.
:::

Hai lượng nhiệt tốt đến một hoặc hai phần mười nghìn, còn kết quả tốt đến một phần 18. Năng lượng ngăn cách hai dạng carbon là 1,9 kJ/mol, bằng nửa phần trăm nhiệt của ngọn lửa.

Có hai điều cần nói. Dấu ± trong bài báo này không phải là độ không đảm bảo đo chuẩn. Các tác giả ghi khoảng hai lần số ấy, và Chương 7 sẽ nói về chuyện này. Quy tắc bình phương không bận tâm, miễn là cả hai số dùng cùng một loại ±. Và chính các tác giả in ra 0,085 chứ không phải 0,106. Họ biết một điều về hai con số mà ta chưa dùng đến. Hãy nhớ lấy. Ta sẽ trở lại với viên kim cương.

## Đo chỗ chênh, đừng đo hai vật {#sec:prp-measure-the-gap}

Nếu kết quả của bạn là một hiệu như thế thì làm gì? Một cái cân tốt hơn thì giúp được, nhưng đó là cách tốn tiền. Cách khôn ngoan là làm cho dụng cụ nhìn thấy chính con số nhỏ.

- Rayleigh treo một quả cầu thứ hai cùng cỡ ở bên kia đòn cân (@fig:tru-dummy-globe). Thế là cân không phải mang hai sức nâng của không khí để rồi sau đó trừ đi. Nó chẳng bao giờ thấy chúng.
- Bạn muốn biết nước trong cốc đã ấm lên bao nhiêu. Dùng hai nhiệt kế thì bạn trừ hai số đọc có hai lỗi khác nhau. Dùng một nhiệt kế thì bạn trừ hai số đọc có cùng một lỗi.
- Bạn muốn biết hai thanh dài ngắn hơn nhau bao nhiêu. Đừng đo cả hai bằng thước. Hãy dựng chúng cạnh nhau, và đo bậc chênh giữa hai đầu (@fig:prp-step-between-rods).

::: figure fig:prp-step-between-rods {fig=f3-06-step-between-rods width=0.85}
Hai cách đi đến cùng một hiệu. (a) Hai thanh, mỗi thanh đọc đến nửa milimét bằng một cái thước dài: hiệu là $2{,}0 \pm 0{,}7$ mm. (b) Bậc chênh giữa chúng, đọc một lần: $2{,}0 \pm 0{,}5$ mm với chính cái thước ấy, và $2{,}00 \pm 0{,}02$ mm với một thước cặp, thứ không bao giờ kẹp vừa cả thanh. Các con số do chúng tôi đặt ra.
:::

Lần nào ý cũng vậy. Một con số lớn mà sau này bạn trừ đi thì đừng bao giờ để nó lọt vào số đọc.

::: check chk:sums-and-differences
1. Ba khối lượng có độ không đảm bảo 2, 2 và 1 mg. Độ không đảm bảo của tổng lớn bao nhiêu?
2. Một chai nước có ga nặng 526 g, và một giờ sau khi mở nắp nó nặng 523 g. Mỗi số hiện có $u = 0{,}3$ g. Bạn biết khối lượng khí đã bay đi rõ đến đâu?
3. Có người nói: "Tôi trừ cái bình rỗng, nên độ không đảm bảo của nó cũng được trừ đi." Bạn trả lời thế nào, với bốn ô?
4. Bạn biết hai con số, mỗi số đến 1 phần trăm, và số thứ hai bằng 80 phần trăm số thứ nhất. Hiệu tốt đến đâu?
:::
