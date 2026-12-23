---
title: Những chữ cái bị bỏ quên
source: content/F1-mathematics-for-chemists/06-many-variables/06-letters-that-get-lost.md
source_hash: 789d7c6d
translator: agent:vi-2026-12
reviewed_by: ""
---

David Meltzer đã ra những câu hỏi viết về nhiệt và công cho 653 sinh viên vật lí, và ông trò chuyện với 32 sinh viên nữa. Nhiều người biết hàm trạng thái là gì. Nhưng họ dùng ý ấy quá rộng, cho cả nhiệt và công [@meltzer2004]. Khung thứ hai dưới đây nói về chuyện đó. Bốn khung còn lại là những lỗi mà chính chương này dễ gây ra, chứ không lấy từ một nghiên cứu nào. Hãy trả lời câu hỏi trong mỗi khung trước khi đọc tiếp.

::: misconception mis:var-decoration (Chữ cái nhỏ không phải để trang trí)
Hai sinh viên đứng ở đường thẳng $y = 1{,}4x$ của @sec:var-aslant và hỏi tổng các bình phương thay đổi thế nào theo $B$. Một người được $+2189$, người kia được $-859$, tính bằng mg s. Cả hai đều đã tính $\frac{\partial Q}{\partial B}$. Ai làm sai?

Không ai cả. Người thứ nhất giữ $A$, người thứ hai giữ $C$. Vẫn đường thẳng ấy, tổng ấy và $B$ ấy, vậy mà hai độ dốc thậm chí khác dấu (@fig:var-decoration). Thiếu chữ cái nhỏ, bạn không biết nên cho $B$ lớn lên hay nhỏ đi. Khi một cuốn sách bỏ chữ ấy đi, hãy tìm câu nói rõ cái gì được giữ. Nếu không có câu nào như thế thì độ dốc chưa có nghĩa.
:::

::: figure fig:var-decoration {fig=f1-06-decoration width=0.8}
Hai nhát cắt đi qua cùng một điểm. Các đoạn nét đứt có độ dốc tại $B = \qty{1.4}{s/mg}$. Khi giữ $A$, tổng tăng lên ở đó, còn khi giữ $C$, nó giảm xuống.
:::

::: misconception mis:var-round-trip (Đi trọn một vòng thì công không bằng không)
Một chất khí đi hết vòng của @fig:var-loop và trở về trạng thái đầu. Một sinh viên nói: "Áp suất, thể tích và nhiệt độ đều như trước. Vậy chẳng có gì xảy ra, và công bằng không." Phần nào của câu này đúng?

Phần đầu. Mọi hàm trạng thái đều trở về giá trị cũ, trong đó có nội năng. Nhưng công không phải là thứ mà chất khí *có*. Công là thứ đã đi qua thành bình trên đường đi, và nhiệt cũng vậy. Trong vòng này chúng không biến mất. Chúng bù trừ cho nhau: công đi ra bằng nhiệt đi vào. Trong nghiên cứu ấy, phần lớn các sinh viên được phỏng vấn nghĩ rằng công hoặc nhiệt của một vòng như thế bằng không [@meltzer2004]. Mỗi động cơ nhiệt đều cho thấy điều ngược lại, vì khí hoặc nước trong đó trở về đúng trạng thái cũ sau mỗi vòng (@sec:var-loop).
:::

::: misconception mis:var-cancel (Ba bước không giản ước cho nhau)
Có người viết ba độ dốc của @eq:var-cyclic thành một hàng, rồi gạch $\partial p$ với $\partial p$, $\partial T$ với $\partial T$ và $\partial V$ với $\partial V$. Còn lại là 1. Nhưng các con số trong @fig:var-three-slopes lại cho $-1$. Lỗi nằm ở đâu?

Ở ngay nét gạch đầu tiên. Một $\partial p$ là độ biến thiên của áp suất trong một bình bị khoá, còn $\partial p$ kia là độ biến thiên trong bể nước với pit-tông di động. Chúng cùng tên nhưng là hai con số khác nhau. Bạn chỉ được giản ước khi cả hai độ dốc cùng giữ một thứ, như trong $\left(\frac{\partial V}{\partial T}\right)_p \left(\frac{\partial T}{\partial V}\right)_p = 1$ (@sec:var-cyclic).
:::

::: misconception mis:var-cv-only-locked ($C_V$ không chỉ dành cho bình bị khoá)
Một mol argon được làm nóng thêm 10 K dưới một pit-tông tự do. Nội năng của khí tăng bao nhiêu? "Em không dùng $C_V$ được," một sinh viên nói, "vì thể tích có thay đổi mà."

Dùng được chứ. Câu trả lời là $\qty{12.47}{J/K} \times \qty{10}{K} = \qty{124.7}{J}$. Chữ $V$ cho biết độ dốc được đo thế nào, chứ không cho biết nó được dùng ở đâu. Biến thiên toàn phần của $U$ có hai phần, và với khí lí tưởng thì phần do thể tích bằng không (@sec:var-two-capacities). Vậy $C_V\,\mathrm{d}T$ là độ biến thiên của $U$ trên mọi đường. Điều bạn không được làm là gọi nó là *nhiệt*. Ở đây nhiệt là 207,9 J. Với khí thực hoặc với nước, phần thứ hai khác không, và khi đó bạn phải cộng nó vào.
:::

::: misconception mis:var-flat-lowest (Hai số không chưa làm nên điểm thấp nhất)
Một máy tính dịch chuyển các nguyên tử của một phân tử cho đến khi mọi độ dốc của năng lượng bằng không. Nó đã tìm ra một phân tử bền chưa?

Có thể rồi. Nhưng cũng có thể nó đang đứng trên một con đèo, và ở đó chỉ một cú đẩy rất nhẹ là phân tử lăn xuống phía này hoặc phía kia. Nhìn dọc theo các trục cũng không đủ để quyết định, vì $x^2 + y^2 - 3xy$ đi lên dọc theo cả hai trục mà lại đi xuống ở giữa chúng. Bạn phải xem các độ dốc thay đổi thế nào, với $a$, $b$ và $c$ như trong @thm:var-bowl-or-pass (@sec:var-pass).
:::

Phần lớn các khung này có chung một cách chữa. Trước khi tính một độ dốc, hãy nói to một câu: "Tôi thay đổi cái này, và tôi giữ cái kia."
