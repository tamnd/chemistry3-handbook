---
title: Bạn đã tính những gì?
source: content/T3-green-chemistry/03-counting-atoms/04-what-did-you-count.md
source_hash: b9f357d1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy, một ngày, một sản phẩm. Ba người trung thực bước ra cổng, và mỗi người nói cho bạn một E. Các con số là 1,2; 2,6 và 27,6. Không ai nói dối.

## Một ngày, bốn con số {#sec:cta-one-day}

Mỗi người đã tính những gì? Đó là câu đầu tiên phải hỏi khi bạn nghe một E. Đây là ngày hôm ấy.

::: example ex:cta-one-batch (Một mẻ, tính bốn cách)
Để được một kilôgam sản phẩm, một nhà máy tự nghĩ ra lấy 2,2 kg chất phản ứng, 14 kg dung môi và 25 kg nước. Cuối cùng, 90 phần trăm dung môi được cất ra, hứng lại và dùng lần nữa. Hãy tìm E theo bốn cách.

*Cách 1, không tính dung môi cũng không tính nước.* Chất thải là $2{,}2 - 1 = 1{,}2$ kg, và $E = 1{,}2$.

*Cách 2, có tính dung môi bị mất.* Một phần mười của 14 kg không trở lại, tức là 1,4 kg. Vậy $E = 1{,}2 + 1{,}4 = 2{,}6$.

*Cách 3, tính cả nước.* $E = 1{,}2 + 1{,}4 + 25 = 27{,}6$.

*Cách 4, tính toàn bộ dung môi và toàn bộ nước, như thể không gì trở lại.* $E = 1{,}2 + 14 + 25 = 40{,}2$.

*Nhìn lại.* Giữa con số đầu và con số cuối là hơn 33 lần. Không phản ứng nào thay đổi, không gam nào được tiết kiệm. Chỉ có đường ranh giới được vẽ ở chỗ khác.
:::

::: figure fig:cta-four-numbers {fig=t3-03-one-day-four-numbers width=1}
Mẻ của ví dụ, tính bốn cách. Các chất phản ứng là phần nhỏ ở bên trái. Hễ tính đến nước thì nước là gần như tất cả.
:::

Sheldon đặt tên cho hai đầu của danh sách này. E *đơn giản* bỏ dung môi và nước ra ngoài. E *đầy đủ* lấy toàn bộ cả hai và không cho gì trở lại. Sự thật của một nhà máy thật nằm giữa hai đầu ấy [@sheldon2018].

::: figure fig:cta-line-around {fig=t3-03-line-around-the-batch width=1}
Cùng một cái hộp với ba đường chấm. Ai nói E thì phải nói mình đang dùng đường nào.
:::

Vì sao lại có người bỏ nước ra ngoài? Trong nhiều quy trình, nước nhiều đến mức che lấp mọi thứ còn lại. Nếu trong 2,2 kg chất phản ứng nhà máy bớt được một kilôgam thì E của Cách 3 giảm từ 27,6 xuống 26,6, và không ai nhận ra. Nhưng "bỏ ra ngoài" cũng có giá của nó. Nước bẩn phải được làm sạch, và Chương 6 cho thấy đun cho nó bay hơi tốn bao nhiêu. Vì vậy thói quen tốt là đưa ra *hai* con số, và viết mấy chữ bên cạnh chúng.

::: figure fig:cta-draw-line {fig=t3-03-cta-draw-your-own-line width=1 interactive=cta-draw-your-own-line}
Hãy tự vẽ đường của bạn. Có ba con trượt: phần dung môi trở lại, và hai công tắc, một cho câu hỏi có tính dung môi không, một cho câu hỏi có tính nước không. Trong sách là mẻ có 90 phần trăm trở lại, với cả hai công tắc đều bật.
:::

## Cái gì làm đầy thùng rác của thuốc {#sec:cta-fills-the-bin}

Nhớ điều ấy rồi, hãy nhìn vào thùng rác của bậc trên cùng.

