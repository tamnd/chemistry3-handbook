---
title: Khớp cho trung thực
source: content/P4-chemical-kinetics/03-honest-fits/index.md
source_hash: 61cb9b02
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có một tờ giấy. Trên giấy có 16 thời điểm và 16 áp suất, và cạnh mỗi áp suất là phần đã phản ứng. Đó là lần chạy 26 của Daniels và Johnston, một bình $\ce{N2O5}$ ở 55 °C [@daniels1921]. Bốn người mang bản sao về nhà, vì ai cũng cần hằng số tốc độ. Hôm sau, trên bàn có bốn mẩu giấy.

::: figure fig:hon-opening {fig=p4-03-opening-four-notes width=1}
Một tờ số liệu và bốn mẩu giấy. Cả bốn người có cùng 16 số đọc, và không ai tính sai. Các hằng số được tính cho chương này từ các con số của bài báo [@daniels1921].
:::

Các mẩu giấy ghi 0,0900; 0,0914; 0,0923 và 0,0973 mỗi phút. Chúng trải rộng 8 phần trăm. Với 8 phần trăm thì bạn vẫn sống được. Nhưng hãy nhìn con số đứng sau dấu ±. Người thứ nhất chắc chắn đến 0,0003, người thứ hai đến 0,0002, người thứ ba đến 0,0003, và người thứ tư đến 0,0007. Nếu bạn tin những con số này thì không có hai mẩu giấy nào khớp nhau.

Chúng tôi đã kiểm tra phép tính, và cả bốn lần đều đúng. Vậy về hằng số thì ai đúng?

Ở Chương 1 bạn biến một tín hiệu thành một lượng, và ở Chương 2 bạn hỏi các lượng ấy tuân theo định luật nào. Chương này hỏi bạn được phép tin con số cuối cùng đến đâu. Nó có một tin buồn và một tin vui. Con số sau dấu ± thường nhỏ hơn sự thật. Và với 16 số đọc cũ cùng một chút kiên nhẫn, bạn tìm ra được nó nhỏ hơn bao nhiêu, và vì sao.

::: figure fig:hon-three-views {fig=p4-03-three-views-one-table width=1}
Ba cách nhìn một lần chạy. Điều bạn thấy: một chất khí nâu trong một bình ấm và một áp kế. Điều có thật bên trong: càng lúc càng ít phân tử $\ce{N2O5}$, và trong phút tới phân tử nào cũng có cùng một khả năng phân huỷ. Điều bạn viết: một đường cong có hai con số, và các khoảng hở giữa đường cong và các điểm.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói logarit làm gì với sai số của một số đọc, và cho mỗi điểm trọng số mà nó xứng đáng;
- khớp chính đường cong, bằng một cái lưới và cây bút chì hoặc bằng một chương trình, và nói chương trình ấy làm gì;
- đọc những gì còn lại sau khi khớp, và dùng nó để phán xét một định luật;
- cho một khoảng của hằng số khi không ai biết giá trị cuối của lần chạy;
- gộp nhiều lần chạy thành một giá trị, và viết một báo cáo mà người khác kiểm tra được.

## Bạn đã sẵn sàng chưa?

1. Một đường thẳng đi qua mười điểm. Phần dư là gì, và đường bình phương tối thiểu làm cho tổng nào nhỏ nhất?
2. Hai nhóm đo cùng một độ dài: 10,0 ± 0,1 cm và 10,6 ± 0,2 cm. Giá trị tốt nhất từ cả hai gần giá trị thứ nhất hơn hay gần giá trị thứ hai hơn?
3. Một lượng mất đi 9 phần trăm của chính nó trong mỗi phút. Đồ thị nào biến đường cong của nó thành một đường thẳng?

Đây là câu trả lời. Ở câu 1, phần dư là số đọc trừ giá trị trên đường thẳng, và tổng ấy là tổng các bình phương của chúng (@eq:fit-sum-of-squares ở F3, Chương 9). Ở câu 2, nó gần giá trị thứ nhất hơn. Các trọng số là $1/u^2$, nên giá trị thứ nhất được tính gấp bốn lần, và trung bình là 10,12 cm (@def:man-weighted-mean). Ở câu 3, đó là logarit theo thời gian (P2, Chương 6). Nếu câu 1 khó với bạn, trước hết hãy đọc @sec:fit-what-to-write. Ở đây ta dùng chính những công cụ ấy, và hỏi khi nào chúng dẫn ta đi lạc.

## Dự đoán

Hãy nhìn những điểm cuối của một sự giảm dần. Chúng ở gần 0, và mỗi điểm có cùng sai số của tín hiệu như những điểm đầu tiên. Bây giờ bạn lấy logarit rồi kẻ một đường thẳng. Trong phép khớp này, các điểm cuối được quá nhiều phiếu hay quá ít phiếu? Hãy viết câu trả lời của bạn và một câu nêu lí do. @sec:what-a-logarithm-does sẽ đem chúng ra cân.
