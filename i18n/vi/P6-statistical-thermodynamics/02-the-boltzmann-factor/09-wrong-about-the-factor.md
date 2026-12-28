---
title: Hiểu sai về thừa số
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/09-wrong-about-the-factor.md
source_hash: 33b3edd1
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là năm câu mà bạn sẽ nghe, hoặc sẽ nói. Hãy trả lời từng câu hỏi trước khi đọc tiếp.

::: misconception mis:bol-equal-share (Cơ hội bằng nhau nghĩa là phần bằng nhau)
Năng lượng được chuyền đi ngẫu nhiên. Vậy sau một lúc, phân tử nào cũng có gần như nhau?

Không. Cảnh chia đều là một cách trong nhiều triệu cách. Ở @sec:bol-three-players, chỉ với ba người chơi nó đã là một trong mười. Luật chơi công bằng làm cho mọi *cách* xuất hiện thường xuyên như nhau, và trong phần lớn các cách, một phần nhỏ người chơi giữ một phần lớn năng lượng. Sau 200 lượt rút công bằng, bốn trong mười người chơi của ta không có gì.
:::

::: misconception mis:bol-mean-energy (Phần lớn phân tử có năng lượng trung bình)
Năng lượng trung bình của một mẫu là 1 gói cho mỗi phân tử. Vậy phần lớn phân tử có một gói?

Với các bậc bằng nhau và một gói cho mỗi phân tử, một nửa số phân tử *không có gói nào* (@sec:bol-store-of-five). Một phần tư có một gói. Con số trung bình là do số ít phân tử có nhiều gói làm nên. Chúng tôi không tìm thấy nghiên cứu nào về cách hiểu này. (Với các phân tử đang bay, *tốc độ* hay gặp nhất thì gần tốc độ trung bình, vì có nhiều trạng thái với tốc độ vừa phải và ít trạng thái với tốc độ nhỏ, @eq:gas-maxwell. Với từng trạng thái đơn, thừa số ở đó cũng giảm.)
:::

::: misconception mis:bol-wants-low (Phân tử muốn ở thấp)
Vì sao trạng thái thấp nhất đông nhất? Vì mỗi phân tử cố hạ năng lượng của mình?

Khi một phân tử đi xuống, một thứ khác phải đi lên, vì năng lượng không mất đi. Phân tử không mong muốn gì cả. Khi nó ở thấp thì *kho* có nhiều năng lượng hơn và nhiều cách hơn (@law:bol-store, @sec:bol-store-of-five). Bỏ cái kho đi thì trạng thái thấp không còn lợi thế nào: trong một cái hộp cô lập có sáu phân tử và sáu đơn vị, mức 1 còn đông hơn mức 0 (@ex:bol-six-molecules).
:::

::: misconception mis:bol-everywhere (Thừa số đúng cho mọi thứ)
Chương nào cũng có một công thức với $\mathrm{e}^{-E/(kT)}$. Vậy lúc nào tôi cũng dùng được?

Smith, Mountcastle và Thompson thấy rằng nhiều sinh viên không nhận ra khi nào dùng được thừa số và khi nào không [@smith2015]. (Đã đọc phần tóm tắt.) Thừa số cần một cái kho lớn có một nhiệt độ, một mẫu đã yên, và một năng lượng thuộc về chính vật mà bạn đang hỏi. @fig:bol-when-may-i có các câu hỏi, và @sec:bol-not-at-rest có một trường hợp hỏng.
:::

::: misconception mis:bol-one-level (Các mức cao thì trống)
Ở 300 K, một mức có $\varepsilon = 10\,kT$ thì có thừa số $4{,}5\times10^{-5}$. Vậy ở đó không có ai?

Cứ 22 000 phân tử thì có một ở đó (@sec:bol-turn có bảng cho các khoảng cách khác). Trong một milimol, đó là hơn $10^{16}$ phân tử. Tỉ lệ thì bé tí còn số lượng thì khổng lồ, và phần lớn hoá học do số lượng này làm nên. Một phản ứng không chờ đến khi *phần lớn* phân tử có đủ năng lượng (@eq:fas-arrhenius).
:::
