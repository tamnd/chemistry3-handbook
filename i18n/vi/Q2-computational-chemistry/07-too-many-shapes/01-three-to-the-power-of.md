---
title: Ba luỹ thừa mấy
source: content/Q2-computational-chemistry/07-too-many-shapes/01-three-to-the-power-of.md
source_hash: "d13124f8"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một mạch với vài liên kết quay được. Nó có thể có bao nhiêu hình dạng? Bạn trả lời được câu này bằng một cây bút chì, trước khi chạy bất kì chương trình nào. Con số ấy cho bạn biết mình cần kiểu tìm kiếm nào.

## Ba lựa chọn cho mỗi liên kết {#sec:cnf-three-choices}

Hãy nhìn dọc theo liên kết giữa của butane. Đầu xa có thể đứng trong ba thung lũng: đối diện với đầu gần, bên trái nó hoặc bên phải nó (@sec:trn-butane). Chúng tôi viết *a* cho anti, *+* cho dạng gauche quay sang phải và *−* cho dạng quay sang trái.

Pentane có hai liên kết như thế ở giữa. Với mỗi lựa chọn ở liên kết thứ nhất, có ba lựa chọn ở liên kết thứ hai. Như vậy có $3 \times 3 = 9$. Cứ thêm một liên kết, con số lại được nhân với ba.

::: figure fig:cnf-tree {fig=q2-07-tree-of-choices width=1}
Một cái cây của các lựa chọn. Mỗi liên kết quay được làm mỗi cành mọc ra ba nhánh. Với năm liên kết, cây có 243 ngọn.
:::

