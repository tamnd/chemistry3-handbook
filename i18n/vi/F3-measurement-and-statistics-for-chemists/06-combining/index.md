---
title: Gộp lại
source: content/F3-measurement-and-statistics-for-chemists/06-combining/index.md
source_hash: a66eb191
translator: agent:vi-2026-12
reviewed_by: ""
---

Lord Rayleigh cân nitơ trong quả cầu thuỷ tinh của ông, và ở Chương 4 ông đã tìm ra một chuyện lạ. Mười hai lần nạp nitơ lấy từ không khí có trung bình 2,3102 g. Tám lần nạp nitơ lấy từ hợp chất có 2,2995 g. Khí thứ nhất quá nặng, và ngày nay ta biết vì sao: có một ít argon đi lẫn vào.

Đó là những con số tốt. Mười hai lần nạp phân tán ít đến nỗi trung bình của chúng có độ không đảm bảo đo chuẩn 0,00004 g, còn với tám lần kia là 0,0005 g. Như thế là 0,002 phần trăm và 0,02 phần trăm. Xưa nay ít người cân được chất khí tốt đến vậy.

Nhưng chẳng ai quan tâm đến con số 2,3102 g. Điều mới mẻ là hiệu,
$$ \qty{2.3102}{g} - \qty{2.2995}{g} = \qty{0.0107}{g}. $$
Ta biết con số *này* rõ đến đâu? @fig:prp-opening vẽ cả hai khối lượng, và một kính lúp ở chỗ chúng khác nhau.

::: figure fig:prp-opening {fig=f3-06-opening width=0.95}
Khối lượng nitơ trong cùng một quả cầu, theo hai con đường. Hai thanh trông bằng nhau. Chỉ có kính lúp ở đầu thanh cho thấy chỗ chênh, và hai khoảng nhỏ ở đó là hai độ không đảm bảo. Số liệu: [@rayleigh1894].
:::

Hãy chọn một câu:

1. Đến 0,002 phần trăm, như số tốt hơn trong hai số.
2. Đến 0,02 phần trăm, như số kém hơn trong hai số.
3. Đến khoảng 0,5 phần trăm.
4. Đến khoảng 5 phần trăm.

Câu thứ tư đúng, và bạn tìm ra được mà không cần công thức. Khối lượng thứ hai có thể lệch 0,0005 g, vậy hiệu cũng có thể lệch khoảng 0,0005 g. Nhưng hiệu nhỏ hơn các khối lượng 200 lần. Vẫn nửa miligam ấy, với quả cầu thì chẳng là gì, mà với chỗ chênh thì là một phần hai mươi.

Vậy khi bạn tính toán với một con số, độ không đảm bảo của nó không giữ nguyên. Trong một phép trừ, nó có thể lớn từ 0,02 lên 5 phần trăm. Trong một căn bậc hai, nó co lại. Ở đâu đó trong công việc này, một phép đo tốt có thể biến thành một kết quả tồi, và không máy nào báo cho bạn, vì chuyện ấy xảy ra trên giấy.

Ở Chương 5, dòng nào cũng tính bằng phần trăm, và mọi đại lượng đầu vào đều được nhân với nhau. Như thế thật tiện. Trong chương này bạn học cách xử lí một công thức *bất kì*. Bạn cần hai quy tắc cho tổng và tích, một cách làm cho tất cả những thứ còn lại, và một câu hỏi mà người ta hay quên: có hai đại lượng đầu vào nào chung một nguyên nhân không?

## Mục tiêu

Sau chương này bạn có thể:

- đưa độ không đảm bảo đi qua tổng, hiệu, tích, thương và luỹ thừa, phần lớn là tính nhẩm;
- thấy trước khi nào một hiệu sẽ vô dụng, trước khi bắt tay vào làm;
- tìm độ không đảm bảo của bất kì công thức nào bằng cách dịch từng đại lượng đầu vào một;
- nhận ra hai đại lượng đầu vào có chung một nguyên nhân, và chỉ tính nguyên nhân ấy một lần;
- nói được khi nào một dấu ± duy nhất không còn đủ.

## Bạn đã sẵn sàng chưa?

1. 0,0005 g là bao nhiêu phần trăm của 2,3 g?
2. Hãy tính $1{,}01 \times 1{,}02$. Kết quả cách 1,03 bao xa?
3. Một dung dịch có pH 4,30. Nồng độ ion hydrogen của nó là bao nhiêu? Tập F1 có phần về logarit (@sec:lgs-question).
4. Một bảng thành phần có hai dòng không liên quan đến nhau, 3 và 1 phần trăm. Tất cả là bao nhiêu? @sec:bud-small-lines chỉ cách làm.

Đáp án: 0,02 phần trăm; 1,0302, vậy cách 0,0002; $10^{-4{,}30} = \qty{5.0e-5}{mol/L}$; $\sqrt{9 + 1} = 3{,}2$ phần trăm.

## Dự đoán

Một viên bi thép có đường kính 30 mm, và bạn biết số này đến 1 phần trăm. Từ đó bạn tính thể tích của viên bi. Bạn biết thể tích rõ đến đâu: đến 1 phần trăm, đến 1,7 phần trăm, hay đến 3 phần trăm? Hãy viết câu trả lời ra giấy, kèm lí do. Ta sẽ xem lại nó ở @sec:prp-powers.