::: figure fig:cta-in-the-bin {fig=t3-03-what-is-in-the-bin width=1}
Một quy trình làm thuốc ném đi những gì, có tính cả dung môi và nước. Hơn bốn phần năm chưa bao giờ có cơ hội thành sản phẩm.
:::

Trong một cuộc khảo sát các hãng thuốc, 58 phần trăm chất thải là dung môi, 28 phần trăm là nước và 8 phần trăm là nguyên liệu [@sheldon2018]. Phần còn lại thuộc nhiều loại. Mọi suy nghĩ về nguyên tử của @sec:cta-share chỉ làm việc trên 8 phần trăm ấy. Điều đó không làm nó thành vô ích, vì con đường ngắn hơn, ít bước hơn, thì cũng cần ít dung môi hơn. Nhưng nếu bạn chỉ hỏi về mức tiết kiệm nguyên tử thì bạn còn chưa nhìn đến đống lớn. Chương 4 bắt đầu từ đây.

## Mặt kia của đồng xu {#sec:cta-pmi}

Một nhóm các hãng thuốc thích hỏi từ phía bên kia. Họ không hỏi cái gì vào thùng rác. Họ hỏi cái gì đi qua cổng.

::: definition def:cta-pmi (Cường độ khối lượng quy trình) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Cường độ khối lượng quy trình** (tiếng Anh: process mass intensity, viết tắt PMI) là khối lượng của mọi thứ đi vào một quy trình, chia cho khối lượng sản phẩm:
$$ \mathrm{PMI} = \frac{m_\text{tất cả vào}}{m_\mathrm{P}}. $$ {#eq:cta-pmi}
Chất phản ứng, dung môi, nước và các chất phụ trợ đều được tính. Nếu bỏ ra thứ gì thì phải nói.
:::

Bạn thấy ngay hai con số đi với nhau thế nào.

::: theorem thm:cta-pmi-is-e-plus-one (PMI là E cộng một) {lean="none: cân bằng vật chất chia cho khối lượng sản phẩm"}
Nếu E và PMI tính cùng những thứ như nhau thì
$$ \mathrm{PMI} = E + 1. $$ {#eq:cta-pmi-e}
:::

*Vì sao.* Mọi thứ đi vào là sản phẩm hoặc là chất thải. Hãy chia cân bằng vật chất $m_\text{tất cả vào} = m_\mathrm{P} + m_\text{thải}$ cho $m_\mathrm{P}$. Số hạng thứ nhất cho 1, số hạng thứ hai cho E.

Điều kiện mới là nửa quan trọng của câu ấy. Với mẻ của ví dụ, tính toàn bộ dung môi và toàn bộ nước, PMI là $2{,}2 + 14 + 25 = 41{,}2$, và E của Cách 4 là 40,2. Thế là khớp. Nếu tính toàn bộ dung môi nhưng không tính nước thì PMI là 16,2. Nếu có người lấy 16,2 này và E của Cách 2, người ấy tìm được $2{,}6 + 1 = 3{,}6$, và lấy làm lạ. Hai con số có những chữ khác nhau đứng bên cạnh, nên chẳng có gì phải khớp cả.

Bạn nên dùng con số nào? Chúng chứa cùng một thông tin. E tiến về 0 khi quy trình trở nên hoàn hảo, nên nó cho bạn cảm thấy còn bao xa. PMI thì dễ tìm, vì một hãng biết mình mua gì. Sheldon gọi chúng là hai mặt của cùng một đồng xu [@sheldon2018].

::: figure fig:cta-check-counted {fig=t3-03-check-what-was-counted width=1}
Ba câu lấy từ những báo cáo tự nghĩ ra. Câu nào cũng thiếu vài chữ.
:::

::: check chk:cta-counted (Tự kiểm tra)
1. Trong từng câu của @fig:cta-check-counted thiếu những chữ nào?
2. Báo cáo 1 và báo cáo 3 nói về cùng một nhà máy. Cả hai có thể đều đúng không?
3. Nhà máy của @ex:cta-one-batch thu lại 95 phần trăm dung môi chứ không phải 90. Hãy tìm E mới theo bốn cách. Hai cách nào không thay đổi, và điều đó nói với bạn điều gì?
:::
