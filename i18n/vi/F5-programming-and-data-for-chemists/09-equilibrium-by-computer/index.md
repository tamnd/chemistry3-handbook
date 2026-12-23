---
title: Máy tính đi tìm cân bằng
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/index.md
source_hash: c22f1019
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:eqc-opening {fig=f5-09-opening-well width=1}
Một chai nước và hai cột số. Cột màu xanh là câu trả lời của chương trình trong chương này. Cột kia là kết quả sau một bước, khi chương trình bị đổi đi một chỗ nhỏ. Cái chai thì bịa ra, còn các con số thì được tính thật.
:::

Nước trong chai này lấy từ một cái giếng. Mưa đã ngấm qua một cánh đồng rồi qua đá vôi, và mang theo mỗi thứ một ít: calcium, carbonate, phosphate và ammonium. Trong chai có bao nhiêu loại hạt? Có lẽ bạn đoán năm hay sáu. Hãy đếm các tên trong @fig:eqc-opening. Có 15 tên, mà nước còn chưa được kể.

Không ai thò được chiếc thìa vào chai để vớt riêng $\ce{HCO3-}$ ra. Điều ta biết là cái gì đã được cho vào: năm con số tổng. Và ta có một bảng mười hằng số mà người khác đã đo rất cẩn thận. Mười lăm lượng thì chưa biết, và tất cả dính vào nhau. Một lượng thay đổi thì 14 lượng kia cũng thay đổi.

Chương trình tìm ra 15 lượng ấy sau 14 bước. Trái tim của nó là một vòng lặp hai mươi dòng. Cũng chương trình ấy, đổi đi một chỗ, thì ngay ở bước đầu đã tìm ra một lượng phosphate *nhỏ hơn không*. Như thế là còn ít hơn cả một cái chai rỗng. Chỗ thay đổi ấy là gì?

::: figure fig:eqc-three-views {fig=f5-09-three-views-bottle width=1}
Cùng một thứ nước, nhìn theo ba cách. Bạn thấy một chất lỏng trong suốt. Trong đó có các ion, các phân tử và những cặp ion. Trên giấy, chúng là những từ ghép từ vài chữ cái.
:::

Trong chương này bạn sẽ dựng chương trình ấy, trước hết bằng bút chì. Bạn không cần thêm từ mới nào của ngôn ngữ Go, và không có máy tính vẫn theo được. Thứ bạn cần là một ý về từ và chữ cái, một ý về các tổng và một ý về luỹ thừa của mười.

## Mục tiêu

Sau chương này bạn có thể:

- viết mỗi dạng trong chai bằng vài viên gạch, như viết một từ bằng chữ cái;
- đổi một công thức pha thành các tổng, kể cả khi có tổng nhỏ hơn không;
- tính một bước trên giấy theo luỹ thừa của mười, để không lượng nào thành âm được;
- đọc kết quả và nói bằng ba câu trong chai có gì;
- tìm ra hằng số quan trọng, và nói kết quả chắc đến đâu.

## Bạn đã sẵn sàng chưa?

1. Một acid có hằng số $\mathrm{p}K_\mathrm{a} = 4{,}76$. Ở pH nào thì một nửa của nó là ion?
2. $\lg(2 \times 10^{-3})$ vào khoảng bao nhiêu, nếu $\lg 2 = 0{,}30$?
3. Bạn tìm chỗ một đường cong cắt mức không, và bạn biết độ dốc của nó tại điểm bạn đoán. Làm sao để có một điểm đoán tốt hơn?
4. Một dung dịch có pH 9. Trong đó có bao nhiêu $\ce{OH-}$, tính bằng mol/L?

Đây là đáp án. Câu 1: ở pH 4,76 (@def:pro-ka). Câu 2: $0{,}30 - 3 = -2{,}70$. Câu 3: bạn đi theo tiếp tuyến xuống đến mức không (@der:num-newton). Câu 4: $10^{-14}/10^{-9} = 10^{-5}$ mol/L (@def:pro-ph).

## Dự đoán

Chương trình dùng mười hằng số. Bạn nhân đôi tất cả, trừ hằng số của nước. Mọi cặp và mọi phân tử trong bảng giờ đều giữ nhau chặt gấp đôi. pH của nước giếng sẽ đổi ít hay đổi nhiều? Hãy viết ra một con số và một lí do. Rồi lật đến @sec:eqc-predict-answer.
