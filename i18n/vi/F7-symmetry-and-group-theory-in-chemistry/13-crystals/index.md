---
title: Tinh thể
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/index.md
source_hash: e025f626
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wlp-opening {fig=f7-13-opening-ten-points width=1}
Những điểm sáng xếp thành vòng, mỗi vòng mười điểm. Hình này được tính ra từ cách lát phẳng ở @sec:wlp-ten-points, không phải là ảnh chụp. Dòng chữ trong cuốn sổ là dòng mà Dan Shechtman đã viết ngày 8 tháng 4 năm 1982.
:::

Sáng ngày 8 tháng 4 năm 1982, Dan Shechtman ngồi trước một kính hiển vi điện tử. Mẫu của ông là một hỗn hợp nhôm và manganese, đã nấu chảy rồi làm nguội nhanh hết mức có thể. Ông nghĩ sẽ thấy các nguyên tử nằm hỗn loạn. Ông lại thấy những vòng điểm sáng, mỗi vòng mười điểm. Ông viết vào sổ "10 Fold???", nghĩa là "bậc 10???", rồi tự nói với mình bằng tiếng Hebrew rằng không thể có sinh vật nào như thế [@nobel2011chemistry].

Vì sao lại ba dấu hỏi? Điểm sắc nét nghĩa là có trật tự. Mười điểm trong một vòng nghĩa là có phép quay một phần mười vòng. Mà sách giáo khoa nào cũng nói hai điều ấy không đi với nhau. Bốn điểm trong một vòng, hay sáu: được. Mười: không bao giờ. Đó không phải là một thói quen của sách. Sách có hẳn một lập luận cho điều này, ngắn và gọn. Shechtman đếm lại, xoay tinh thể, và đo bằng mọi cách ông nghĩ ra. Số mười vẫn ở đó. Người đứng đầu phòng thí nghiệm đưa cho ông một cuốn sách giáo khoa để đọc, và cuối cùng người ta yêu cầu ông rời nhóm nghiên cứu. Hơn hai năm sau bài báo mới ra đời, và năm 2011 ông nhận Giải Nobel Hoá học nhờ nó [@nobel2011chemistry].

Vậy lập luận ấy sai? Không. Trong chương này bạn sẽ tự đi qua nó hai lần, và sẽ không tìm thấy lỗ hổng nào. Vậy các điểm sai? Không, đến nay chúng vẫn còn đó. Thế thì sai ở đâu? Ở một câu mà ai cũng dùng nhưng chưa ai viết ra.

::: figure fig:wlp-three-views {fig=f7-13-three-views-ice-crystal width=1}
Một bông tuyết, các nguyên tử oxygen của nước đá khi bạn nhìn dọc theo trục, và cái tên gói gọn mọi phép của tinh thể này.
:::

Cho đến giờ, bạn đã tìm phép của từng vật một: một cái chong chóng, một phân tử, một bông tuyết. Vật nào cũng có điểm giữa, và phép nào cũng giữ yên điểm ấy. Tinh thể thì khác. Nó cứ kéo dài mãi. Bạn có thể bước sang bên một bước, và mọi thứ trông vẫn như trước. Chỉ một phép mới này đã làm thay đổi tất cả. Nó cấm phần lớn các phép quay, và nó mang đến một kiểu gương mà không phân tử riêng lẻ nào có được. Nó còn làm cho các danh sách có điểm dừng: 17 loại giấy dán tường, 32 loại tinh thể, 230 cái tên, và không thêm cái nào nữa.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các bước ngắn nhất của một hình mẫu, và phân biệt mạng của nó với thứ được lặp lại;
- chỉ ra trong vài dòng rằng một mạng chỉ cho phép các phép quay bậc 1, 2, 3, 4 và 6;
- tìm phép trượt gương trong một hình mẫu, và gọi tên nhóm phẳng của nó bằng một cái khoá gồm năm câu hỏi;
- đếm 32 lớp tinh thể trên giấy, đọc to cái tên $P6_3/mmc$ và nói mỗi kí hiệu trong đó nghĩa là gì;
- nói trong một giả tinh thể cái gì có trật tự, cái gì thiếu, và câu nào của lập luận không đúng với nó.

## Bạn đã sẵn sàng chưa?

1. Tổng đường chéo của ma trận cho phép quay 120° trong mặt phẳng là bao nhiêu?
2. Hai gương gặp nhau dưới góc 30°. Làm cả hai liền nhau thì được phép gì?
3. Một hình năm cạnh đều bằng giấy nằm trên bàn. Có bao nhiêu phép quay đưa nó về như cũ, nếu tính cả phép $E$?
4. Bạn viết cùng một phép quay hai lần, một lần với các trục của bạn, một lần với các trục của người bạn. Con số nào của ma trận vẫn giữ nguyên?
5. Quay nửa vòng, rồi phản chiếu qua một gương vuông góc với trục quay. Bạn được phép gì?

Trả lời: Ở câu 1, đó là −1 (@ex:mtx-turn-120). Ở câu 2, đó là phép quay 60°, gấp đôi góc giữa hai gương (@prop:kal-two-mirrors). Ở câu 3 có năm phép: quay 0°, 72°, 144°, 216° và 288°. Ở câu 4, đó là tổng đường chéo, tức là đặc biểu (@der:mtx-trace-stays). Ở câu 5, bạn được phép nghịch đảo (@prop:kal-s-one-two).

## Dự đoán

Bạn có một đống lớn gạch lát. Viên nào cũng là hình năm cạnh đều, và tất cả cùng một cỡ. Bạn có lát kín được sàn một căn phòng bằng chúng mà không để lại khe nào không? Với hình tam giác, hình vuông và hình sáu cạnh thì được. Hãy viết "có" hoặc "không", và ghi bên cạnh bạn chắc đến đâu. Rồi vẽ ba hình năm cạnh quanh một điểm. Lời đáp nằm ở @sec:wlp-pentagons.
