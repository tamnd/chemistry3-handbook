---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/11-graphs/exercises.md
source_hash: a3e405ab
translator: agent:vi-2026-12
reviewed_by: ""
---

Không bài nào cần mở máy tính, một cây bút chì là đủ cho tất cả. Nguyên tử đếm từ 1, theo thứ tự các chữ cái. "Nguyên tử" ở đây không kể hydrogen, trừ khi đề bài nói khác. Các chất có mặt ở đây để được viết thành danh sách, và không bài nào là bản hướng dẫn làm gì với chúng.

## Những bước đầu tiên

::: exercise exr:gph-lactic-table {level=1 kind=computation}
Lactic acid trong sữa chua là `CC(O)C(=O)O`.

(a) Hãy viết danh sách nguyên tử và danh sách liên kết, kèm bậc.

(b) Lập bảng láng giềng. Kiểm tra số mục.

(c) Những nguyên tử nào có ba láng giềng? Trong hình vẽ, bạn thấy gì ở những chỗ ấy?
:::

::: exercise exr:gph-draw-maltol {level=1 kind=computation}
Maltol góp một phần vào mùi của bánh mì nướng và của caramel. Đây là bảng láng giềng của nó. Dấu = đứng trước một láng giềng ở đầu kia của một liên kết đôi.

| Nguyên tử | Láng giềng |
| -- | ------ |
| 1 C | 2 |
| 2 C | 1, =3, 9 |
| 3 C | =2, 4, 5 |
| 4 O | 3 |
| 5 C | 3, =6, 7 |
| 6 O | =5 |
| 7 C | 5, =8 |
| 8 C | =7, 9 |
| 9 O | 8, 2 |

(a) Có bao nhiêu liên kết? Khoan vẽ gì cả.

(b) Có bao nhiêu vòng?

(c) Bây giờ hãy vẽ phân tử. Cho biết công thức của nó.
:::

::: exercise exr:gph-three-lines {level=1 kind=computation}
Hãy điền các hydrogen và viết công thức phân tử.

(a) `OCC(O)CO`, glycerol

(b) `O=Cc1ccccc1`, benzaldehyde, mùi hạnh nhân đắng trong bánh hạnh nhân

(c) `OC(=O)c1cccnc1`, nicotinic acid, một vitamin
:::

::: exercise exr:gph-broken-line {level=1 kind=context views=true}
Trong một tệp có dòng `CC1CCC(C(C)C)C(O)C`. Đáng lẽ nó phải là menthol, $\ce{C10H20O}$. @fig:gph-problem-broken có dòng ấy với các vị trí đã đếm sẵn.

(a) Chương trình của ta nói gì, và nó nêu vị trí nào?

(b) Hãy chữa dòng này bằng một kí tự. Kí tự ấy đứng ở đâu?

(c) Một chương trình quá dễ dãi bỏ qua chữ số và không nói gì. Hãy vẽ phân tử mà nó làm ra. Công thức của phân tử ấy là gì?

(d) Đặt hai hình vẽ của bạn cạnh nhau. Những con số nào khác nhau: nguyên tử, liên kết, hydrogen, vòng?
:::

::: figure fig:gph-problem-broken {fig=f5-11-problem-broken-line width=1}
Dùng cho @exr:gph-broken-line. Một dòng 18 kí tự, với các vị trí đếm từ 1.
:::

## Thêm một ý nữa

::: exercise exr:gph-sugar {level=2 kind=computation}
(a) Một phân tử gồm một mảnh có 20 nguyên tử và 23 liên kết. Nó có bao nhiêu vòng?

(b) @fig:gph-problem-sugar vẽ đường ăn với một con số ở mỗi nguyên tử. Hãy đếm các liên kết không nằm trong vòng. Rồi đếm các liên kết nằm trong vòng, và đếm số vòng.

(c) Viết các láng giềng của nguyên tử 5, 9 và 21. Nguyên tử nào nối hai nửa của phân tử?

(d) Trong nước có ít acid, đường chậm rãi nhận thêm một phân tử nước và tách thành hai loại đường, mỗi loại có sáu carbon. Hãy nhìn đồ thị trước và sau, tính cả phân tử nước là một mảnh. $V$, $E$, $P$ và $R$ thay đổi ra sao?
:::

::: figure fig:gph-problem-sugar {fig=f5-11-problem-sugar width=0.95}
Dùng cho @exr:gph-sugar. Đường ăn, tức sucrose, với các số mà dòng trong @ex:gph-rings gán cho các nguyên tử.
:::

::: exercise exr:gph-two-counts {level=2 kind=derivation views=true}
Ở F4, bạn đã tìm số vòng cùng với số liên kết thêm mà chỉ dùng công thức phân tử (@eq:ske-unsaturation). Bây giờ bạn có cách thứ hai, tính từ đồ thị.

(a) Lấy cholesterol, $\ce{C27H46O}$. Công thức nói gì? Đồ thị nói gì? Liên kết nào giải thích chỗ chênh nhau?

(b) Làm như vậy với caffeine, $\ce{C8H10N4O2}$, có 14 nguyên tử và 15 liên kết.

