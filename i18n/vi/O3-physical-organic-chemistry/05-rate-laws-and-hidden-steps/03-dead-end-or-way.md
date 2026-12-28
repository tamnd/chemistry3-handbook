---
title: Ngõ cụt hay đường đi?
source: content/O3-physical-organic-chemistry/05-rate-laws-and-hidden-steps/03-dead-end-or-way.md
source_hash: 72858358
translator: agent:vi-2026-12
reviewed_by: ""
---

Giả sử đường cong có chỗ cong thật, và A với B có làm thành một cặp thật. "Vậy phản ứng đi qua cái cặp ấy." Điều này không suy ra được, thế mà rất nhiều người đã viết như thế.

::: figure fig:hid-way-and-dead-end {fig=o3-05-way-and-dead-end width=1}
Hai mô hình. Trong mô hình A, cái cặp là một nhà ga trên đường đến sản phẩm. Trong mô hình B, cái cặp là một bãi đỗ xe: ai đứng ở đó thì phải quay ra rồi mới đi tiếp được.
:::

Trong cả hai mô hình của @fig:hid-way-and-dead-end, một cặp gồm A và B được tạo thành nhanh và rời ra nhanh. Trong mô hình A, cái cặp biến thành P. Trong mô hình B, nó không làm gì cả. Sản phẩm đến từ một A tự do gặp một B tự do, trong một giai đoạn, với hằng số $k_2$. Mô hình B có phương trình tốc độ nào? Hãy đoán trước khi đọc tiếp: nó có cong không?

## Vẫn đường cong ấy, hai lần {#sec:hid-same-curve}

::: derivation der:hid-dead-end-same-bend (Một ngõ cụt cũng cho chính chỗ cong ấy) {lean="none: một cân bằng và một phép chia, mọi bước đều có trên trang này"}
*Một.* Chỉ A tự do phản ứng, nên tốc độ là $r = k_2[\ce{A}][\ce{B}]$. Ở đây $[\ce{A}]$ là A tự do, không phải toàn bộ A.

*Hai.* Cân bằng nhanh cho biết số cặp, $[\ce{X}] = K[\ce{A}][\ce{B}]$. Toàn bộ A là $c = [\ce{A}] + [\ce{X}] = [\ce{A}](1 + K[\ce{B}])$.