::: law law:cnf-count (Nhiều nhất bao nhiêu hình dạng) {lean="none: tích của các thừa số bằng nhau"}
Một mạch có $n$ liên kết đơn quay được, mỗi liên kết có ba thung lũng, thì có nhiều nhất
$$ N = 3^n $$ {#eq:cnf-count}
hình dạng. Hai đầu giống nhau và các ảnh gương làm số hình dạng *khác nhau* ít đi. Những phần va vào nhau có thể loại hẳn một số hình dạng.
:::

Những liên kết nào được tính? Một liên kết kết thúc ở nhóm $\ce{CH3}$ cũng quay, nhưng ba nguyên tử hydrogen của nhóm ấy như nhau. Quay nó 120 độ, bạn lại có đúng phân tử ấy ở đúng hình dạng ấy. Vì thế propane, có hai liên kết quay được, chỉ có một hình dạng. Trong một alkane không phân nhánh có $N_\mathrm C$ nguyên tử carbon, $N_\mathrm C - 3$ liên kết được tính. Liên kết đôi không quay, còn liên kết trong một vòng chỉ quay cùng với hàng xóm của nó.

::: example ex:cnf-count (Đếm trước khi bắt đầu)
*Octane và một mạch có 13 nguyên tử carbon có bao nhiêu lựa chọn? Một chương trình cần một phút cho mỗi hình dạng. Hai cuộc tìm kiếm mất bao lâu?*

*Octane.* Nó có 8 nguyên tử carbon, nên $n = 5$ và $3^5 = 243$. Việc này mất bốn giờ.

*Mạch dài hơn.* Nó có $n = 10$ và $3^{10} = 59\,049$. Việc này mất 41 ngày.

*Đọc nó.* Thêm năm nguyên tử carbon đã nhân công việc lên 243 lần. Một máy tính nhanh hơn cho bạn được một thừa số mười, mà đó chỉ là thêm hai liên kết. Tìm kiếm đầy đủ là dụng cụ cho những mạch ngắn.
:::

Một nhóm phẳng thì có các thung lũng khác. Trong alanine, $\ce{CH3CH(NH2)COOH}$, có ba liên kết được tính. Liên kết giữa nitơ và carbon ở giữa có ba thung lũng. Liên kết giữa carbon ở giữa và nhóm phẳng $\ce{COOH}$ không có một con số cố định: chúng tôi thử sáu góc. Còn liên kết giữa carbon và $\ce{OH}$ có hai thung lũng, vì nguyên tử hydrogen nằm trong mặt phẳng của nhóm hoặc gần đó. Như vậy có $3 \times 6 \times 2 = 36$ chỗ xuất phát. Đó là chỗ xuất phát chứ không phải hình dạng: nhiều chỗ chạy vào cùng một thung lũng.

## Những hình dạng nào như nhau? {#sec:cnf-equal}

Hãy lấy pentane và đọc hai liên kết của nó từ bên trái: a+. Bạn của bạn ngồi ở phía bên kia bàn và đọc +a. Đó là cùng một phân tử ở cùng một hình dạng. Bây giờ hãy đưa a+ ra trước gương. Bạn thấy a−. Đây là một hình dạng khác, nhưng mọi khoảng cách của nó vẫn thế, và năng lượng của nó cũng vậy.

::: figure fig:cnf-equals {fig=q2-07-count-with-equals width=1}
Chín lựa chọn của pentane, đã phân nhóm. Hai đầu của mạch giống nhau, nên một số lựa chọn là cùng một hình dạng. Các ảnh gương có cùng năng lượng.
:::

Vì thế, một danh sách năng lượng chỉ có bốn dòng khác nhau cho chín lựa chọn của pentane: aa, a+, ++ và +−. Nhưng bạn phải giữ lại số lựa chọn đứng sau mỗi dòng. Đó là 1, 4, 2 và 2. Con số này gọi là *trọng số theo số lần*, và chúng tôi viết nó là $g$. Ở @sec:cnf-shares, nó đi vào các phần. Nếu bạn vứt nó đi, mọi phần đều sai.

Có một cái bẫy với các ảnh gương. Butane không có tay: dạng gauche trái và dạng gauche phải của nó biến thành nhau chỉ nhờ quay một liên kết. Alanine thì có tay. Nguyên tử carbon ở giữa của nó mang bốn nhóm khác nhau, và không cách quay liên kết nào biến nó thành tay kia. Ảnh gương của một hình dạng của L-alanine là một hình dạng của D-alanine. Đó là một chất khác, và nó không được tính.

## Khi hai phần va vào nhau {#sec:cnf-bump}

Lựa chọn +− của pentane trông vô hại trên giấy. Hãy dựng nó lên, và hai đầu của mạch gặp nhau. Với các góc của mô hình, hai nguyên tử carbon ở đầu cách nhau 2,50 Å. Khoảng cách ấy gần bằng khoảng cách giữa hai nguyên tử carbon cùng liên kết với một hàng xóm.

::: figure fig:cnf-bump {fig=q2-07-bump-takes-one-out width=1}
Hai hình dạng của pentane từ mô hình có góc cố định. Ở ++, hai đầu cách nhau 3,53 Å. Ở +−, chúng cách nhau 2,50 Å, và các nguyên tử hydrogen của chúng sẽ chạm nhau. Tính từ các liên kết 1,53 Å và các góc 109,5°.
:::

Phân tử thật thì tìm cách lấy chỗ. Nó quay một liên kết đi xa hơn nhiều, và trả giá cho việc đó. Vì thế, hình dạng này không biến mất ở pentane, nhưng nó nằm cao, và không nằm ở chỗ mà danh sách đơn giản nói. Ở những mạch dài hơn, cả những họ lựa chọn đi theo lối này. Hexane có 27 lựa chọn, và 10 trong số đó có một dấu + đứng cạnh một dấu −. Octane có 243, và 144 trong số đó có ít nhất một cặp như vậy.

Đây vừa là tin tốt vừa là tin xấu. Tốt, vì phần lớn các ngọn của cái cây có năng lượng cao, và ta có thể bỏ chúng ra. Xấu, vì +− có mặt trong danh sách với một góc mà ở đó không có thung lũng nào. Chỉ một chương trình tối ưu hoá mới tìm ra hình dạng ấy đã đi đâu.

::: check chk:cnf-count
1. Với mỗi phân tử trong @fig:cnf-check-count, hãy cho số liên kết được tính và số lựa chọn.
2. Hexane có các lựa chọn a+a và +aa. Chúng có phải là cùng một hình dạng không?
3. Có người tìm thấy chín thung lũng cho butane. Bạn nghi ngờ điều gì?
:::

::: figure fig:cnf-check-count {fig=q2-07-check-count-the-shapes width=1}
Dành cho câu 1 của @chk:cnf-count. Ba phân tử.
:::