(c) Bây giờ hãy suy ra cách này từ cách kia, cho một phân tử gồm một mảnh có $C$ nguyên tử carbon, $N$ nitơ, $O$ oxygen và $H$ hydrogen. Mọi liên kết của một nguyên tử cộng lại là 4, 3 hoặc 2. Hãy cộng chúng cho tất cả các nguyên tử không kể hydrogen. Những liên kết nào bạn đã đếm hai lần, và những liên kết nào một lần?

(d) Trên một hình vẽ cholesterol, hãy chỉ ra mỗi cách đã đếm những liên kết nào.
:::

::: exercise exr:gph-tree {level=2 kind=derivation}
Trong toán học, một phân tử không có vòng và gồm một mảnh được gọi là một *cây*.

(a) Chứng tỏ rằng một cây có $V$ nguyên tử thì có $V - 1$ liên kết. Hãy dùng @thm:gph-ring-count.

(b) Chứng tỏ lại mà không dùng định lí. Bắt đầu với một nguyên tử, rồi gắn thêm từng nguyên tử một.

(c) Bây giờ tính cả hydrogen là nguyên tử. Một alkane có $n$ carbon là một cây, trong đó mỗi carbon có bốn liên kết và mỗi hydrogen có một. Hãy tìm số hydrogen từ (a).

(d) Lập luận của bạn có cần biết mạch có nhánh hay không?
:::

::: exercise exr:gph-most-bonds {level=2 kind=estimation}
30 nguyên tử carbon có thể có nhiều nhất bao nhiêu liên kết với nhau?

(a) Hãy tìm một giới hạn trên từ bốn liên kết của carbon. Như thế thì có bao nhiêu vòng?

(b) Nếu quên hoá học đi và nối mỗi điểm với mọi điểm khác, thì giữa 30 điểm có bao nhiêu vạch?

(c) Trong phân tử quả bóng $\ce{C60}$, mỗi carbon có ba láng giềng. Hãy tính số liên kết và số vòng.

(d) Trên mặt của $\ce{C60}$ có 12 vòng năm và 20 vòng sáu. Hãy so với (c). Bạn đã thấy chỗ chênh này ở đâu trong chương?
:::

::: exercise exr:gph-two-rounds {level=2 kind=computation}
Hai alcohol có công thức $\ce{C4H10O}$ là `CCC(C)O` và `CC(C)CO`.

(a) Viết số láng giềng ở mỗi nguyên tử. Viết các nhãn của cả hai phân tử, xếp theo thứ tự. Chúng có khác nhau không?

(b) Làm một lượt. Viết lại các nhãn theo thứ tự.

(c) Nhãn nào quyết định, và nói bằng lời của hoá học thì nó cho biết điều gì?

(d) Nếu bỏ kí hiệu đi, các tổng có khác nhau không?
:::

::: exercise exr:gph-five-bonds {level=2 kind=data}
Có người gõ danh sách liên kết của 3-methylbutyl ethanoate, mùi chuối chín. Công thức là $\ce{C7H14O2}$. Danh sách này là bịa ra, và trong đó có một con số sai.

| Nguyên tử | |
| -- | -- |
| 1 đến 9 | C, C, O, O, C, C, C, C, C |

| Liên kết | Bậc | | Liên kết | Bậc |
| -- | -- | -- | -- | -- |
| 1, 2 | 1 | | 5, 6 | 1 |
| 2, 3 | 2 | | 6, 7 | 1 |
| 2, 4 | 1 | | 7, 8 | 1 |
| 4, 5 | 1 | | 2, 9 | 1 |

(a) Cộng các liên kết của mỗi nguyên tử. Nguyên tử nào có quá nhiều?

(b) Hàng nào có lẽ sai? Tên của chất giúp bạn chữa nó.

(c) Một đồng nghiệp nói: "Tôi gắn nguyên tử 9 vào nguyên tử 5, thế là không nguyên tử nào có năm liên kết nữa, mà công thức cũng đúng." Hãy kiểm tra cả hai phần của câu ấy. Anh ấy đã quên điều gì?

(d) Đếm liên kết thì tìm được những lỗi nào trong một danh sách liên kết, và không tìm được những lỗi nào? Cho mỗi loại một ví dụ.
:::

## Xa hơn một bước

::: exercise exr:gph-ring-bonds {level=3 kind=derivation}
(a) Chứng minh: một liên kết nằm trong vòng khi và chỉ khi không có nó mà phân tử vẫn không rời ra. Hãy dùng bước 1 và bước 3 trong chứng minh của @thm:gph-ring-count.

(b) Một phân tử gồm một mảnh có $R$ vòng. Hãy lấy đi mọi liên kết không nằm trong vòng nào. Nó rời thành bao nhiêu mảnh, nếu có $B$ liên kết như thế?

(c) Thử (b) với menthol và với cholesterol.

(d) `InRing` đếm số mảnh hai lần cho mỗi liên kết, một lần có liên kết ấy và một lần không. Giả sử một lần đếm cần khoảng một bước cho mỗi nguyên tử và hai bước cho mỗi liên kết. Như vậy cần bao nhiêu bước với cholesterol, và với một protein có 5000 nguyên tử và 5100 liên kết? Gợi ý: chỉ bậc độ lớn là quan trọng.
:::

