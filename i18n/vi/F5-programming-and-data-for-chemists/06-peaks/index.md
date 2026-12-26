---
title: Các pic
source: content/F5-programming-and-data-for-chemists/06-peaks/index.md
source_hash: e0fe6bbf
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pks-opening {fig=f5-06-opening-two-floors width=1}
Một pic nhỏ trên hai màn hình. Các số đo ở hai hình là như nhau. Chỉ có vạch bên dưới pic là khác, và diện tích khác theo. Bản ghi này do máy tính tính ra.
:::

Hai người nhìn cùng một pic nhỏ. Một người ghi diện tích là 0,41, người kia ghi 1,0. Cả hai dùng chương trình của thiết bị đo. Cả hai kéo các dấu mốc bằng chuột cho đến khi hình trông ổn, rồi bấm cùng một nút. Không ai lỡ tay, và các số đo giống nhau đến chữ số cuối cùng.

Người làm sắc kí gọi một chỗ nhô lên của tín hiệu là *pic*. Ở Tập F1 ta gọi nó là đỉnh. Trong chương này, chữ *đỉnh* chỉ dành cho chỗ cao nhất của một pic.

Giả sử đây là phép thử tìm một chất độc trong nước. Khi ấy một trong hai người báo ra chưa đến một nửa con số của người kia. Ai đã kẻ sai vạch?

Hãy nhìn lại @fig:pks-opening. Pic này không đứng trên đất bằng. Nó ngồi trên lưng một pic lớn hơn nhiều, đến trước nó. Sườn của pic lớn dừng ở đâu, và pic nhỏ bắt đầu từ đâu? Không số đo nào đeo tấm biển ghi "tôi thuộc về pic nhỏ". Phải có người quyết định, và diện tích đến từ quyết định ấy cũng nhiều như từ các số đo.

::: figure fig:pks-three-views {fig=f5-06-three-views-chromatogram width=1}
Một sắc kí đồ nhìn theo ba cách. Trong phòng thí nghiệm, bạn thấy các dải màu trong một cột. Trong thế giới phân tử, có những phân tử bám vào các hạt lâu hơn những phân tử khác. Trên giấy, đó là một đường tín hiệu, với một diện tích cho mỗi chất.
:::

Trong chương này bạn viết một chương trình tìm diện tích. Phần làm phép cộng thì ngắn, chín dòng, và rồi bạn sẽ thuộc lòng. Phần còn lại của chương nói về những điều bạn phải bảo nó: bắt đầu ở đâu, dừng ở đâu, và dưới pic có gì. Ta đi từng bước, lần nào cũng làm bằng tay trước. Cuối cùng, bạn đem nó dùng cho một sắc kí đồ đo trong một phòng thí nghiệm ở Aachen, và bạn sẽ thấy một diện tích tăng hơn một nửa trong khi các số đo vẫn y nguyên.

## Mục tiêu

Sau chương này bạn có thể:

- cộng ra một diện tích từ các số đo, bằng tay và bằng chương trình;
- nói các giới hạn làm mất bao nhiêu, tính bằng phần trăm;
- chọn nền dưới một pic và nêu được lí do;
- chia đôi hai pic chồng lên nhau, và biết sai số của nhát cắt;
- từ một pic có đuôi, đọc ra những con số đáng tin;
- nói một pic cần bao nhiêu số đo, và diện tích nào nhỏ quá nên không có nghĩa gì.

## Bạn đã sẵn sàng chưa?

1. Một tín hiệu được đọc 2 s một lần: 0; 10; 0 mV. Diện tích bên dưới là bao nhiêu, nếu nối các số đo bằng đoạn thẳng?
2. Một đường cong hình chuông của Gauss cao 100 mV và có độ rộng $\sigma$ = 2 s. Diện tích của nó là bao nhiêu?
3. Vì sao có chất ra khỏi cột muộn hơn chất khác?
4. Mười số đo tản mát với độ lệch chuẩn bằng 1. Trung bình của chúng tản mát bao nhiêu?

Đây là đáp án. Ở câu 1 có hai dải, mỗi dải 10 mV s, nên diện tích là 20 mV s (@sec:are-slanted-tops). Ở câu 2, diện tích là $\sqrt{2\pi}\,h\sigma = 2{,}5066 \times 100 \times 2 = \qty{501}{mV.s}$ (@sec:are-gauss). Ở câu 3, chất ra muộn dành nhiều thời gian hơn ở trên các hạt, mà ở đó thì nó không đi (@ex:tlc-share-of-time). Ở câu 4 là $1/\sqrt{10}$, khoảng 0,3 (@law:sca-mean-of-many).

## Dự đoán

Hai pic có cùng độ rộng, và pic thứ hai nhỏ hơn nhiều. Chúng chồng lên nhau một chút, và giữa chúng có một thung lũng. Bạn kẻ một vạch thẳng đứng xuống từ chỗ thấp nhất của thung lũng. Tất cả những gì ở bên phải vạch được tính cho pic nhỏ. Vậy pic nhỏ nhận quá nhiều, quá ít hay vừa đúng? Hãy viết dự đoán của bạn ra, kèm lí do. Đáp án ở @sec:pks-cut.
