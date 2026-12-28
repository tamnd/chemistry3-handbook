---
title: Hiểu sai về cái tổng
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/08-wrong-about-the-sum.md
source_hash: 0453c2ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là bốn câu mà bạn sẽ nghe, hoặc sẽ nói. Hãy trả lời từng câu hỏi trước khi đọc tiếp.

::: misconception mis:prt-low-wins (Mức thấp nhất lúc nào cũng thắng)
Thừa số lớn nhất ở trạng thái thấp nhất. Vậy mức thấp nhất lúc nào cũng có nhiều phân tử nhất?

*Trạng thái* thấp nhất thì đúng thế. Nhưng một *mức* có thể có nhiều trạng thái, và mỗi trạng thái là một cánh cửa. Ở @sec:prt-many-doors, một trạng thái ở dưới chọi với năm ở trên. Từ chỗ $kT$ bằng 0,62 khoảng cách trở đi, mức trên đông hơn, và @fig:prt-upper-wins cho thấy chỗ hai đường cắt nhau. Smith, Mountcastle và Thompson cho biết sinh viên không nối thừa số này với số cách [@smith2015]. (Đã đọc phần tóm tắt.) Ở đây, câu đầu tiên phải hỏi là: có bao nhiêu trạng thái?
:::

::: misconception mis:prt-counts-molecules (Cái tổng đếm các phân tử)
Ở 300 K, hai trạng thái có $q = 1{,}67$. Vậy có 1,67 phân tử?

Không. Lấy mẫu gấp đôi thì $q$ vẫn đứng yên. @fig:prt-error có cả hai bức tranh. Cái tổng thuộc về một phân tử và đếm các *trạng thái* mà nó dùng được ở nhiệt độ này (@sec:prt-two-doors). Số phân tử là $N$, và nó đứng ở trước logarit. Chúng tôi không tìm thấy nghiên cứu nào về cách hiểu này.
:::

::: figure fig:prt-error {fig=p6-03-error-q-is-a-number-of-molecules width=1}
Bên trái là ý sai: nhiều phân tử hơn thì $q$ lớn hơn. Bên phải là chỗ sửa lại: hai mẫu lớn nhỏ khác nhau có cùng những cánh cửa mở.
:::

::: misconception mis:prt-only-a-letter (Cái tổng không có ý nghĩa gì)
Có phải $q$ chỉ là một mẹo để các tỉ lệ cộng lại bằng một, ngoài ra không là gì?

Nó cũng làm việc ấy. Nhưng độ lớn của nó cho biết bao nhiêu trạng thái đang mở, và bạn đoán được mà không cần công thức. Bậc bằng ba $kT$ cho chừng 1, còn bậc bằng một phần năm $kT$ cho chừng năm rưỡi (@sec:prt-ladder). Với cả một mẫu, $Q$ nói số cách của thế giới đã tăng lên bao nhiêu lần (@sec:prt-whole-sample). Khi bạn được một $q$ nhỏ hơn một, hoặc khá lớn cho một liên kết cứng ở nhiệt độ thấp, thì bạn đã tính nhầm, và bạn thấy ngay điều đó. Chúng tôi không tìm thấy nghiên cứu nào về cách hiểu này.
:::

::: misconception mis:prt-all-up (Nóng nghĩa là tất cả ở trên)
Nhiệt nâng các phân tử lên. Vậy ở nhiệt độ đủ cao, tất cả sẽ ở trạng thái trên?

Một nửa thôi, với hai trạng thái đơn. Ở 1000 K, khoảng cách 1 kJ/mol có 47 % ở trên, và không nhiệt độ nào đưa được quá 50 % lên (@sec:prt-two-doors). Quá một nửa thì đám đông vừa có ít cách hơn, *vừa* làm kho phải trả giá. Kho nóng làm cho cái giá nhỏ đi. Nó không bao giờ thưởng cho bạn vì đã đi lên. Về cách hiểu này, chúng tôi cũng không tìm thấy nghiên cứu nào.
:::

Ba trong bốn cách hiểu này biến mất nhờ một thói quen. *Hãy nói to lên bạn đang đếm gì*: phân tử, trạng thái, hay mức.
