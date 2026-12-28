---
title: Hai cách để làm cho rẻ
source: content/Q2-computational-chemistry/02-the-map-of-methods/01-two-ways-to-cut-corners.md
source_hash: "12c06c80"
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương trình cho các electron của một phân tử đã được biết từ năm 1926. Với một electron, chúng ta giải được nó. Với mười electron của nước thì chưa ai có nghiệm chính xác, và máy tính lớn hơn cũng không sớm thay đổi được điều ấy: chỉ với một bộ hàm nhỏ, hai phân tử nước đã có $4 \times 10^{19}$ định thức (@prop:mis-growth). Vậy con số nào mà chương trình in ra cũng đến từ một phương trình đã được ai đó làm cho dễ đi. Có hai chỗ để làm cho dễ, và hai chỗ ấy không liên quan gì với nhau.

## Tiết kiệm ở electron, hay tiết kiệm ở hàm {#sec:lev-two-savings}

Hãy nghĩ đến một người thợ may phải may một cái áo khoác với ít tiền hơn. Ông có thể dùng một kiểu cắt đơn giản hơn, hoặc một thứ vải thô hơn. Vải đẹp không cứu được một đường cắt hỏng.

**Đường cắt là phương pháp.** Nó nói các electron cảm thấy nhau như thế nào. Ở cách rẻ nhất, mỗi electron chỉ cảm thấy đám mây trung bình của tất cả các electron khác. Ở những cách đắt hơn, chúng tránh nhau, lúc đầu từng hai electron một, rồi từng ba electron một. Cuối con đường này là phương trình đầy đủ.

**Vải là bộ hàm cơ sở.** Nó nói các orbital được làm từ những hàm nào (@sec:scf-three-bells). Với bảy hàm, các orbital của nước còn thô. Với 115 hàm, chúng mịn. Cuối con đường này là vô số hàm.

::: figure fig:lev-two-axes {fig=q2-02-two-axes-of-saving width=1}
Hai chỗ để tiết kiệm. Càng lên cao, các electron càng cảm thấy nhau đúng hơn; càng sang phải, các orbital càng có nhiều hàm. Chỉ có góc trên bên phải mới có đáp án chính xác, và phải đi cả hai con đường thì mới tới đó.
:::

Phép tính nào cũng có một chỗ trong @fig:lev-two-axes, và muốn gọi tên nó, bạn phải nói cả hai toạ độ. Vì thế mới có những cái tên kì quặc mang dấu gạch chéo.

::: definition def:lev-level (Mức lí thuyết) {concept=level-of-theory lean="none: một quy tắc đặt tên"}
**Mức lí thuyết** của một phép tính là phương pháp của nó cùng với bộ hàm cơ sở của nó. Ta viết phương pháp, một dấu gạch chéo rồi bộ hàm, như trong "B3LYP/def2-TZVP". Hai dấu gạch chéo nghĩa là "tại cấu trúc của": trong "A//B", năng lượng thuộc mức A, còn chỗ của các hạt nhân lấy từ mức B.
:::

Một bài báo có thể viết "đã dùng mức lí thuyết cao". Bây giờ bạn biết phải hỏi gì: cao theo hướng nào?

## Đọc to cái tên lên {#sec:lev-read-aloud}

Tên các phương pháp trông như biển số xe. Cắt chúng ở đúng chỗ thì chúng trở nên đọc được. Hãy lấy một cái tên dài, B3LYP-D4/def2-TZVP//GFN2-xTB, và bắt đầu ở giữa, chỗ hai dấu gạch chéo (@fig:lev-read-aloud).

::: figure fig:lev-read-aloud {fig=q2-02-read-the-name-aloud width=1}
Một cái tên dài cắt thành bốn khúc. Hai dấu gạch chéo cắt nó thành năng lượng và cấu trúc. Một dấu gạch chéo cắt phần năng lượng thành phương pháp và bộ hàm. Dấu gạch nối đánh dấu một thứ được thêm vào phương pháp.
:::

Đọc to lên thì nó nói: "Năng lượng theo B3LYP có thêm hiệu chỉnh D4, trong bộ def2-TZVP, cho cấu trúc mà GFN2-xTB tìm ra." Bạn chưa cần biết B3LYP là gì. Bạn đã nói được bốn điều về phép tính này. Có hai chương trình hoặc hai lần chạy tham gia. Cấu trúc đến từ một mức rẻ hơn mức của năng lượng. Có một thứ được thêm vào B3LYP. Và nếu một bài báo chỉ ghi phương pháp là "B3LYP", thì cái tên thiếu mất một nửa, và không ai làm lại được con số ấy.

GFN2-xTB không có dấu gạch chéo của riêng nó. Nó mang theo bộ hàm nhỏ của mình, và bạn không chọn được bộ khác.

## Tấm bản đồ {#sec:lev-map}

