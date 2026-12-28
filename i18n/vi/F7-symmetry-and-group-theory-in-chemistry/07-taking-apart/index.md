---
title: Tách ra từng phần
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/index.md
source_hash: 0957da3d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:apt-opening {fig=f7-07-opening-slip-with-ten-numbers width=0.85}
Một mẩu giấy có mười con số. Có người đã giữ nó lại, nhưng không ai ghi nó là cái gì.
:::

Bạn tìm thấy một mẩu giấy trong một cuốn sách mượn ở thư viện. Trên đó có mười con số viết thành một dòng: 15; 0; 1; 1; −1; −3; 0; 3; −1; 5. Ở góc có người viết $\mathrm{O_h}$, tên của một ô có 48 phép. Ngoài ra không có gì nữa. Trông nó như một tờ hoá đơn đã mất hết chữ.

Vậy mà gần như mọi thứ vẫn còn trên đó. Các con số thuộc về dao động của một phân tử, và đến cuối chương bạn nói được phân tử ấy có những loại dao động nào, mỗi loại mấy lần. Bạn cần bảng của ô này, và một tổng ngắn cho mỗi hàng. Tổng nào cũng kết thúc bằng một số nguyên. Nếu có một tổng không như vậy thì ai đó đã nhầm, và bạn biết điều ấy trước khi biết nhầm ở đâu.

::: figure fig:apt-three-views {fig=f7-07-three-views-sf6 width=1}
Ba lần sulfur hexafluoride: chất khí trong một bình thép kín, phân tử có sáu nguyên tử fluorine quanh một nguyên tử sulfur, và một dãy mười con số cùng các phần của nó. Khí này không màu và không mùi. Dãy số không nói cho bạn biết điều đó.
:::

Bạn đã gặp loại việc này ở những nơi khác. Ánh sáng trắng đi vào một lăng kính, và một dải màu đi ra. Người có đôi tai được rèn luyện nghe một hợp âm piano và gọi tên cả ba nốt. Trong cả hai trường hợp, một hỗn hợp đi vào, rồi các phần của nó đi ra, mỗi phần kèm theo lượng của mình. Với đối xứng, hỗn hợp là một dãy đặc biểu, còn lăng kính là một công thức chỉ dài một dòng.

::: figure fig:apt-prism {fig=f7-07-prism-for-a-list width=1}
Một hỗn hợp đi vào, và các phần của nó đi ra. Ánh sáng có các màu, còn dãy đặc biểu có các hàng.
:::

Công thức này mang tiếng xấu trong giới học trò. Nó có một phân số, một dấu tổng và ba chữ cái đeo những kí hiệu nhỏ, và trông như một thứ mà ta đành phải tin. Vì thế ta bắt đầu mà không có nó. Khi nó đến thì bạn đã quen nó rồi: nó là tích vô hướng của hai mũi tên, và nó hỏi cái bóng của mũi tên này trên mũi tên kia dài bao nhiêu.

## Mục tiêu

Sau chương này, bạn có thể:

- tách một dãy đặc biểu thành các hàng, bằng cách nhìn và bằng công thức;
- nói vì sao kết quả phải là số nguyên, và tìm ra chỗ nhầm từ phân số mà nó để lại;
- nhân hai hàng với nhau, và nói trong tích có những gì;
- lập bảng của hình vuông, của allene, của hình tứ diện và của hình bát diện, và giải thích từng con số;
- đếm xem tô màu các đỉnh của một vật thì làm được bao nhiêu thứ khác nhau, và đếm các dạng của một phức chất theo cách ấy.

## Bạn đã sẵn sàng chưa?

1. Hãy viết bảng của ammonia, kèm cỡ của các lớp.
2. Trung bình của một hàng trên mọi phép của nhóm là bao nhiêu? Có hai trường hợp.
3. Hai mũi tên vuông góc với nhau. Tích vô hướng của chúng là bao nhiêu? Một mũi tên $\mathbf a$ có độ dài 1. Khi đó $\mathbf a \cdot \mathbf b$ cho bạn biết gì về $\mathbf b$?
4. Mỗi nguyên tử trong bốn nguyên tử của ammonia mang ba mũi tên. Các tổng đường chéo cho $E$, $C_3$ và $\sigma_\mathrm{v}$ là bao nhiêu?
5. Bốn dụng cụ để lập một cái bảng là gì?

Trả lời: Ở câu 1, các hàng là 1; 1; 1, rồi 1; 1; −1, rồi 2; −1; 0, và các lớp có 1, 2 và 3 phép (@ex:chr-table-of-c3v). Ở câu 2, hàng toàn số 1 có trung bình là 1, còn mọi hàng khác có trung bình là 0 (@prop:chr-mean-is-zero). Ở câu 3, tích ấy bằng 0, và nó cho biết cái bóng của $\mathbf b$ trên đường thẳng của $\mathbf a$ dài bao nhiêu (@sec:vec-shadow). Ở câu 4, đó là 12, 0 và 2, vì chỉ nguyên tử nào ở yên chỗ của mình mới được tính (@prop:mtx-stay-or-go). Ở câu 5, đó là số một và các dấu, các mũi tên $x$, $y$ và $z$, một hàng nhân với một hàng dấu, và cái còn thiếu (@sec:chr-four-tools).

## Dự đoán

Một hình bát diện có sáu đỉnh. Treo một quả bóng đỏ vào hai đỉnh, và một quả bóng xanh dương vào bốn đỉnh còn lại. Có mười lăm cách chọn hai đỉnh cho bóng đỏ. Bạn làm được bao nhiêu thứ *khác nhau*, nếu được cầm trên tay mà xoay thế nào cũng được? Hãy viết điều bạn đoán ra. Rồi hãy nghĩ đến ba bóng đỏ và ba bóng xanh dương, và đoán lần nữa. Câu trả lời ở @ex:apt-octahedron-two-red và ở @sec:apt-more-colors.
