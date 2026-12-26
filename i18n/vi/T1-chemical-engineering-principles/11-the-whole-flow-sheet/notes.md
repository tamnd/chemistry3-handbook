---
title: Ghi chú
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/notes.md
source_hash: f03611de
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Nhà máy trong chương này là vòng ammonia của Chương 5, và các con số tròn của nó là của chúng tôi. Chúng không phải là số của nhà máy nào. Nhà máy giấy tái chế, xưởng bánh, tiệm giặt và nhà máy dầu cũng do chúng tôi đặt ra, và cái nào cũng đơn giản hơn ngoài đời rất nhiều. Đường cong trong @sec:wfs-curve là một món đồ chơi, và trang ấy có nói rõ. Chưa ai đo nó trong thiết bị phản ứng nào.

Mỗi con số của một vòng được tính bằng một chương trình nhỏ, rồi tính lại bằng một cách khác: bằng công thức cho đích, hoặc bằng đường bao quanh toàn bộ.

Những thứ lấy của người khác là các enthalpy của trang cột mốc [@linstrom2026], câu chuyện về những chương trình đầu tiên [@biegler1996; @scihistflowtran2026], và lời kể về những bước nhảy rơi xuống dưới 0 [@barchers1975]. Câu chuyện ấy do những người từng tham gia kể lại, hoặc do một kho lưu trữ đang giữ giấy tờ của họ kể lại. Chúng tôi không tìm được nguồn thứ hai cho số chương trình và số công ty. Về bài báo của Wegstein, chúng tôi chỉ biết tên bài và nơi đăng [@wegstein1958].

## Đôi lời về từ ngữ

::: note {for=teachers}
Nhiều sách tiếng Anh gọi cách đi từng vòng thông thường là "direct substitution" hoặc "successive substitution", và gọi bước nhảy là "Wegstein acceleration". "Hội tụ" (converged) nghĩa là các mức thay đổi đã nhỏ hơn một giới hạn mà ai đó đã chọn. Chương trình đi từ hộp này sang hộp khác gọi là "sequential modular". Chương trình giải mọi phương trình cùng một lúc gọi là "equation oriented". Với vòng của ta, loại thứ hai sẽ có 18 phương trình của @sec:wfs-count.

Chúng tôi cố ý đặt phép kiểm tra bằng phép cân bằng toàn phần bên cạnh phép kiểm tra mức thay đổi. Người học nào chỉ có phép thứ hai thì sẽ quen tin vào một ngọn đèn xanh.
:::

## Từ đây đi tiếp

Chương 12 hỏi máy bơm, dòng xả và ammonia đáng giá bao nhiêu, và khi ấy mỗi thanh trên tấm bản đồ của @sec:wfs-four-screws có một cái giá. Tập F1 có đường thẳng chạm vào một đường cong ở Chương 12, và có các vòng viết thành chương trình ở Chương 13. Tập T4 xây nhà máy ấy, với tất cả những gì chúng tôi đã bỏ qua. Tập T8 kể cách giữ nhà máy ở đúng điểm bạn đã tính, dù thế giới bên ngoài cứ kéo nó đi.

Bên ngoài các nhà máy, đâu đâu cũng có những vòng như thế. Máy tính tìm hình dạng của một phân tử bằng cách đi vòng: electron, trường, electron, trường, cho đến khi không gì thay đổi nữa. Tập Q1 gọi đó là trường tự hợp (Chương 13 của tập ấy). Bây giờ bạn biết từ ấy hứa điều gì, và không hứa điều gì.

## Những cuốn sách khác

Cuốn sách nào về cân bằng vật chất cũng có một chương về dòng tuần hoàn với một bảng các vòng. Hãy tìm ở đó xem tác giả dừng theo quy tắc nào. Theo mức thay đổi, hay theo phần còn lại?

## Cùng trao đổi

1. Trong một ngày của bạn, ở đâu bạn đoán, nhìn rồi sửa? Ở đâu bạn dừng quá sớm?
2. Một thị trấn, một trường học hay một gia đình có đầy những vòng: ai làm gì là tuỳ vào những người khác làm gì. Bạn sẽ cắt ở đâu?
3. Có người cho bạn xem một dự báo từ máy tính. Bạn hỏi hai câu nào của @rem:wfs-check?

Và một điều để khoe với bạn bè. Gõ một số bất kì vào máy tính bỏ túi, rồi bấm phím căn bậc hai hết lần này đến lần khác. Hãy bắt đầu với 5000, rồi với 0,002. Mỗi lần bạn dừng ở đâu? Độ dốc ở đó là bao nhiêu?
