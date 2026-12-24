---
title: Một giai đoạn hay nhiều giai đoạn?
source: content/P4-chemical-kinetics/04-one-step-or-many/index.md
source_hash: cfc51b75
translator: agent:vi-2026-12
reviewed_by: ""
---

Một học sinh phải vẽ một phản ứng. Trên bảng là phương trình $\ce{2N2O5 -> 4NO2 + O2}$. Bức vẽ có hai phân tử lớn đâm vào nhau, và năm phân tử nhỏ bay đi.

::: figure fig:ste-opening {fig=p4-04-opening-pupils-drawing width=1}
Một trang trong vở của một học sinh, vẽ riêng cho chương này. Hai bên có đủ mọi nguyên tử. Dưới bức vẽ, giáo viên để trống một dòng.
:::

Hãy kiểm tra lại. Bên trái có bốn nguyên tử nitơ và mười nguyên tử oxygen, bên phải cũng thế. Không nguyên tử nào mất, và mũi tên chỉ đúng chiều. Vậy mà bức vẽ không thể đúng, và bạn chứng tỏ được điều này bằng bốn con số.

Trong lần chạy 26 của năm 1921, chất khí có nhiệt độ 55 °C, và áp suất của nó được đọc trong 38 phút [@daniels1921]. Hãy lấy áp suất của $\ce{N2O5}$ từ bảng số liệu, và xem mỗi lần giảm một nửa mất bao lâu. Từ 240 xuống 120 mmHg mất 7,5 phút. Từ 120 xuống 60 mất 7,6 phút, và từ 60 xuống 30 mất 7,8. Nếu hai phân tử phải đâm vào nhau thì khí ít đi một nửa sẽ cho số lần đâm chỉ còn một phần tư, và mỗi lần giảm một nửa sẽ mất thời gian gấp đôi lần trước.

Vậy cú đâm trong bức vẽ không xảy ra, hoặc nó không phải là điều làm cho chất khí này phân huỷ. Thế thì điều gì xảy ra? Bạn học sinh cần một câu trả lời, và phương trình không có câu trả lời ấy. Chương này nói về những danh sách các sự kiện nhỏ nấp sau một phương trình: viết một danh sách như thế ra sao, từ nó suy ra điều gì, và các con số cho bạn biết được bao nhiêu về nó.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt một giai đoạn sơ cấp với một phương trình tổng, và nói phân tử số của một giai đoạn cùng định luật tốc độ của nó;
- cộng các giai đoạn của một danh sách, và thấy những chất nào nấp bên trong;
- viết các phương trình tốc độ cho một danh sách giai đoạn bất kì, và tìm những tổng mà không giai đoạn nào thay đổi được;
- tìm hằng số của chiều nghịch từ hằng số cân bằng, và hằng số cuối cùng của một vòng từ các hằng số còn lại;
- nói một định luật tốc độ loại bỏ những cơ chế nào, và vì sao nó không bao giờ chọn ra được đúng một cơ chế.

## Bạn đã sẵn sàng chưa?

1. Giai đoạn sơ cấp là gì, và chất trung gian của một phản ứng là gì?
2. Trong phản ứng $\ce{A <=> B}$, hằng số của chiều thuận là 0,30 mỗi phút và của chiều nghịch là 0,10 mỗi phút. Trong hỗn hợp nào thì không còn gì thay đổi nữa?
3. Hãy viết hằng số cân bằng theo nồng độ cho $\ce{H2 + I2 <=> 2HI}$.
4. Một bảng có ba hàng. Bạn cộng hai hàng đầu với nhau và được hàng thứ ba. Trong ba hàng có bao nhiêu hàng độc lập?

Đây là câu trả lời. Ở câu 1, giai đoạn sơ cấp là một biến đổi trong một sự kiện duy nhất. Chất trung gian do một giai đoạn tạo ra và bị một giai đoạn sau dùng hết (@def:fas-elementary-step và @def:fas-intermediate ở P2, Chương 6). Ở câu 2, đó là khi B nhiều gấp ba lần A, vì khi ấy $0{,}30\,[\mathrm{A}] = 0{,}10\,[\mathrm{B}]$ (F1, Chương 7). Ở câu 3, đó là $K = [\ce{HI}]^2/([\ce{H2}][\ce{I2}])$ (P2, Chương 5). Ở câu 4, có hai hàng độc lập, vì hàng thứ ba không nói thêm điều gì mới (F1, Chương 3). Nếu câu 1 khó với bạn, trước hết hãy đọc @sec:fas-one-event.

## Dự đoán

Ba chất A, B và C biến đổi được thành nhau, mỗi chất thành cả hai chất kia. Chúng ở trong một bình kín, ở một nhiệt độ. Sau một thời gian dài, ba lượng không thay đổi nữa. Có thể nào các phân tử vẫn chạy vòng quanh, từ A đến B đến C rồi về A, nhiều lần hơn so với chiều ngược lại không? Hãy viết có hoặc không, và một lí do. Bạn tìm thấy câu trả lời của chúng tôi ở @sec:forward-and-back.
