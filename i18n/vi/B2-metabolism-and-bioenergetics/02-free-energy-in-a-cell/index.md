---
title: Năng lượng tự do trong tế bào
source: content/B2-metabolism-and-bioenergetics/02-free-energy-in-a-cell/index.md
source_hash: ad1db393
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một loại đường mang nhóm phosphate, glucose 6-phosphate, và hoà vào nước trong một cái bình. Thêm vào đó enzyme biến nó thành chất họ hàng gần nhất, fructose 6-phosphate. Phản ứng bắt đầu ngay. Sau một lúc, nó như dừng hẳn, và bảng số nói được là dừng ở đâu: khi một phần ba đã đổi. Ngày mai bạn quay lại xem, hay sang năm cũng thế. Vẫn một phần ba.

Bây giờ hãy tìm đúng phản ứng ấy trong một hồng cầu. Vẫn loại đường ấy, enzyme ấy, nước ấy. Nhưng ở đây nó cứ chạy, hôm nay, ngày mai và suốt những tháng mà tế bào còn sống, lúc nào cũng theo một chiều (@fig:fre-opening). Và điều lạ nằm ở hỗn hợp. Trong tế bào, chỉ một phần bảy của hai loại đường là fructose 6-phosphate. *Sao tế bào không đi tiếp đến một phần ba rồi nằm nghỉ, như trong bình?*

::: figure fig:fre-opening {fig=b2-02-opening-never-stops width=1}
Một phản ứng ở hai nơi. Trong bình, nó nằm nghỉ ở một phần ba. Trong tế bào, nó cứ chạy, còn hỗn hợp thì vẫn y nguyên. Hình vẽ.
:::

Còn một điều lạ thứ hai. Bảng số nói rằng phản ứng này *lên dốc*, 1,67 kJ/mol. Đó chưa phải trường hợp tệ nhất. Một bước khác trong cùng tế bào đứng trong bảng với 23,9 kJ/mol lên dốc, và nó cũng chạy. Trong bạn có những phản ứng lên dốc ở mọi bảng số. Chúng vẫn chạy. *Ai đổi con dốc?*

@fig:fre-three-views đặt câu hỏi ấy theo ba cách nhìn. Ở cách cuối có một con dốc, như bạn đã biết từ các tập trước. Hãy nhìn tấm biển bên cạnh. Bảng số vẽ con dốc cho một hỗn hợp nhất định, và không tế bào nào có hỗn hợp ấy.

::: figure fig:fre-three-views {fig=b2-02-three-views-uphill width=1}
Một bước lên dốc theo ba cách nhìn. Điều bạn thấy: một giọt đỏ. Điều các hạt vi mô làm: bên này nhiều phân tử, bên kia ít. Điều người ta viết: một con dốc trong bảng, và độ dốc trong tế bào.
:::

Ở Chương 1, ta đã đếm nhiệt, và nhiệt đủ để cân sổ của cả một ngày. Nhưng nhiệt không nói được một phản ứng đi theo chiều nào. Muốn biết điều đó, ta cần năng lượng Gibbs. Bạn đã dùng nó từ tập đầu tiên về phản ứng, và ở đây không định luật nào của nó thay đổi. Chỉ có nơi chốn là mới: một tế bào, nơi mọi thứ đều loãng, chen chúc và đang trên đường đi chỗ khác.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính $\Delta G$ thực của một bước từ hai con số, hỗn hợp đang ở đâu và nó sẽ nghỉ ở đâu;
- nói dấu phẩy nhỏ trong $\Delta G^{\circ\prime}$ giữ cố định những gì, và bảng số bỏ ra ngoài những gì;
- gọi tên phân tử chung của một cặp phản ứng ghép, và nói được khi nào không có phân tử ấy;
- nói vì sao enzyme kế bên kéo được một bước mà không có chung gì ngoài sản phẩm của nó;
- phân biệt một dòng chảy đều với một cân bằng;
- xét xem một bảng nồng độ có thể đúng hay không.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng có $K = 10$ và bắt đầu với $Q = 1$. Nó đi theo chiều nào? $\Delta G$ mang dấu gì?
2. $\Delta G^\circ$ bằng bao nhiêu nếu $K = 1$?
3. $\ln 0{,}001$ bằng bao nhiêu, nếu $\ln 10 = 2{,}303$?
4. Trên giấy có hai phản ứng với −20 và +12 kJ/mol. Phải có điều gì thì bạn mới được nói rằng phản ứng thứ nhất làm cho phản ứng thứ hai chạy?

Ở câu 1, nó đi theo chiều thuận, vì $Q$ nhỏ hơn $K$, và $\Delta G$ âm (@eq:far-gibbs-quotient). Ở câu 2, nó bằng không (@eq:far-gibbs-constant). Ở câu 3, đáp số là −6,91. Ở câu 4, hai phản ứng phải có chung một chất đi từ phản ứng này sang phản ứng kia (@def:cou-coupled). Nếu câu 1 khó, hãy đọc lại @sec:far-equation. Cả chương này mọc lên từ đó.

## Dự đoán

Một bước có +10 kJ/mol trong bảng. Sản phẩm của nó bị lấy đi nhanh đến mức luôn luôn loãng. *Sản phẩm phải loãng hơn chất đầu bao nhiêu để bước ấy chạy ở 37 °C: 2 lần, 50 lần hay một triệu lần?* Hãy viết điều bạn đoán ra giấy. @ex:fre-pull có câu trả lời.