::: exercise exr:gph-twelve-cage {level=3 kind=computation views=true}
Hãy lấy hai vòng sáu nguyên tử carbon và đặt vòng này lên trên vòng kia. Đánh số vòng dưới từ 1 đến 6 và vòng trên từ 7 đến 12, sao cho 7 ở trên 1, 8 ở trên 2, và cứ thế. Ba cái cột giữ chúng với nhau: các liên kết từ 1 đến 7, từ 3 đến 9 và từ 5 đến 11. Mọi liên kết đều là liên kết đơn.

(a) Tìm $V$, $E$ và $R$.

(b) Có bao nhiêu hydrogen? Viết công thức phân tử.

(c) Hãy vẽ cái lồng nhìn từ bên cạnh và nhìn từ trên xuống. Trong mỗi hình bạn chỉ tay vào được bao nhiêu vòng? Tính cả vòng dưới, vòng trên và các ô cửa sổ giữa những cái cột.

(d) So với $R$. So với adamantane. Quy tắc cho những cái lồng như thế là gì?

(e) Những nguyên tử nào nhận con số như nhau ở mọi lượt của @alg:gph-refine? Gợi ý: lúc đầu có bao nhiêu loại nguyên tử?
:::

::: exercise exr:gph-charges {level=3 kind=context}
Chương trình đọc của ta dừng lại ở dấu ngoặc vuông đầu tiên. Hãy dạy nó đi tiếp. Trong ngoặc vuông, mọi thứ đều được viết ra: kí hiệu, rồi `H` kèm một con số nếu có hơn một hydrogen, rồi điện tích với `+` hoặc `-`.

(a) Hãy đọc bằng tay: `[Na+].[Cl-]`, `[NH4+]` và `[NH3+]CC(=O)[O-]`. Viết các nguyên tử, hydrogen và điện tích của chúng.

(b) Viết một quy tắc cho tấm thẻ của @alg:gph-read. Một nguyên tử cần thêm những ô nào?

(c) Với một nguyên tử như thế, bước nào của @alg:gph-fill *không* được làm, và vì sao?

(d) Ba đầu vào này sai: `[Na+`, `[+Na]` và `[Nx]`. Hãy viết thông báo cho mỗi đầu vào: cái gì, ở đâu, đáng lẽ phải là gì.

(e) Trong một dòng đầy đủ, trong ngoặc có thể có dấu `@` cho tay trái hoặc tay phải. Chương trình đọc của bạn nên bỏ qua nó, hay nên dừng? Hãy đưa ra một lí do cho trường hợp một danh sách thuốc.
:::

::: exercise exr:gph-two-faults {level=3 kind=data}
Hãy trở lại hai hàng ấy của @lab:gph-fifty-lines.

(a) Trong tệp, carvone là `CC1=CCC(CC=O)C(C)=C`, còn công thức của nó là $\ce{C10H14O}$. Hãy đặt số `1` còn thiếu sau chữ `C` thứ hai trong ngoặc `(CC=O)`, rồi tính công thức. Sau đó lấy lại dòng trong tệp và đặt số `1` sau chữ cái cuối cùng của nó. Bây giờ được công thức nào?

(b) Từ (a), bạn học được điều gì về công thức khi nó làm nhân chứng? Điều gì cho bạn biết chỗ đúng?

(c) Trong tệp, ibuprofen là `CC(C)Cc1ccc(CC(=O)O)cc1`, còn công thức của nó là $\ce{C13H18O2}$. Hãy nêu ba chỗ mà thêm một chữ `C` vào thì được công thức này.

(d) Ibuprofen có một nhóm methyl bên cạnh nhóm acid. Hãy viết dòng của nó.

(e) Bạn có một tệp 50 000 hàng. Hãy lập một kế hoạch nhiều nhất ba bước để tìm ra được càng nhiều lỗi càng tốt mà không nhìn hình vẽ nào. Những lỗi nào vẫn còn lại?
:::

::: exercise exr:gph-twenty-orders {level=3 kind=estimation}
Hai phân tử, mỗi phân tử có 20 nguyên tử, và bạn muốn thử hết mọi danh sách ghép cặp.

(a) Hãy ước lượng $20!$, tức là tích của mọi số nguyên từ 1 đến 20. Gợi ý: @sec:gph-two-orders có tích đến 10. Rồi ghép 11 với 20, 12 với 19, và cứ thế.

(b) Mỗi giây một máy tính kiểm tra một nghìn triệu danh sách. Nó cần bao lâu?

(c) Bây giờ bạn biết các nhãn. Có mười nhãn, mỗi nhãn thuộc về hai nguyên tử. Còn lại bao nhiêu danh sách?

(d) Còn nếu chỉ có năm nhãn, mỗi nhãn cho bốn nguyên tử? Điều gì làm việc tìm ngắn lại: ít nguyên tử, hay nhiều nhãn khác nhau?
:::
