---
title: Sai đến đâu?
source: content/Q2-computational-chemistry/12-how-wrong-is-it/index.md
source_hash: "66f4a75e"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:err-opening {fig=q2-12-opening-one-line-of-a-table width=1}
Một dòng của một bảng mà người ta dùng để thử các chương trình, trước và sau khi sửa, cùng lời chú nằm bên cạnh. Năng lượng tính bằng kcal/mol, như trong tệp.
:::

Có một bảng ghi năng lượng đo được của 643 phân tử nhỏ trên đường từ pha khí đi vào nước [@mobley2014]. Số âm nghĩa là phân tử ưa ở trong nước. Khắp thế giới, người ta cho chương trình của mình chạy trên các phân tử này rồi xem kết quả cách bảng bao xa. Cái bảng là trọng tài.

Suốt nhiều năm, một dòng trong đó mang số −3,76 kcal/mol. Vậy là phân tử ấy ưa nước. Rồi có người mở bài báo cũ đứng sau dòng này. Trong bài có một tên viết tắt, HFP. Bảng đã đọc nó thành hexafluoropropan-2-ol. Nhưng trong bài báo nó là hexafluoropropene, và chất này không ưa nước chút nào. Số mới lớn hơn không.

Bây giờ hãy nghĩ đến tất cả các chương trình đã được thử trước khi bảng được sửa. Một chương trình tốt nói rằng "phân tử này ở lại ngoài nước", và nó bị điểm kém. Có khi tác giả của nó đã về nhà đi tìm lỗi trong chính chương trình của mình. **Nếu phép tính của bạn và cái bảng không khớp nhau thì ai sai? Còn nếu chúng khớp, làm sao bạn biết con số tiếp theo cũng sẽ đúng?**

::: figure fig:err-three-views {fig=q2-12-three-views-one-error width=1}
Một sai số nhìn theo ba cách. Bạn thấy một chất khí ở trên mặt nước. Một phân tử đi qua mặt nước, và việc ấy có một năng lượng. Còn trong đồ thị có một điểm không nằm trên đường thẳng.
:::

@fig:err-three-views cho thấy chương này nói về điều gì. Mọi chương trước đều làm ra các con số. Chương này hỏi rằng bạn có thể tin chúng đến đâu. Bạn không cần máy tính cho việc này. Một cây bút chì, một danh sách sai số và một chút kiên nhẫn là đủ.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được những gì phải giống nhau ở cả hai bên trước khi đem hai con số ra so sánh;
- viết sai số của một phương pháp thành một trung bình, một độ phân tán và một trường hợp tệ nhất, kèm theo số phân tử;
- nói được phần nào của sai số mất đi trong một hiệu, và dựng trên giấy một phản ứng trong đó phần lớn sai số mất đi;
- đưa ra một khoảng cho một phân tử chưa ai thử, và nói khoảng ấy giả định điều gì;
- tìm ra trong bảng một dòng không thể đúng, và nói được khi nào nên nghi ngờ phép đo.

## Bạn đã sẵn sàng chưa?

1. Một cái cân lần nào cũng chỉ dư 0,3 g. Đó là thiếu độ đúng hay thiếu độ chụm, và lấy trung bình của 100 lần cân có giúp được gì không?
2. Hai số đọc có sai số riêng rẽ, với độ không đảm bảo đo chuẩn là 3 và 4. Độ không đảm bảo của hiệu giữa chúng là bao nhiêu?
3. Bạn có 18 kết quả trong một cái túi. Làm sao tìm độ không đảm bảo của trung bình bằng cách bốc thăm, không dùng công thức nào?
4. Một năng lượng Gibbs sai 5,7 kJ/mol ở 298 K. Hằng số cân bằng sai bao nhiêu lần?

Đáp án như sau. Thiếu độ đúng, và lấy trung bình không giúp được gì, vì lần nào sai số cũng như nhau (@def:tru-trueness). Là 5, vì các bình phương cộng lại (@law:prp-squares). Bốc 18 kết quả, bốc xong cái nào thì bỏ lại cái ấy, lấy trung bình, và làm như vậy nhiều lần; độ phân tán của các trung bình là độ không đảm bảo (@def:cur-bootstrap). Sai mười lần (@eq:far-gibbs-constant). Nếu hai câu đầu còn lạ với bạn, hãy đọc Chương 4 và Chương 6 của F3 rồi hẵng đi tiếp.

## Dự đoán

Người ta thử một phương pháp trên một danh sách 74 phân tử. Sai số trung bình của nó là 1,3 kJ/mol. Với một phân tử nằm trong *chính* danh sách ấy, nó có thể sai đến đâu?

- A: khoảng 1,3 kJ/mol;
- B: nhiều nhất là 2,6 kJ/mol;
- C: hơn 6 kJ/mol.

Hãy viết ra chữ cái bạn chọn và một lí do. @sec:err-four-numbers có câu trả lời.
