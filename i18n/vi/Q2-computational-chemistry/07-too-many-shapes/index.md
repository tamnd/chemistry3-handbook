---
title: Quá nhiều hình dạng
source: content/Q2-computational-chemistry/07-too-many-shapes/index.md
source_hash: "96705a0c"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cnf-opening {fig=q2-07-opening-two-of-twelve width=1}
Một chùm khí lạnh và loãng gồm từng phân tử alanine riêng lẻ. Vi sóng tìm thấy hai hình dạng. Danh sách của phép tính có mười hai chỗ, và mười chỗ trong đó vẫn trống. Hình vẽ.
:::

Alanine là một phân tử nhỏ có mười ba nguyên tử. Năm 2004, một nhóm ở Tây Ban Nha muốn biết nó có hình dạng nào khi không có hàng xóm nào chạm vào. Họ bắn những chớp laser ngắn vào chất rắn, để hơi bay vào một chùm khí lạnh, và lắng nghe bằng vi sóng [@blanco2004]. Họ tìm thấy các vạch của hai hình dạng.

Một phép tính năm 2023 có mười hai thung lũng cho cùng phân tử ấy [@barone2023]. Ở mỗi thung lũng, mọi lực đều bằng không, và mỗi thung lũng là một hình dạng đúng nghĩa. **Hai hình dạng được nhìn thấy, mười hai hình dạng được tính ra. Mười hình dạng kia ở đâu?**

Có ba câu trả lời khả dĩ. Phép tính có thể sai. Mười hình dạng ấy có thể có mặt, nhưng hiếm đến mức không ai nghe thấy. Hoặc có chuyện gì xảy ra với chúng trên đường đi. Bạn đã đoán được là một danh sách năng lượng không quyết định được chuyện này. Và trước đó còn một câu hỏi nữa: làm sao người ta biết là có mười hai, chứ không phải mười ba?

::: figure fig:cnf-three-views {fig=q2-07-three-views-alanine width=1}
Alanine theo ba cách nhìn. Bạn thấy một chất bột trắng. Trong khí loãng, mỗi phân tử có mười ba nguyên tử và những liên kết quay được. Còn trong máy tính, nó là một bảng: mỗi hình dạng một dòng, có một năng lượng và một phần.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm các hình dạng mà một mạch có thể có, và nói những hình dạng nào là như nhau;
- lập kế hoạch cho một cuộc tìm kiếm theo quy tắc và một cuộc tìm kiếm ngẫu nhiên;
- nói khả năng bỏ sót một hình dạng là bao nhiêu;
- biến năng lượng thành các phần, có đếm cả ảnh gương;
- cho một tính chất dưới dạng trung bình trên các hình dạng;
- nói khi nào một khoảng chênh 1 kJ/mol không quyết định được gì.

## Bạn đã sẵn sàng chưa?

1. Với butane, anti và gauche nghĩa là gì, và có bao nhiêu dạng gauche?
2. Hai trạng thái chênh nhau 2,5 kJ/mol. Ở 298 K, ứng với mỗi phân tử ở trạng thái thấp thì có bao nhiêu phân tử ở trạng thái cao?
3. Một chương trình tối ưu hoá đã dừng, và mọi dao động đều là thật. Bạn biết gì về hình dạng ấy, và bạn chưa biết gì?

Đây là các câu trả lời. Ở dạng anti, hai đầu của mạch chỉ ra xa nhau, ở 180°, còn ở dạng gauche, chúng cách nhau khoảng 60°. Có hai dạng gauche, một dạng trái và một dạng phải (@def:trn-conformer). Thừa số là $\mathrm e^{-2{,}5/2{,}479} = 0{,}36$ (@law:bol-ratio). Và bạn biết rằng đó là một thung lũng. Bạn không biết nó có phải là thung lũng sâu nhất hay không, cũng không biết còn bao nhiêu thung lũng khác (Chương 4). Nếu câu trả lời thứ hai là mới với bạn, hãy đọc @sec:trn-shares trước.

## Dự đoán

Butane có một dạng anti. Nó có hai dạng gauche là ảnh gương của nhau, và mỗi dạng nằm cao hơn khoảng 2,8 kJ/mol. Hãy nhìn một bình khí butane ở 298 K. *Hơn* hay *chưa đến* một nửa số phân tử là anti?

Hãy viết ra một con số cho phần ấy. Rồi viết con số của bạn sẽ dời đi bao xa nếu 2,8 sai mất 1 kJ/mol. @sec:cnf-sixty có cả hai câu trả lời.