*Ba.* Vậy phần A tự do là $[\ce{A}] = c/(1 + K[\ce{B}])$. Hãy đặt nó vào bước thứ nhất rồi chia cho $c$:
$$ k_\mathrm{obs} = \frac{k_2[\mathrm{B}]}{1 + K[\mathrm{B}]}. $$ {#eq:hid-dead-end}

*Bốn.* Hãy so phương trình này với @eq:hid-bend. Viết $k$ thay cho $k_2/K$, và hai phương trình giống hệt nhau, từng chữ một.
:::

Vì sao tốc độ của mô hình B thôi không tăng nữa? Thêm B thì giúp từng A tự do, nhưng cũng lấy bớt A tự do đi. Cuối cùng hai tác dụng triệt tiêu nhau. Đường cong này đến từ một câu chuyện khác mà vẫn có hình dáng ấy.

::: figure fig:hid-same-bend-twice {fig=o3-05-same-bend-twice width=1}
Mô hình. Phương trình của mô hình A với $k$ = 2,0 mỗi giây, và phương trình của mô hình B với $k_2$ = 40 L/(mol s), cả hai có $K$ = 20 L/mol. Các nét đứt của B nằm trên đường của A ở mọi nồng độ.
:::

Không lần chạy nào thuộc loại này tách được hai mô hình, dù nó tốt đến đâu. Nếu sai số của bạn chỉ là một phần nghìn, bạn chỉ biết chắc hơn rằng cả hai đều khớp. Đây là ý của Chương 1 ở dạng sắc nhất: phương trình tốc độ cho bạn biết trên ngọn đèo cao nhất có những gì, và mỗi thứ có bao nhiêu. Trong cả hai mô hình, ở đó có một A và một B. Một cặp trong thung lũng, và một A tự do cùng một B tự do, có thành phần như nhau.

Các con số thì không có cùng ý nghĩa. Trong mô hình A, trần là tốc độ của cái cặp. Trong mô hình B, cái cặp chẳng có tốc độ nào cả, và trần là $k_2/K$. Trong cả hai, điểm nửa là $1/K$. Vậy nếu có một cặp thì chỗ cong cho bạn biết ở nồng độ nào một nửa A nằm trong cặp. Nó không cho bạn biết cái cặp làm gì.

Mà cũng có thể chẳng có cặp nào. Giả sử A mở ra chậm thành một cation, và cation ấy có thể về nhà trước khi B bắt được nó. Khi ấy $k_\mathrm{obs} = k_1k_2[\ce{B}]/(k_{-1} + k_2[\ce{B}])$, và đường cong này cũng có dạng ấy. Ở đây không có gì đầy cả. Trần là $k_1$, tốc độ A tự mở ra. Vậy trước hết hãy hỏi xem bạn có thấy được cái cặp không, qua một màu hay một dải phổ, hoặc xem A có biến đổi chậm khi không có B không.

## Vài mili giây đầu tiên {#sec:hid-first-moments}

Hai mô hình khác nhau ở đâu? Hãy hỏi mỗi mô hình dự đoán điều gì *trước khi* cân bằng kịp hình thành. Vào lúc vừa trộn, toàn bộ A còn tự do, và chưa có cặp nào.

- Trong mô hình A, không có cặp thì không có sản phẩm. Sản phẩm bắt đầu muộn.
- Trong mô hình B, toàn bộ A tự do, và chính A tự do mới phản ứng. Sản phẩm bắt đầu với tốc độ cao nhất, rồi chậm lại trong lúc các cặp hình thành.

::: figure fig:hid-first-milliseconds {fig=o3-05-first-milliseconds-differ width=1}
Mô hình. Lượng sản phẩm trong 20 mili giây đầu tiên, với 0,050 mol/L B. Về sau cả hai đường có cùng độ dốc. A đến từ phía dưới, còn B đến từ phía trên.
:::

Trong @fig:hid-first-milliseconds, cái cặp được tạo thành với 2000 L/(mol s) và rời ra với 100 mỗi giây. Với 0,050 mol/L B, cân bằng đạt được với hằng số tốc độ $2000 \times 0{,}050 + 100 = 200$ mỗi giây, tức là theo từng nhịp 5 mili giây. Sau đó cả hai mô hình làm ra sản phẩm với 1,0 mỗi giây. Nhưng A đã mất 5 mili giây, còn B đã lợi được 5 mili giây. Hai điểm xuất phát cách nhau 10 mili giây, và đó là thời gian sống trung bình của một cặp, 1/100 giây. Sau 20 mili giây, 1,5 % của A đã thành sản phẩm trong mô hình này, và 2,5 % trong mô hình kia. Bây giờ bạn có hai con số trái nhau, và một thí nghiệm có thể loại đi một trong hai.

::: figure fig:hid-stopped-flow-machine {fig=o3-05-stopped-flow-machine width=1 interactive=stopped-flow-by-time}
Một cái máy dành cho những mili giây đầu tiên, vẽ phác. Hai ống tiêm đẩy hai chất lỏng qua một bộ trộn. Hỗn hợp bị chặn lại, và một chùm sáng theo dõi nó.
:::

Bạn không làm được việc này với một cái bình và một đồng hồ bấm giây. Chỉ rót thôi đã mất một giây, và đến lúc ấy thì mọi chuyện đã xong. Cái máy trong @fig:hid-stopped-flow-machine trộn trong khoảng một phần nghìn giây (@def:jum-stopped-flow). Dù vậy, lúc đầu nó vẫn có một khoảng thời gian mù (@def:jum-dead-time). Và đồng hồ của nó có sai số. Nếu một cặp sống ngắn hơn sai số ấy thì hai mô hình lại trông như nhau. Khi ấy bạn làm cho cái cặp sống lâu hơn, bằng cách để lạnh. Tập P4, Chương 13 kể cái máy ấy chạy thế nào và ai đã nghĩ ra nó.

## Những cách hỏi khác {#sec:hid-other-ways}

Vài mili giây đầu tiên là câu hỏi gọn gàng nhất, nhưng không phải là câu hỏi duy nhất.

**Nhìn chính cái cặp.** Nếu cái cặp có màu riêng, hãy đo xem màu nhạt đi nhanh thế nào và sản phẩm tăng nhanh thế nào. Cách này giúp được ít hơn ta tưởng. Khi cân bằng nhanh, cả hai mô hình đều để màu nhạt đi cùng tốc độ với toàn bộ A. Màu cho bạn biết *rằng* có một cặp và có bao nhiêu, và đó là một phép thử tốt cho $K$. Nó không cho bạn biết đường đi.

**Làm đổi cái cặp mà không đổi ngọn đèo.** Gắn vào A một nhóm làm cho cái cặp chặt hơn nhờ liên kết hydrogen ở một góc xa. Trong mô hình B, cặp chặt hơn thì chỉ làm mất tốc độ. Trong mô hình A, nó có thể làm mất hay làm tăng, tuỳ ngọn đèo cảm thấy điều gì. Đó là một phép thử trên cả một họ phân tử, và nó cần tất cả sự cẩn thận của Chương 7.

**Bắt lấy cái cặp.** Nếu một chất thứ ba biến cái cặp thành một thứ mới, và sản phẩm cũ bớt đi đúng chừng ấy, thì cái cặp đã có mặt. Trong mô hình B, điều này cũng đúng, vì các cặp và A tự do cùng chung một bể. Bạn thấy câu hỏi này lì lợm đến đâu.

| Bạn nhìn vào đâu | Mô hình A dự đoán | Mô hình B dự đoán | Tách được không? |
| --- | --- | --- | --- |
| $k_\mathrm{obs}$ theo B | một chỗ cong | chính chỗ cong ấy | không |
| màu của cái cặp | nhạt đi cùng với A | nhạt đi cùng với A | không |
| sản phẩm trong vài mili giây đầu | bắt đầu muộn | bắt đầu sớm | có |
| lúc đầu, toàn bộ A đã ở trong cặp | tốc độ cao nhất ngay lập tức | lúc đầu gần như không có gì | có |

Dòng cuối lật ngược câu hỏi. Làm sao bạn xuất phát được từ các cặp? Bạn có thể trộn A với B trong những điều kiện mà cái cặp hình thành được còn ngọn đèo thì quá cao, chẳng hạn khi lạnh. Rồi bạn đổi điều kiện thật đột ngột. Trong mô hình B, chuyện gì xảy ra? Cái cặp trước hết phải rời ra.

Và nếu không mô hình nào khớp? Cả hai có thể cùng đúng. Trong một cái bình có thể có một loại cặp quay đúng hướng và một loại khác nằm ngược chiều. Khi ấy một phần A chờ trong bãi đỗ xe, còn phần kia thì đi đường.

::: check chk:dead-end-or-way
1. Một phép khớp cho $K$ = 50 L/mol và trần 0,30 mỗi giây. Trong mô hình A, $k$ bằng bao nhiêu? Trong mô hình B, $k_2$ bằng bao nhiêu?
2. @fig:hid-check-dead-end có ba tấm bản đồ. Ở những bản đồ nào X nằm trên đường đi? Ở những bản đồ nào $k_\mathrm{obs}$ cong theo B? Mọi cân bằng đều nhanh.
3. Các cặp của một mô hình rời ra với 5000 mỗi giây. Điểm xuất phát của mô hình A và của mô hình B cách nhau bao xa? Bạn có thấy được không, nếu đồng hồ của bạn đúng đến nửa mili giây?
4. Hãy viết nốt câu này: "Chỗ cong loại bỏ khả năng A và B phản ứng trong một giai đoạn, và ______".
:::

::: figure fig:hid-check-dead-end {fig=o3-05-check-dead-end width=1}
Dành cho câu tự kiểm tra 2. Ba tấm bản đồ với một chất ẩn X. Mũi tên hai chiều là một cân bằng nhanh.
:::
