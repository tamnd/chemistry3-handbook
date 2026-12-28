---
title: Ghi chú
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/notes.md
source_hash: 0dcfa607
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Nước có 998 kg/m³ và 1,0 mPa s, không khí có 1,2 kg/m³ và 0,018 mPa s, cả hai ở 20 °C. Áp suất thường của không khí là 101,3 kPa.

Các điểm của ống nhẵn do hai nhóm đo, ở Princeton và ở Oregon, và được McKeon, Swanson, Zagarola, Donnelly và Smits công bố chung năm 2004. Chúng tôi chưa đọc bài báo của họ. Chúng tôi đọc bảng ấy qua bản in lại của hai tác giả khác [@josephyang2008], và chưa so bản chép với bản in đầu.

Các điểm của ống nhám lấy từ bản quét của bản tiếng Anh báo cáo của Nikuradse [@nikuradse1950]. Những gì chúng tôi nói về con người ông là theo một bài viết [@wikipedianikuradse2026]. Chương trình của chúng tôi đọc bản quét. Nó chỉ giữ một hàng khi các con số trong hàng khớp với nhau, được 273 hàng trên 354. Vậy là thiếu một số hàng, nhưng chúng tôi không tự tay chọn chúng. Bộ số liệu `T2/pipe-friction` có mọi điểm và nói rõ nó được làm ra thế nào.

Các đường cong của cái bơm ở Surat là do chúng tôi đọc từ hình in [@baloni2025]. Bài báo cho lưu lượng dưới dạng một con số thuần tuý và không nói con số ấy được lập thế nào. Vì thế chúng tôi vẽ theo phần của điểm tốt nhất, ở đó không cần đơn vị.

Đây là những số tròn của chính chúng tôi: ngôi nhà và đường ống của nó, cái bơm với $32 - 0{,}08\,\dot V^2$, năm áp kế trên ống nằm ngang, và 2,5 m cần ở cửa vào. Giá của các ống là bịa ra.

## Những gì chúng tôi chưa mở

Bài báo của Moody năm 1944, công trình của Colebrook và White, bài báo của Ergun năm 1952, các bức thư của Torricelli và bằng sáng chế về tầng sôi đầu tiên được kể theo các bài viết phổ thông. Chúng tôi không biết từ chính nguồn của nó rằng phương trình Ergun có độ tản bao nhiêu, và trong bài chúng tôi có nói như vậy. Một bài kiểm tra với các câu hỏi về dòng chảy thì chúng tôi chỉ biết nhan đề [@martin2003]. Không câu nào dựa vào nó.

## Đôi lời về từ ngữ

::: note {for=teachers}
Có hai hệ số ma sát được dùng. Hệ số Darcy, mà chúng tôi lấy, là $64/\mathrm{Re}$ trong dòng chảy êm. Hệ số Fanning nhỏ hơn bốn lần và hay gặp trong sách cho kĩ sư hoá học. Trước khi dùng một giản đồ, hãy nhìn đường thẳng ở bên trái. Nếu nó đi qua 0,064 ở Re = 1000 thì đó là hệ số của chúng tôi.

"Tổn thất áp suất" là một cụm từ nguy hiểm, vì nó nuôi dưỡng ý nghĩ về nhiên liệu. Hãy nói "áp suất mà ma sát lấy đi", và hỏi xem năng lượng đi đâu. Với cái ống hút, hãy để lớp nói câu có không khí làm chủ ngữ: "không khí đẩy nước lên". Nghe kiểu cách trong một tuần thôi.

Trong tập này, hai chữ $h$ và $k$ đã dành cho sự truyền nhiệt và truyền phân tử. Vì thế cột áp mang chữ $H$, còn độ cao của các gờ mang $k_\mathrm{s}$.
:::

## Chương này dẫn đến đâu

Các xoáy làm gì cho nhiệt và cho các phân tử thì có ở Chương 5, và Chương 7 đem việc ấy cân với ma sát. Ở Chương 11, tầng hạt là một bánh lọc, dày lên ngay trong lúc làm việc. Ở Chương 12, một tầng hạt bắt giữ các phân tử, và một cái bơm đẩy nước biển qua màng. Tập T6 có các thiết bị phản ứng với tầng xúc tác, nằm yên và lơ lửng. Tập T1 có bơm cho chất khí, nơi thể tích thay đổi và cần nhiều công hơn.

## Hãy trò chuyện

1. Một thành phố có các tháp nước trên những ngọn đồi. Máy bơm làm việc ban đêm, còn các tháp vơi dần vào ban ngày. Ai được lợi gì?
2. Xe đạp, cây xanh và thành phố đều có ống. Điều gì quyết định bề ngang của mỗi thứ ống ấy?
3. Một hãng làm bơm nói: "Bơm của chúng tôi có hiệu suất 85 %." Bạn sẽ hỏi ba câu nào?

Và một việc để cho người khác xem. Nhúng một ống hút trong suốt vào cốc nước, lấy ngón tay bịt đầu trên rồi nhấc lên. Nước ở lại trong ống. Hãy hỏi cả lớp cái gì giữ nó lại, và cái ống ấy có thể dài đến đâu. Rồi nhấc ngón tay ra.
