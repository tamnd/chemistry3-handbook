---
title: Đếm va chạm
source: content/P4-chemical-kinetics/07-counting-collisions/index.md
source_hash: b0c15a2b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một mililít không khí ngay trước mặt bạn. Nó vừa trong một cái đê khâu. Trong một giây, các phân tử của nó gặp nhau $9 \times 10^{28}$ lần.

::: figure fig:hit-opening {fig=p4-07-opening-cube-of-air width=1}
Một mililít không khí ở 25 °C và bốn con số về nó. Hai số đầu khổng lồ, còn hai số cuối nhỏ xíu.
:::

Bây giờ hãy giả sử rằng mỗi cuộc gặp của hai hạt đều là một phản ứng. Khi ấy một chất khí phản ứng được sẽ hết sạch trong chưa đến một phần triệu giây. Không ngọn nến, que diêm hay cái đinh sắt nào tồn tại đủ lâu để bạn nhìn thấy. Và một hỗn hợp nitrogen monoxide với ozone, hai chất khí đúng là có phản ứng khi gặp nhau, thì không thể nào trộn được. Mọi chuyện sẽ xong ngay ở mép nơi chúng chạm nhau.

Nhưng không khí vẫn còn đó, và cái đinh cũng vậy. Ngay cả nitrogen monoxide và ozone cũng để hơn mười nghìn cuộc gặp trôi qua cho mỗi cuộc gặp có tác dụng. Vậy đây là câu hỏi của chương này: hầu hết mọi cuộc gặp thiếu điều gì?

Chương 5 đã cho bạn một nửa câu trả lời. Trong định luật Arrhenius, hàm mũ nói rằng một cuộc gặp cần năng lượng. Thừa số đứng trước, tức $A$, vẫn chỉ là một con số lấy từ bảng. Bây giờ bạn tính nó. Bạn cần kích thước của một phân tử, tốc độ của nó, và tài đếm mà không có danh sách. Cuối cùng, bạn so con số của mình với các số đo. Nó sẽ lớn quá mười lần, một trăm lần hay hai nghìn lần, và khoảng chênh ấy nói với bạn điều gì đó về hình dạng của các phân tử.

::: figure fig:hit-three-views {fig=p4-07-three-views-meeting width=1}
Một cuộc gặp với ba cách nhìn. Thứ bạn thấy là một lọ khí trong suốt, và chẳng có gì xảy ra trong đó. Giữa các phân tử, có hai phân tử lao vào nhau, và chỉ phần năng lượng dọc theo đường nối hai tâm mới ép được chúng vào nhau. Trong công thức, phần này phải lớn hơn $E_0$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tính xem một phân tử khí gặp phân tử khác thường xuyên đến đâu, và giữa hai lần gặp nó bay được bao xa;
- đếm mọi cuộc gặp trong một bình và biến một diện tích thành một hằng số tốc độ;
- dẫn ra phần các cuộc gặp có đủ năng lượng, và nói đó là năng lượng nào;
- so một thừa số tính được với một thừa số đo được, và nói thừa số không gian có nghĩa gì và che giấu điều gì;
- kể tên những phản ứng mà hình ảnh các quả cầu cứng không dùng được, và nói vì sao.

## Bạn đã sẵn sàng chưa?

1. Ở 25 °C, một phân tử nitơ nhanh cỡ nào, tính trung bình: khoảng 5, 50 hay 500 mét trên giây?
2. Trong một đám đông các con số, một nửa là 1 và nửa kia là 3. Trung bình của các bình phương có bằng bình phương của trung bình không?
3. Câu "rào của một phản ứng là 50 kJ/mol" nói gì về một cuộc gặp?

Đây là câu trả lời. Ở câu 1, nó gần 500: P1 có 476 m/s ở 300 K (P1, Chương 13). Ở câu 2 thì không. Trung bình là 2 và bình phương của nó là 4, nhưng trung bình của 1 và 9 là 5. Trong chương này bạn hay cần trung bình của một tích, và nó không phải là tích của các trung bình. Ở câu 3, nó nói rằng một cuộc gặp có ít năng lượng hơn thế, tính dọc theo đường nối hai tâm, thì không dẫn đến phản ứng (P2, Chương 6, @mod:fas-collision). Nếu câu 3 khó với bạn, trước hết hãy đọc trang ấy. Ở đây chúng ta tháo rời nó ra.

## Dự đoán

Một phân tử không khí bay một chặng ngắn rồi gặp phân tử tiếp theo. Chặng ấy dài bao nhiêu so với kích thước của chính nó: 2 lần, 20 lần, hay 200 lần? Hãy viết ra một trong ba số. Rồi viết ra chuyện gì xảy ra với chặng bay nếu bạn hút đi chín phần mười không khí. @sec:one-molecule-on-its-way có cả hai câu trả lời.
