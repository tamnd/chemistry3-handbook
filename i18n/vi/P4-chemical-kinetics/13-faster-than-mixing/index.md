---
title: Nhanh hơn cả lúc trộn
source: content/P4-chemical-kinetics/13-faster-than-mixing/index.md
source_hash: 735d4feb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cây thước nằm ngang trang này, và nó đo thời gian. Ở đầu bên trái là một liên kết giãn ra rồi đứt. Ở đầu bên phải là tuổi của Trái Đất. Mỗi nấc trên thước là mười lần, và có 31 nấc. Hãy nhìn @fig:jum-opening và tìm xem bạn ở đâu.

::: figure fig:jum-opening {fig=p4-13-opening-ruler-of-times width=1}
Một cây thước thời gian, từ 10 femtôgiây đến tuổi của Trái Đất. Mỗi nấc sang phải dài gấp mười lần. Dải có hình bàn tay là những gì một người cầm đồng hồ bấm giây theo kịp. Các dấu lấy từ chương này, và dấu cuối cùng đã làm tròn.
:::

Bàn tay của bạn cùng một chiếc đồng hồ bấm giây chỉ phủ được một mẩu nhỏ của thước, khoảng bảy nấc. Ở đầu ngắn, bạn cần vài giây để rót và để nhìn. Ở đầu dài, phải có ai đó ngồi chờ. Bài diễn văn trong lễ trao giải Nobel năm 1967 đặt đầu này ở độ dài của một luận án tiến sĩ, khoảng một trăm triệu giây [@nobelchemistry1967].

Bảy nấc trong số 31. Suốt một thời gian dài, các nhà hoá học chỉ biết phần còn lại ở bên trái như một lời đồn. Khi một acid gặp một base trong nước, phản ứng xong trước khi các giọt kịp trộn vào nhau. Vậy nó nhanh đến đâu? Một cuốn giáo khoa tốt thời ấy trả lời gọn trong mấy chữ: *nhanh không đo được* [@eigen1967].

Nghe như một định luật của tự nhiên. Muốn bấm giờ một cuộc chạy đua, bạn phải có mặt lúc xuất phát, và nếu tay bạn chậm hơn người chạy thì bạn chỉ thấy đường chạy trống không. Có lối thoát nào không?

Có bốn lối, và chương này kể chúng theo thứ tự nhanh dần. Một lối biến *chiều dài* thành thời gian. Một lối không trộn gì cả: nó lấy một hỗn hợp đã ở trạng thái nghỉ rồi cho nó một *cú đẩy* nhỏ. Một lối dùng hai *chớp sáng*. Và một lối dùng *một chiếc gương dời đi một khoảng bằng bề dày sợi tóc*. Không lối nào cần một bàn tay nhanh.

::: figure fig:jum-three-views {fig=p4-13-three-views-push width=1}
Một cú đẩy vào một hỗn hợp ở trạng thái nghỉ, từ ba góc nhìn. Điều bạn thấy: màu hoặc dòng điện dời đi một chút rồi đến một trạng thái nghỉ mới. Các hạt: một proton tìm được bạn cặp. Kí hiệu: khoảng cách đến trạng thái nghỉ mới tắt dần theo hàm mũ.
:::

@fig:jum-three-views vẽ lối thứ hai từ ba góc nhìn. Đó là trái tim của chương.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói thời gian trộn cấm đo những phản ứng nào, và vì sao dung dịch loãng hơn chỉ giúp được một ít;
- đọc một dòng chảy trong ống như đọc đồng hồ, và nói thời gian chết giấu đi cái gì, không giấu cái gì;
- suy ra thời gian hồi phục của A + B ⇌ C, và lấy được *cả hai* hằng số tốc độ từ một đường thẳng;
- đi từ 36 phần triệu của một giây đến hằng số tốc độ của phản ứng nhanh nhất trong nước;
- đọc một dãy phổ ghi sau một chớp sáng, và phân biệt chất ẩn với chất đầu và chất cuối;
- đổi một milimét thành thời gian, và nói gương phải dời đi bao xa.

## Bạn đã sẵn sàng chưa?

1. Trong $\ce{A <=> B}$, chiều thuận có hằng số 3 mỗi giây và chiều nghịch 1 mỗi giây. Bạn bắt đầu chỉ với A. Hỗn hợp đi đến đích của nó với hằng số nào?
2. Một cân bằng toả nhiệt khi đi theo chiều thuận. Bạn làm nó ấm lên. Nó dời về phía nào?
3. Hai chất, mỗi chất 1 mmol/L, phản ứng với nhau với $k = 1{,}0 \times 10^{3}$ L/(mol s). Chu kì bán huỷ đầu tiên dài bao lâu?

Đây là các câu trả lời. Ở câu 1, với 4 mỗi giây, tức là *tổng* của cả hai (@der:req-return trong F1). Ở câu 2, nó dời ngược lại, về phía thu nhiệt (@sec:far-heat trong P2). Ở câu 3, đó là $1/(k[\mathrm{A}]_0)$ = 1 s (@der:fas-second-order trong P2). Nếu câu 1 khó với bạn, hãy đọc @der:req-return trước, vì Mục 2 dựa vào nó.

## Dự đoán

Trước mặt bạn là nước tinh khiết, ở trạng thái nghỉ. Trong một phần triệu của một giây, bạn làm nó ấm lên một chút. Nước ấm có nhiều $\ce{H+}$ và $\ce{OH-}$ hơn nước lạnh một ít, nên bây giờ phải có thêm vài phân tử tách ra. Nước cần bao lâu để các ion đạt được lượng mới của chúng: 40 giây, 40 miligiây hay 40 micrôgiây? Hãy viết ra một đáp án, kèm lí do. Câu trả lời ở @sec:the-jump.