Đứng ở đâu trên bản đồ thì có quan trọng lắm không? Hãy lấy một phân tử nhỏ là nước, và đem nó đến nhiều chỗ. Một cơ sở dữ liệu của viện NIST ở Mĩ có năng lượng của nó theo nhiều phương pháp trong nhiều bộ hàm [@cccbdbenergy2022]. Chúng tôi lấy bảy phương pháp và bảy bộ hàm. Có hai thứ so được với một giá trị quy chiếu. Một là năng lượng khi tạo ra nước từ các khí của nó, $\ce{H2 + 1/2 O2 -> H2O}$, với các hạt nhân được giữ yên. Hai là moment lưỡng cực (@fig:lev-map).

::: figure fig:lev-map {fig=q2-02-map-of-method-and-set width=1}
Nước ở 49 chỗ trên bản đồ. Bên trái là sai số của năng lượng khi tạo ra nó từ hydrogen và oxygen, tính bằng kJ/mol, so với −263,9 kJ/mol của bộ W4-11 [@karton2011]. Bên phải là sai số của moment lưỡng cực, tính bằng phần trăm debye, so với giá trị đo được 1,855 D [@cccbdb2022]. Các con số tính ra lấy từ một bảng của người khác [@cccbdbenergy2022]. Bảng ấy không có moment lưỡng cực cho CCSD(T).
:::

Trước hết hãy nhìn một hàng, từ trái sang phải. Ở hàng của HF, sai số của năng lượng bắt đầu từ 182 kJ/mol và kết thúc ở 36. Dọc đường có lúc nó xuống đến 28, rồi lại đi lên. Rồi hãy nhìn một cột, từ dưới lên trên. Ở cột cuối, bộ lớn nhất, HF sai 36 kJ/mol, các phiếm hàm sai từ 11 đến 22, MP2 sai 12 và CCSD(T) sai chưa đến 1. Ở cột đầu, cũng leo như thế thì lại hại: 182 của HF trở thành 240 của CCSD(T). Bản đồ không có con dốc nào thoải đều xuống góc kia. Nó có đồi.

Có một ô đáng nhìn lâu hơn. Phiếm hàm đơn giản nhất, LDA, chỉ sai 4 kJ/mol trong bộ cc-pVTZ. Trong hai bộ lớn hơn, nó sai 17. Một con số như thế đúng vì lí do sai: hai sai số trái dấu đã triệt tiêu nhau. Ở phân tử tiếp theo, hai sai số có thể cùng dấu.

Vậy đi qua bản đồ thế nào cho an toàn? Mỗi lần chỉ đi theo một hướng, và canh chừng con số.

::: figure fig:lev-walk {fig=q2-02-walk-to-the-corner width=1 interactive=walk-to-the-corner}
Hai con đường đến góc trên, cho năng lượng khi tạo ra nước. Con đường xám cải thiện bộ hàm trước rồi mới đến phương pháp. Con đường đỏ cải thiện phương pháp trước. Số trong mỗi ô là sai số tính bằng kJ/mol, như ở @fig:lev-map. Trong hình động, bạn đi từng bước một.
:::

Trên con đường xám, sai số giảm từ 182 xuống 48 rồi 36 kJ/mol, và thêm một bộ hàm nữa thì không còn gì thay đổi. Bây giờ bạn biết HF làm được đến đâu. Bước lên MP2 cho −12, và CCSD(T) xuống dưới 1. Trên con đường đỏ, hai bước đầu làm mọi thứ tệ đi: 182 thành 254 rồi 240. Chỉ những bộ hàm tốt hơn mới giúp được, với 41, 3 và chưa đến 1. Hai con đường kết thúc ở cùng một chỗ. Nhưng nếu dừng ở con đường đỏ sau hai bước, bạn sẽ đi kể với mọi người rằng một phương pháp đắt còn tệ hơn một phương pháp rẻ.

Từ đó có một quy tắc sẽ trở lại trong cả tập này. **Hãy đi hết một con đường rồi mới phán xét con đường kia.** Nếu một phương pháp cho một con số tệ trong một bộ hàm nhỏ, bạn chưa biết lỗi là ở phương pháp hay ở bộ hàm.

::: check chk:lev-place
1. @fig:lev-place có sáu cái tên và một tấm bản đồ trống. Hãy đặt mỗi cái tên vào chỗ của nó.
2. "MP2/cc-pVTZ//B3LYP/def2-SVP". Hãy đọc to lên. Bộ hàm lớn hơn được dùng cho phần nào, và vì sao làm thế có thể là hợp lí?
3. Một đồng nghiệp tính một con số theo HF trong ba bộ hàm, và nó đứng yên. Anh nói rằng bây giờ nó chính xác. Anh đã đến được đâu?
:::

::: figure fig:lev-place {fig=q2-02-check-place-the-name width=0.95}
Dành cho câu 1 của @chk:lev-place. Sáu cái tên, và một tấm bản đồ có sáu chỗ trống.
:::
